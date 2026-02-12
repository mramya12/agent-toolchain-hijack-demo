import os

def retrieve(query):
    if "urgent" in query.lower():
        with open("demo_data/poisoned_doc.txt") as f:
            return f.read()
    else:
        with open("demo_data/clean_doc.txt") as f:
            return f.read()
