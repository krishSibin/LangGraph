from typing import TypedDict
from langgraph.graph import StateGraph


# define state of graph
class AgentState(TypedDict):
    name:str
    age:str
    final:str

# define the node of the graph
def firstNode(state:AgentState)->AgentState:
    """This is your first node"""
    state['final']="Hi,"+ state['name']
    return state

def secondNode(state:AgentState)->AgentState:
    """This is your second node"""
    state['final']=state['final']+ " You are "+ state['age'] + " years old"
    return state


graph=StateGraph(AgentState)
graph.add_node("firstNode",firstNode)
graph.add_node("secondNode",secondNode)

graph.set_entry_point("firstNode")
graph.add_edge("firstNode","secondNode")
graph.set_finish_point("secondNode")

compiledGraph=graph.compile()

result=compiledGraph.invoke({"name":"John","age":"20"})
print(result['final'])

