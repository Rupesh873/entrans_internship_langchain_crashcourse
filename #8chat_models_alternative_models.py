from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage
from dotenv import load_dotenv
import os


load_dotenv("langchain_crashcourse.env")


messages=[SystemMessage("solve the following math problems"), 
          HumanMessage("what is the (7**7)**(1/7)")]


#-----langchain openai model-----
llm1=ChatOpenAI(model="gpt-4o-mini")
result1= llm1.invoke(f"answer from openai: {messages}")
print(result1.content)


#-----anthropic chat model-----
llm2=ChatAnthropic(model="claude-haiku-4-5-20251001")
result2=llm2.invoke(f"answer from anthropic: {messages}")
print(result2.content)


#-----google chat model-----
llm3=ChatGoogleGenerativeAI(model="gemini-2.5-flash-lite")
result3=llm3.invoke(f"answer from google: {messages}")
print(result3)

