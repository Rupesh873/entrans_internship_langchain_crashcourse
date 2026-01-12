from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableLambda
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


#load environment variables from .env 
load_dotenv("langchain_crashcourse.env")


#create a chatopenai model
llm=ChatOpenAI(model="gpt-4o-mini")


#define prompt templates
animal_facts_template=ChatPromptTemplate.from_messages([("system","you like telling facts and you are telling facts about {animals}."),
                                                        ("user","tell me {count} facts")])


#define a prompt template for translation to french
translation_template=ChatPromptTemplate.from_messages([("system","you are a translator and convert the proviided text into {language}"),
                                                       ("human","translate the following text to {language}:{text}")])


#define additional processing steps using runnablelambda
count_words=RunnableLambda(lambda x: f"word count: {len(x.split())} \n {x}")
prepare_for_translation=RunnableLambda(lambda output:{"text":output,"language":"french"})


#create a combined chain using langchain expression language(lcel)
chain=animal_facts_template|llm|StrOutputParser()|prepare_for_translation|translation_template|llm|StrOutputParser()


#run the chain
print(chain.invoke({"animals":"love birds","count":2}))