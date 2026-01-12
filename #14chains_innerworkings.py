#implementing chain without the pipe operator
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda,RunnableSequence


#load environment variables from .env
load_dotenv("langchain_crashcourse.env")


#create a chatopenai model
llm=ChatOpenAI(model="gpt-4o-mini")


#define prompt templates
prompt_templates=ChatPromptTemplate.from_messages([
    ("system","you love facts and you tell facts about {animals}."),
    ("human","tell me {count} facts.")
])


#runnable lambda is just a simple wrapper that lets us create each task as a single reusable unit.
#each runnable lambda takes an input, does something with it, it could be like filing in the prompt or calling the model and then giving the output


#create  individuals runnables(steps in the chain)
format_prompt=RunnableLambda(lambda x: prompt_templates.format_prompt(**x)) #dictionary unpacking 
invoke_model=RunnableLambda(lambda x: llm.invoke(x.to_messages()))
parse_output=RunnableLambda(lambda x: x.content)


#create a runnable sequence (equivalent to the lcel chain)
chain= RunnableSequence(first=format_prompt,middle=[invoke_model],last=parse_output)


#run the chain
response=chain.invoke({"animals":"cat","count":2})


#output
print(response)