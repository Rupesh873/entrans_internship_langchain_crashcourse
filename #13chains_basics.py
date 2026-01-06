from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI


#load environment from .env
load_dotenv("langchain_crashcourse.env")


#create a chatopenai model
llm=ChatOpenAI(model="gpt-4o-mini")


#define prompt templates(no need for separate runnable chains)
prompt_template=ChatPromptTemplate.from_messages([("system","you are a facts expert who knows facts about {animals}"),
                                                  ("human","tell me {fact_count} facts.")])


#create the combined chain using langchain expression language(lcel)
chain=prompt_template|llm|StrOutputParser() #chain=prompt_templates|llms
#the pipe operator is going to be chain for us
#pipe operator is going to connect different tasks together
#so once the prompt_template tasks is done we pass in the result to the next tasks llm and now when the response comes back from the llm it is then passed into an other task which is basically just a function called string output parser
#stroutputparser- it is just going to extract the content property alone


#run the chain 
result= chain.invoke({"animals":"white horn rhino","fact_count":10})


#output
print(result)