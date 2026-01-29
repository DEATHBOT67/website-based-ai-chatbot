def init_memory():
    return []


def add_to_memory(memory, question, answer):
    memory.append({"question": question, "answer": answer})
    return memory


def get_memory_context(memory, limit=3):
    """
    Returns last few interactions as context (session-only)
    """
    context = ""
    for item in memory[-limit:]:
        context += f"Q: {item['question']}\nA: {item['answer']}\n"
    return context
