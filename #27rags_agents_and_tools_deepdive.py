from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_classic import hub
from langchain.agents import create_agent
from langchain_core.tools import tool
import datetime


load_dotenv("langchain_crashcourse.env")


@tool
def get_system_time(format: str= "%Y-%m-%d %H:%M:%S"):
    '''returns the current date and time in the specified format'''
    current_time=datetime.datetime.now()
    formatted_time= current_time.strftime(format)
    return formatted_time


llm=ChatOpenAI(model="gpt-4o-mini")


query="what is the current time? and add two hours to that time?"


#prompt_template=PromptTemplate.from_template("{input}")
'''replacing this part for the prompt template and instead we are going to use the react prompt template from langchainhub'''
prompt_template=hub.pull("hwchase17/react").template #im going to specify the exact repository and file 
#hwchase17/react- this is the organization space of harrison chase who is the creator of langchain.
#so inside of this repository we want the access to the react prompt template 


tools=[get_system_time]
#this is going to be a list. 
#we can provide a lot of tools to the agent and depending on what the agent is solving at that particular point of time it can use the right tool to get the job done. 
#it could be a google search tool, an email sending tool etc.
#in this case we need to create the get system time tool and this is going to let the agent access the current time. 


agents=create_agent(model=llm,tools=tools,system_prompt=prompt_template) #passing chatopenai model, tools, prompt template

result=agents.invoke({"messages":[{"role":"user","content":query}]})

#chain=prompt_template|llm|StrOutputParser()
# result=chain.invoke({"input":query})
print(result)
#the llm cannot access real time
#the reason why this happens because llms by itself cannot access real time data. they are trained on some data and they usually have a cut off date as well. 
#but if i asking something that happened today morning chances are it does not know and this is a perfect example where we can give more ability to the llm by creating an agent and now that agent can then use a tool to figure out the current time. 



#pip install langchainhub
'''
->on a high level it lets us use other peoples prompt templates from the internet.
->so instead of writing my own im going to use someone else
->in this example im going to need the react prompt template. instead of prompttemplate we are using the react prompt template from the langchain hub.
'''