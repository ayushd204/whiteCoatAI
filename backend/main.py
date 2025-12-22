from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional
from langgraph.graph import StateGraph, START, END
from typing import TypedDict, Annotated
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langgraph.graph.message import add_messages
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.prebuilt import ToolNode, tools_condition
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_google_community import GmailToolkit

from tools import check_availability,schedule_appointment,list_appointments,cancel_appointment, appointments_db, appointment_counter

load_dotenv()
# are all of the environment vars being loaded ?


app = FastAPI(title="WhiteCoat AI Chatbot API")

# configuring CORS since the frontend is in nextjs
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatState(TypedDict):
    messages: Annotated[list[BaseMessage], add_messages]

search_tool = DuckDuckGoSearchRun(region="us-en")
gmail_toolkit = GmailToolkit()
gmail_tools = gmail_toolkit.get_tools()
#these are in-built web search and gmail tools from langchain itself ; 

appointment_tools = [check_availability, schedule_appointment, list_appointments, cancel_appointment, search_tool] + gmail_tools

llm_with_tools = ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite").bind_tools(appointment_tools)

def agent_node(state: ChatState):
    messages = state['messages']
    response = llm_with_tools.invoke(messages)
    return {'messages': [response]}

tool_node = ToolNode(appointment_tools)

#major workflow of the agent
graph = StateGraph(ChatState)
graph.add_node("agent", agent_node)
graph.add_node("tools", tool_node)
graph.add_edge(START, "agent")
graph.add_conditional_edges("agent", tools_condition)
graph.add_edge("tools", "agent")

checkpointer = InMemorySaver()
chatbot = graph.compile(checkpointer=checkpointer)


#pydantic models for data safety ; 
class ChatRequest(BaseModel):
    message: str
    thread_id: Optional[str] = "1"

class ChatResponse(BaseModel):
    response: str
    thread_id: str


#route for testing only
@app.get("/")
async def root():
    return {"message": "WhiteCoat AI Chatbot API", "status": "running"}

#route with main logic ; 
@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    try:
        CONFIG = {
            "configurable": {
                "thread_id": request.thread_id
            }
        }
        
        response = chatbot.invoke(
            {"messages": [HumanMessage(content=request.message)]},
            config=CONFIG
        )
        
        response_text = response['messages'][-1].content
        
        return ChatResponse(
            response=response_text,
            thread_id=request.thread_id
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

