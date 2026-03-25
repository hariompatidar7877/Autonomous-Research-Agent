from langgraph.checkpoint.memory import MemorySaver


def get_checkpointer():

    memory = MemorySaver()

    return memory