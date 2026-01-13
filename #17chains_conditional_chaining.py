from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableBranch


'''
from langchain_core.runnables import RunnableBranch

branch = RunnableBranch(
    (condition_1, runnable_1),
    (condition_2, runnable_2),
    default_runnable
)



🔍 What each part means
-> condition_n → a callable: input → True / False
-> runnable_n → any Runnable (LLM, chain, lambda, etc.)
-> default_runnable → runs if no condition matches (optional but recommended)
'''


#load the variables from the .env
load_dotenv("langchain_crashcourse.env")


#create a chatopenai model
llm=ChatOpenAI(model="gpt-4o-mini")


#define prompt templates for different feedback types
positive_feedback_template=ChatPromptTemplate.from_messages([("system","you are a helpful assistant"),
                                                             ("human","generate a thankyou note for this positive feedback: {feedback}.")])


negative_feedback_template=ChatPromptTemplate.from_messages([("system","you are a helpful assistant"),
                                                             ("human","generate a response addressing this negative feedback: {feedback}.")])


neutral_feedback_template=ChatPromptTemplate.from_messages([("system","you are a helpful assistant"),
                                                            ("human","generate a request for more details for this neutral feedback: {feedback}.")])


escalate_feedback_template=ChatPromptTemplate.from_messages([("system","you are a helpful assistant"),
                                                             ("human","generate a message to escalate this feedback to human agent: {feedback}.")])


#define the feedback classification template
classification_template=ChatPromptTemplate.from_messages([("system","you are a helpful assistant"),
                                                          ("human","classify the sentiment of this feedback as positive, negative, neutral or escalate: {feedback}.")])


#define the runnable branches for handling the feedbacks
branches=RunnableBranch(
    (
        lambda x: "positive" in x,positive_feedback_template|llm|StrOutputParser() #positive feedback chain
     ),

     (
         lambda x: "negative" in x, negative_feedback_template|llm|StrOutputParser() #negative feedback chain
     ),

     (
         lambda x: "neutral" in x, neutral_feedback_template|llm|StrOutputParser() #neutral feedback chain
     ),
     escalate_feedback_template|llm|StrOutputParser() #escalate feedback chain  
)


#create the classification chain
classification_chain=classification_template|llm|StrOutputParser()


#combine the classification and the response generation into one chain
chain=classification_chain|branches


#run the chain with an example review
#good review- "the product is excellent. i really enjoyed using it and found it very helpful"
#bad review- "the product is terrible. it broke after just one use and the quality is very poor"
#neutral review- "the product is okay. it works as expected but nothing exceptional"
#default- "im not sure about the product yet. can you tell me more about its features and its benefits?"


review="the product is terrible. it broke after just one use and the quality is very poor"


result=chain.invoke({"feedback":review})


#output the result
print(result)