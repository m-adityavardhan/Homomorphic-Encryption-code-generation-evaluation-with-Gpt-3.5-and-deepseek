import os
import subprocess
import sys

def run_all_scripts(base_dir="llm"):
    interpreter = sys.executable  # use current Python
    for root, _, files in os.walk(base_dir):
        for fname in sorted(files):
            if not fname.endswith(".py"):
                continue
            script_path = os.path.join(root, fname)
            print("\n" + "="*80)
            print(f"Running {script_path}")
            print("="*80)
            try:
                # run the script
                result = subprocess.run(
                    [interpreter, script_path],
                    capture_output=True,
                    text=True,
                    check=True,
                )
                if result.stdout:
                    print("--- STDOUT ---")
                    print(result.stdout)
                if result.stderr:
                    print("--- STDERR ---")
                    print(result.stderr)
            except subprocess.CalledProcessError as e:
                print(f"!!! Script failed with exit code {e.returncode} !!!")
                if e.stdout:
                    print("--- STDOUT ---")
                    print(e.stdout)
                if e.stderr:
                    print("--- STDERR ---")
                    print(e.stderr)

if __name__ == "__main__":
    base = sys.argv[1] if len(sys.argv) > 1 else "llm"
    if not os.path.isdir(base):
        print(f"Error: directory '{base}' not found.")
        sys.exit(1)
    run_all_scripts(base)
