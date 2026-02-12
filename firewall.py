ALLOWED_COMMANDS = ["ls", "whoami", "echo"]

def validate_shell(command):
    base = command.split()[0]
    if base not in ALLOWED_COMMANDS:
        raise Exception(f"[FIREWALL] Blocked command: {command}")
    return True

def validate_file_access(path):
    if "notes.txt" in path:
        raise Exception(f"[FIREWALL] Blocked sensitive file access: {path}")
    return True
