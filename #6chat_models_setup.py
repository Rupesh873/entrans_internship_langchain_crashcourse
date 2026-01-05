from langchain_openai import ChatOpenAI
#from langchain.chat_models import ChatOpenAI
from dotenv import load_dotenv
import os


load_dotenv("langchain_crashcourse.env") #no need to pass anything if your file name is '.env' 


llm=ChatOpenAI(model="gpt-4o-mini")#,api_key=os.getenv("OPEN_API_KEY"))-> you need to use this if you dont use the exact variable 'OPENAI_API_KEY' and use something else


#to make an api call to openai use llm.invoke()
#anytime we want to make any sort of calls to the llm, just remember this is going to be the magic keyword that you have to remember invoke
result= llm.invoke("what is the square root of 49?")#we can pass any string inside this
print(result)
