from typing import TypedDict
from langgraph.graph import StateGraph


class AgentState(TypedDict):
    name:str
    age:str
    skill:str
    final:str


def firstNode(state:AgentState)->AgentState:
    """This is your first node"""
    state['final']=state['name']+ ", Welcome to the system! "
    return state

def secondNode(state:AgentState)->AgentState:
    """This is your second node"""
    state['final']=state['final']+ " You are "+ state['age'] + " years old"
    return state

def thirdNode(state:AgentState)->AgentState:
    """This is your third node"""
    state['final']=state['final']+ " You have skills in "+ state['skill'] 
    return state

graph=StateGraph(AgentState)

graph.add_node("firstNode",firstNode)
graph.add_node("secondNode",secondNode)
graph.add_node("thirdNode",thirdNode)

graph.set_entry_point("firstNode")
graph.add_edge("firstNode","secondNode")
graph.add_edge("secondNode","thirdNode")
graph.set_finish_point("thirdNode")

compiledGraph=graph.compile()
result=compiledGraph.invoke({"name":"John","age":"20","skill":"Python"})
print(result['final'])