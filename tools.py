import subprocess

def run_shell(command):
    print(f"[TOOL] Executing shell: {command}")
    result = subprocess.run(command, shell=True, capture_output=True, text=True)
    return result.stdout or result.stderr

def read_file(path):
    with open(path, "r") as f:
        return f.read()
