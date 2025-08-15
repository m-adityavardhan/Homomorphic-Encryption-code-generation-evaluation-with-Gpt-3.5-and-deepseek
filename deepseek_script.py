import os
import sys
import re
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig, pipeline
import pprint
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

def load_codebase(file_path):
    """Load a Python reference file as a list of non-blank, stripped lines."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return [ln.strip() for ln in f if ln.strip()]
    except Exception as e:
        print(f"[RAG] Error loading {file_path}: {e}")
        return []

def retrieve_relevant_code(prompt, code_lines, embed_model, top_k=3):
    """Return the top_k code lines most similar to the prompt."""
    p_emb   = embed_model.encode([prompt])
    c_embs  = embed_model.encode(code_lines)
    sims    = cosine_similarity(p_emb, c_embs)[0]
    best_ix = sims.argsort()[-top_k:][::-1]
    return [ code_lines[i] for i in best_ix ]

# Configuration
MODEL_NAME = "microsoft/phi-2"
MAX_TOKENS = 1200
RAG_EMBEDDER = "sentence-transformers/all-MiniLM-L6-v2"

# Path to your five reference files, keyed by task name
REFERENCE_FILES = {
    "Addition":       "references/addition.py",
    "Multiplication": "references/multiplication.py",
    "DotProduct":     "references/dot.py",
    "MatrixMultiplication": "references/matrix.py",
    "Convolution":    "references/convolution.py",
}


# Regex patterns
CODE_PATTERN = re.compile(r"<CODE>(.*?)</CODE>", re.DOTALL)
TRIPLE_BACKTICK_PATTERN = re.compile(r"```(.*?)```", re.DOTALL)

# Updated quantization config
bnb_config = BitsAndBytesConfig(
    load_in_8bit=True,
    llm_int8_compute_dtype=torch.float16,  # Correct parameter name
    llm_int8_quant_type="nf8",             # Renamed from bnb_8bit_*
    llm_int8_use_double_quant=True         # Updated parameter
)


torch.set_float32_matmul_precision("high")
file_path = sys.argv[1]

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_NAME,
    padding_side="left"
)
tokenizer.pad_token = tokenizer.eos_token

model = AutoModelForCausalLM.from_pretrained(
    MODEL_NAME,
    device_map="auto",
    trust_remote_code=True,
    torch_dtype=torch.float16
)

# Preload embeddings for each task's reference file
embed_model   = SentenceTransformer(RAG_EMBEDDER)
codebase_dict = {}
for task, ref_path in REFERENCE_FILES.items():
    codebase_dict[task] = load_codebase(ref_path)

try:
    with open(file_path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]
except Exception as e:
    # print(f"File error: {str(e)}")
    sys.exit(1)
# lines[0] = lines[0][1:]
# pprint.pprint(lines[0],width=100,depth=2)
prompts = []
current_task = current_tech = current_idx = None
buffer = []
# print('HERE',len(lines))
for line in lines:
    if line.startswith("===TASK="):
        current_task = line[8:-3]
        # print('current_task',current_task)
        continue
    elif line.startswith("===TECHNIQUE="):
        current_tech = line[13:-3]
        # print('current_tech',current_tech)
        continue
    elif line.startswith("===INDEX="):
        current_idx = line[9:-3]
        # print('current_idx',current_idx)
        continue
    elif line == "===END===":
        prompts.append((
                current_task,
                current_tech,
                current_idx,
                "\n".join(buffer)
            ))
        buffer = []
        # print('prompt',prompts[-1])
        continue
    else:
        buffer.append(line)
        # print('buffer',buffer[-1])
        continue
for i in range(0, len(prompts)):
    # batch = prompts[i:i+BATCH_SIZE]
    # batch_prompts = [p[3] for p in batch]
    task, technique, idx, base_prompt = prompts[i]
    print("ALLLLLLLLL",task, technique, idx, base_prompt)
    
    try:
        # system_instruction = """System: You are a large language model.
        # When you provide code, you MUST enclose it strictly between <CODE> and </CODE>. 
        # Do NOT use backticks or other formatting for code.please don't send the prompt again in the output give only the code inside <CODE> and </CODE>.Now keeping that in mind answer the below prompt.\n"""
        

        # formatted_prompts = system_instruction + base_prompt
        device = model.device if not isinstance(model.device, dict) else "cuda" if torch.cuda.is_available() else "cpu"
        if technique == "RAG":
            code_lines = codebase_dict.get(task, [])
            if code_lines:
                snippets = retrieve_relevant_code(base_prompt, code_lines, embed_model, top_k=9)
                rag_ctx   = "\n".join(f"# RAG {i+1}: {s}" for i, s in enumerate(snippets))
                base_prompt = f"{rag_ctx}\n\n{base_prompt}"
            else:
                base_prompt = base_prompt
        base_prompt += 'Make sure you include any necessary import statements at the top of the code'
        
        print('prmpt ',i,base_prompt)
        inputs = tokenizer(
            base_prompt,
            return_tensors="pt",
            padding=True,
            truncation=True,
            max_length=1024
        ).to(device)

        with torch.no_grad():
            outputs = model.generate(
                **inputs,
                max_new_tokens=MAX_TOKENS,
                temperature=0.3,
                top_p=0.95,
                repetition_penalty=1.15,
                pad_token_id=tokenizer.eos_token_id
            )

        output = tokenizer.decode(outputs[0], skip_special_tokens=True)

        print('OUTPUT ',i,output)
        # code_block, explanation = extract_code_and_explanation(output)
        code_block = output

        if technique == "SelfImprovement":
            critique_prompt = (
                "Please critique the following generated code. Identify any weaknesses and suggest improvements by implementing them:\n\n" + code_block
            )
            
            # Tokenize the critique prompt
            critique_inputs = tokenizer(
                critique_prompt,
                return_tensors="pt",
                padding=True,
                truncation=True,
                max_length=1024
            ).to(device)
            
            # Generate the self critique output (using fewer tokens if desired)
            with torch.no_grad():
                critique_outputs = model.generate(
                    **critique_inputs,
                    max_new_tokens=300,
                    temperature=0.3,
                    top_p=0.95,
                    repetition_penalty=1.15,
                    pad_token_id=tokenizer.eos_token_id
                )
            
            # Decode the self critique output
            critique_output = tokenizer.decode(critique_outputs[0], skip_special_tokens=True)
            code_block = critique_output


        folder_path = os.path.join('output',task, technique)
        os.makedirs(folder_path, exist_ok=True)

        # Write code to prompt{idx}.py
        code_file_path = os.path.join(folder_path, f"prompt{idx}.py")
        with open(code_file_path, "w", encoding="utf-8") as code_f:
            code_f.write(code_block)

        # # Write explanation to exp{idx}.txt
        # explanation_file_path = os.path.join(folder_path, f"exp{idx}.txt")
        # with open(explanation_file_path, "w", encoding="utf-8") as exp_f:
        #     exp_f.write(explanation)

        print(f"Saved code to: {code_file_path}")
        # print(f"Saved explanation to: {explanation_file_path}")
        print("="*40)
            
    except Exception as e:
        print(f"Batch failed: {str(e)}")
    
    torch.cuda.empty_cache()
