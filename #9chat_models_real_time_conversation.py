from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv
import os


#load environment variables from .env
load_dotenv("langchain_crashcourse.env")


#create a chatopenai model
llm=ChatOpenAI(model="gpt-4o-mini")


chat_history=[] #use a list to store messages 


#set an initial system message(optional)
system_message= SystemMessage(content="you are a helpful ai assistant")
chat_history.append(system_message) #adding system message to the chathistory


#chat loop
while True:
    query=input("you:")
    if query.lower()=="exit":
        break
    chat_history.append(HumanMessage(content=query)) #add user message
    #genai response using history
    result= llm.invoke(chat_history)
    response=result.content
    chat_history.append(AIMessage(content=response))
    print(f"ai: {response}")

print("-----message history-----")
print(chat_history)