from langgraph.graph import StateGraph

class State(dict):
    pass

async def prepare_examples(state):
    # You will later fetch from DB (important)
    state["examples"] = state.get("examples", "No examples provided")
    return state

async def generate(state):
    from app.services.generator import generate_question

    result = await generate_question(
        state["concept"],
        state["difficulty"],
        state["examples"]
    )

    state["result"] = result
    return state


def build_graph():
    graph = StateGraph(State)

    graph.add_node("prepare", prepare_examples)
    graph.add_node("generate", generate)

    graph.set_entry_point("prepare")
    graph.add_edge("prepare", "generate")

    return graph.compile()