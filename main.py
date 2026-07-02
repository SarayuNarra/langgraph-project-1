from langgraph.graph import StateGraph
from langgraph.graph import START,END
from typing import TypedDict

class MyState(TypedDict):
    message:str
    username:str

def greeting_node(state: MyState):
    username=state.get("username","Guest")
    state["message"]=f"Welcome {username}"
    return state

def uppercase_node(state: MyState):
    state["message"]=state["message"].upper()
    return state

graph=StateGraph(MyState)

graph.add_node("greeting",greeting_node)
graph.add_node("uppercase",uppercase_node)

graph.add_edge(START,"greeting")
graph.add_edge("greeting","uppercase")
graph.add_edge("uppercase",END)

app=graph.compile()

result=app.invoke(
    {
        "message":"",
        "username":"Sarayu"
    }
)

print(result)