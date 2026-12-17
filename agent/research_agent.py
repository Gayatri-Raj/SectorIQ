from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage
from agent.prompts import SYSTEM_PROMPT

from langgraph.graph import StateGraph, START
from langgraph.graph import MessagesState
from langgraph.prebuilt import ToolNode, tools_condition

from tools.web_search import search_web
from tools.document_search import search_documents
from tools.data_analysis import analyze_dataset

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    temperature = 0
)

tools = [search_web , search_documents , analyze_dataset]

llm_with_tools = llm.bind_tools(tools)

#Define llm node
def call_model(state: MessagesState):
    response = llm_with_tools.invoke(
        state["messages"]
    )
    return {"messages" : [response]}

#Construct the graph
builder = StateGraph(MessagesState)
builder.add_node("llm", call_model)
builder.add_node("tools", ToolNode(tools))

#Workflow
builder.add_edge(START, "llm")
builder.add_conditional_edges("llm", tools_condition)
builder.add_edge("tools","llm")

#Compile the agent
research_agent = builder.compile()

#Execute the agent


# Execute the agent

def research(query: str) -> dict:
    """
    Execute SectorIQ research and return the report
    together with its execution trace.
    """

    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=query)
    ]

    result = research_agent.invoke({"messages": messages})

    execution_trace = []

    for message in result["messages"]:

        if hasattr(message, "tool_calls") and message.tool_calls:
            for tool_call in message.tool_calls:
                execution_trace.append({
                    "type": "Tool selected",
                    "tool": tool_call["name"],
                    "arguments": tool_call.get("args", {})
                })

        if hasattr(message, "name") and message.name:
            execution_trace.append({
                "type": "Tool executed",
                "tool": message.name
            })

    final_message = result["messages"][-1]
    report = final_message.content

    if isinstance(report, list):
        report = "\n".join(
            block["text"]
            for block in report
            if isinstance(block, dict) and "text" in block
        )

    return {
        "report": report,
        "execution_trace": execution_trace
    }


# Standalone execution (only when this file is run directly)
if __name__ == "__main__":

    query = (
        "Analyze the global semiconductor industry, including "
        "market trends, growth drivers, challenges and outlook."
    )

    result = research(query)

    print("\n===== SECTORIQ RESEARCH REPORT =====\n")
    print(result["report"])

    print("\n===== EXECUTION TRACE =====\n")

    for step in result["execution_trace"]:
        print(step)
