# Homomorphic Encryption Code Generation & Evaluation (GPT 3.5 and DeepSeek)

## Setup

### Requirements
- Python 3.8+
- Install dependencies:
  ```bash
  pip install tenseal numpy sacrebleu transformers sentence-transformers scikit-learn openai
  ```
- (Optional) Set your OpenAI API key as an environment variable for GPT-3.5 code generation:
  ```bash
  set OPENAI_API_KEY=your-key-here
  ```

## Usage

1. **Generate code**
   - Run `deepseek_script.py` or `gpt3.5_script.py` to generate code for each prompt/task.
   - Generated code is saved in `Deepseek-generated-codes/` and `GPT3.5-generated-codes/` folders, organized by task and technique.

2. **Evaluate code**
   - Use `crystal.py` to compute CrystalBLEU scores between generated and reference code:
     ```bash
     python crystal.py --ref_dir references --cand_dir Deepseek-generated-codes
     ```
   - Use `evaluate.py` to run and test generated scripts (see script for details).

## Project Structure

- `prompts.txt`: Contains prompt templates for each task and technique (Prompting, Decoding, RAG, Self-Improvement).
- `Deepseek-generated-codes/` & `GPT3.5-generated-codes/`: Auto-generated code files for each task and technique, organized by model, operation, and method.
- `references/`: Hand-written reference implementations for each mathematical operation using TenSEAL.
- `crystal.py`: Computes CrystalBLEU scores to evaluate code generation quality.
- `evaluate.py`: Runs and evaluates generated scripts.
- `deepseek_script.py` & `gpt3.5_script.py`: Scripts for generating code using DeepSeek and GPT-3.5, including RAG and prompt handling.

## Tasks & Techniques

### Tasks
- **Addition**: Homomorphic addition of vectors.
- **Multiplication**: Homomorphic element-wise multiplication.
- **Dot Product**: Homomorphic dot product of vectors.
- **Matrix Multiplication**: Homomorphic multiplication of a matrix and a vector.
- **Convolution**: Homomorphic 2D convolution.

### Techniques

#### **Prompting**
Prompting is the simplest technique, where a well-crafted prompt is given to the language model to directly generate code for a specific task. The prompt typically describes the problem and requests a runnable solution with comments.

**Example Prompt:**
"Please outline every step needed to add two encrypted vectors using CKKS in TenSEAL (Python). Show how to encrypt, add, decrypt, and compare results."


#### **Decoding**
Decoding involves generating multiple candidate solutions (e.g., via beam search or sampling) and selecting the best one based on criteria such as correctness or clarity. This technique helps improve reliability by exploring different code variants.

**Example Prompt:**
"Generate several Python code snippets for CKKS-based vector addition in TenSEAL. After exploring them, return only your single best snippet."



#### **RAG (Retrieval Agumented Generation)**
RAG uses retrieval of relevant code snippets from a reference codebase to augment the prompt given to the model. The model is provided with both the original prompt and contextually similar code, improving accuracy and adherence to best practices.

**Example Prompt:**
"Using the following reference code, generate a CKKS-based vector addition in TenSEAL."


#### **Self-Improvement**
Self-Improvement asks the model to critique and improve its own generated code. After initial code generation, the model is prompted to identify weaknesses and suggest or implement improvements, leading to higher quality and more robust solutions.

**Example Prompt:**
"Please critique the following generated code. Identify any weaknesses and suggest improvements by implementing them."

**Reference Example: Addition**

```python
import tenseal as ts
import numpy as np

context = ts.context(
    ts.SCHEME_TYPE.CKKS,
    poly_modulus_degree=8192,
    coeff_mod_bit_sizes=[60, 40, 40, 60]
)
context.global_scale = 2**40
context.generate_galois_keys()

plain_vec1 = [1.0, 2.0, 3.0, 4.0]
plain_vec2 = [5.0, 6.0, 7.0, 8.0]

enc_vec1 = ts.ckks_vector(context, plain_vec1)
enc_vec2 = ts.ckks_vector(context, plain_vec2)

result = enc_vec1 + enc_vec2
decrypted_result = result.decrypt()
print(f"Result: {decrypted_result}")
```

## Evaluation

- **CrystalBLEU**: Measures code similarity between generated and reference code.
- **Automated Testing**: Scripts run generated code and compare outputs to expected results.

## Notes
- Prompts are designed for direct execution and include detailed comments.
- Reference implementations provide ground truth for evaluation.
- RAG and Self-Improvement techniques enhance code quality and relevance.

---

For more details, see the code and comments in each script and reference file.
