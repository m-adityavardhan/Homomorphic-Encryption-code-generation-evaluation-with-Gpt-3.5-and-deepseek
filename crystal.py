#!/usr/bin/env python3
import os
import io
import glob
import argparse
import sacrebleu
import tokenize

def tokenize_code_str(code: str):
    """
    Tokenize a Python code string into meaningful tokens,
    ignoring comments and whitespace for BLEU evaluation.
    """
    tokens = []
    try:
        reader = io.BytesIO(code.encode("utf-8")).readline
        for toknum, tokval, *_ in tokenize.tokenize(reader):
            if toknum in (
                tokenize.ENCODING, tokenize.NEWLINE, tokenize.NL,
                tokenize.INDENT, tokenize.DEDENT, tokenize.COMMENT
            ):
                continue
            tokens.append(tokval)
        # if we got nothing, treat as fallback
        if not tokens:
            raise ValueError("No tokens from tokenize, fallback")
    except:
        # fallback: split on any non‑word
        import re
        tokens = re.findall(r"[A-Za-z_][A-Za-z0-9_]*|\S", code)
    return tokens

def compute_crystal_bleu(candidate_code: str, reference_code: str) -> float:
    """
    Compute a CrystalBLEU-like score (based on sacreBLEU) between
    a candidate code snippet and a reference snippet.
    """
    cand_tokens = tokenize_code_str(candidate_code)
    ref_tokens  = tokenize_code_str(reference_code)
    cand = ' '.join(cand_tokens)
    ref  = ' '.join(ref_tokens)
    bleu = sacrebleu.corpus_bleu([cand], [[ref]])
    return bleu.score

def main():
    parser = argparse.ArgumentParser(
        description="Compute CrystalBLEU scores for code generation tasks."
    )
    parser.add_argument(
        "--ref_dir", type=str, default="references",
        help="Directory containing reference code files named e.g. Addition_ref.py"
    )
    parser.add_argument(
        "--cand_root", type=str, default=".",
        help="Root directory of generated code (subfolders per task)"
    )
    parser.add_argument(
        "--tasks", nargs="+",
        default=["Addition","Multiplication","DotProduct","MatrixMultiplication","Convolution"],
        help="List of tasks to evaluate"
    )
    args = parser.parse_args()

    for task in args.tasks:
        ref_file = os.path.join(args.ref_dir, f"{task}.py")
        if not os.path.isfile(ref_file):
            print(f"[WARN] Reference not found for {task}: {ref_file}")
            continue
        with open(ref_file, 'r', encoding='utf-8') as rf:
            ref_code = rf.read()

        print(f"\n=== Task: {task} ===")
        candidate_paths = glob.glob(
            os.path.join(args.cand_root, task, "**", "*.py"),
            recursive=True
        )
        if not candidate_paths:
            print(f"No candidate .py files found under {task}/")
            continue

        for cand_path in sorted(candidate_paths):
            with open(cand_path, 'r', encoding='utf-8') as cf:
                cand_code = cf.read()
            score = compute_crystal_bleu(cand_code, ref_code)
            name = os.path.relpath(cand_path, args.cand_root)
            print(f"{name:<40}  →  BLEU: {score:6.2f}")

if __name__ == "__main__":
    main()
