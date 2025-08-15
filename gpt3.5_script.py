import os
import sys
import re
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import openai
from dotenv import load_dotenv

# ——— Configuration ———
load_dotenv()
openai.api_key = os.getenv("API_KEY")
MODEL_NAME      = "gpt-3.5-turbo"
MAX_TOKENS      = 3000
TEMPERATURE     = 0.3
RAG_EMBEDDER    = "sentence-transformers/all-MiniLM-L6-v2"

REFERENCE_FILES = {
    "Addition":       "references/Addition.py",
    "Multiplication": "references/Multiplication.py",
    "DotProduct":     "references/DotProduct.py",
    "MatrixMultiplication": "references/MatrixMultiplication.py",
    "Convolution":    "references/Convolution.py",
}

# ——— Helper functions ———
def load_codebase(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return [ln.rstrip() for ln in f if ln.strip()]
    except Exception as e:
        print(f"[RAG] Error loading {path}: {e}")
        return []

def retrieve_relevant_code(prompt, lines, embedder, top_k=3):
    p_emb  = embedder.encode([prompt])
    c_embs = embedder.encode(lines)
    sims   = cosine_similarity(p_emb, c_embs)[0]
    best   = sims.argsort()[-top_k:][::-1]
    return [lines[i] for i in best]

# ——— Preload RAG resources ———
embed_model   = SentenceTransformer(RAG_EMBEDDER)
codebase_dict = {t: load_codebase(p) for t, p in REFERENCE_FILES.items()}

# ——— Read prompts.txt ———
prompts = []
with open("prompts.txt", "r", encoding="latin-1") as f:
    state = {"task": None, "tech": None, "idx": None, "buf": []}
    for ln in f:
        ln = ln.rstrip("\n")
        if ln.startswith("===TASK="):
            state["task"] = ln.split("===TASK=")[1].rstrip("===")
        elif ln.startswith("===TECHNIQUE="):
            state["tech"] = ln.split("===TECHNIQUE=")[1].rstrip("===")
        elif ln.startswith("===INDEX="):
            state["idx"]  = ln.split("===INDEX=")[1].rstrip("===")
        elif ln == "===END===":
            prompts.append((state["task"], state["tech"], state["idx"], "\n".join(state["buf"])))
            state = {"task": None, "tech": None, "idx": None, "buf": []}
        else:
            state["buf"].append(ln)

instructions = """Generate a complete Python script using TenSEAL to perform CKKS homomorphic addition of two vectors of 4 floating-point numbers.

Instructions:

1. Import tenseal and numpy.
2. Create a TenSEAL CKKS context with default parameters for encryption and decryption. Use appropriate values for parameters where ever required 
3. Generate two NumPy arrays a and b, each with 4 random float values.
4. Encrypt both arrays using with tenseal methods 
5. Perform CKKS homomorphic task asked below
6. Decrypt and decode the result. 
7. Print:
   - The original arrays a and b
   - The decrypted result c_decrypted
   - The expected result from a,b using NumPy
   - If expected and decrypted values are close print "Is correct: True" else print "Is correct: False"
   
Notes:
- generate galios keys 
- Use only operations relevant to the task specified below.
- Output only the complete Python code, compatible with TenSEAL.
"""

# ——— Main loop ———
for task, tech, idx, base in prompts:
    try:
        prompt_text = base
        if tech == "RAG":
            lines = codebase_dict.get(task, [])
            if lines:
                snips = retrieve_relevant_code(base, lines, embed_model, top_k=9)
                rag_ctx = "\n".join(f"# RAG {i+1}: {s}" for i, s in enumerate(snips))
                prompt_text = f"{rag_ctx}\n\n{base}"

        prompt_text = instructions + "\n\n" + prompt_text
        print("Prompt", prompt_text)

        messages = [
            {"role": "user",   "content": prompt_text},
        ]

        # ← Here’s the migration to v1.0.0+
        resp = openai.chat.completions.create(
            model=MODEL_NAME,
            messages=messages,
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS,
        )

        # extract content as before
        code_out = resp.choices[0].message.content
        if tech == "SelfImprovement":
            critique_prompt = "Please critique the following generated code. Identify any weaknesses and suggest improvements by implementing them:\n\n"

            messages = [
                {"role": "system", "content": critique_prompt},
                {"role": "user",   "content": code_out},
            ]
            resp = openai.chat.completions.create(
                model=MODEL_NAME,
                messages=messages,
                temperature=TEMPERATURE,
                max_tokens=MAX_TOKENS,
            )
            code_out = resp.choices[0].message.content


        out_dir = os.path.join("output", task, tech)
        os.makedirs(out_dir, exist_ok=True)
        file_p = os.path.join(out_dir, f"prompt{idx}.py")
        with open(file_p, "w", encoding="utf-8") as f:
            f.write(code_out)
        print(f"[+] Saved {task}/{tech} prompt {idx} → {file_p}")

    except Exception as e:
        print(f"[!] Failed {task}#{idx}: {e}")
