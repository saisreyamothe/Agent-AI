from langchain_ollama import ChatOllama
from typing import Annotated,TypedDict,Union
from langgraph.graph import StateGraph,END
from langgraph.prebuilt import ToolNode
from langchain_core.messages import BaseMessage,HumanMessage
from langgraph.graph.message import add_messages
from Tools import Search_tools

class AgentState(TypedDict):
    messages: Annotated[list[BaseMessage],add_messages]

class SearchAgent:
    def __init__(self):
        self.tool=Search_tools
        self.tools=[self.tool]
        self.model=ChatOllama(model="llama3.1",
                              temperature=0).bind_tools(self.tools)
        self.graph=self._create_graph()

    def _call_model(self,state:AgentState):
        response=self.model.invoke(state["messages"])
        return {"messages": [response]}
    def _should_continue(self,state: AgentState):
     last_message=state["messages"][-1]
     if last_message.tool_calls:
         return "tools"
     return END

    def _create_graph(self):
        workflow=StateGraph(AgentState)

        workflow.add_node("agent",self._call_model)
        workflow.add_node("tools",ToolNode(self.tools))

        workflow.set_entry_point("agent")
        workflow.add_conditional_edges("agent",self._should_continue)
        workflow.add_edge("tools","agent")

        return workflow.compile()

    def run(self,query:str):
        inputs={"messages": [HumanMessage(content=query)]}
        result=self.graph.invoke(inputs)
        return result["messages"][-1].content