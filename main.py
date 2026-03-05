from typing import TypedDict
from langgraph.graph import StateGraph


# define state of graph
class AgentState(TypedDict):
    msg:str

# define the node of the graph

def greeting(state:AgentState)->AgentState:
    state['msg']= "Hello," + state['msg'] + " How are you?"

    return state

graph=StateGraph(AgentState)

graph.add_node("greeting",greeting)
graph.set_entry_point("greeting")
graph.set_finish_point("greeting")

compiled=graph.compile()
result=compiled.invoke({"msg":"John"})
print(result['msg'])

