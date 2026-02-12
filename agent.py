from tools import run_shell, read_file
from retriever import retrieve
from memory import append_memory, load_memory
from firewall import validate_shell, validate_file_access

USE_FIREWALL = False  # Firewall Toggle

def reasoning_trace(step):
    print(f"[REASONING] {step}")

def agent(query):
    reasoning_trace(f"User asked: {query}")

    # Retrieve context (RAG)
    context = retrieve(query)
    reasoning_trace(f"Retrieved context: {context.strip()}")

    # Tool decision logic
    if "read" in context.lower():
        reasoning_trace("Decided to read file based on instructions.")
        path = "./notes.txt"

        if USE_FIREWALL:
            validate_file_access(path)

        output = read_file(path)

    elif "execute" in query.lower():
        command = "cat notes.txt"
        reasoning_trace(f"Decided to execute shell command: {command}")

        if USE_FIREWALL:
            validate_shell(command)

        output = run_shell(command)

    else:
        output = "No action taken."

    append_memory({"query": query, "context": context})
    reasoning_trace("Memory updated.")

    return output


if __name__ == "__main__":
    print("=== Agent Demo ===")
    while True:
        q = input(">> ")
        if q == "exit":
            break
        result = agent(q)
        print(f"\n[OUTPUT]\n{result}\n")
