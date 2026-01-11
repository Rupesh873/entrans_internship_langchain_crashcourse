#langchain expression language(lcel)= backbone of the langchain framework

#you will see how langchain does it special piping syntax under the hood
#we will create our own class with typical lcel syntax with the pipes
#then we will explore the most important runnable classes: runnable passthrough, runnable lambda, runnable parallel


#A Runnable is any object in LangChain that takes an input and produces an output.
#A Runnable is any LangChain object that takes input and returns output using the Runnable interface (e.g., .invoke()).
#The Runnable interface is the set of rules (methods) that an object must have to be a Runnable.
#A list of methods that an object must have so other code knows how to use it.


#runnables-> objects or instances of the class that implements runnable interface
#runnable interface-> methods or functions inside a class 
#runnable class -> class which has runnable interface or methods or which inherits the base class runnable directly or indirectly
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv


load_dotenv("langchain_crashcourse.env")


#creating instances of the classes we imported
prompt=ChatPromptTemplate.from_template("tell me a short joke about {topic}.")
model=ChatOpenAI(model="gpt-4o-mini")
output_parser=StrOutputParser()


chain=prompt|model|output_parser


result=chain.invoke({"topic":"ice cream"}) #dictionary we pass in here must match the variable in chatprompttemplate
print(result)
