#second component of langchain
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
#this langchain_core gets automatically installed when we install open ai chat model package..


load_dotenv("langchain_crashcourse.env")


llm=ChatOpenAI(model="gpt-4o-mini")


templates="write a {tone} email to {company} expressing interest in the {position} position, mentioning skill as a key strenght. keep it 4 lines max"
#this prompt only you can understand.. converting this prompt into a format that langchain understands..


prompt_template=ChatPromptTemplate.from_template(template=templates)
print(prompt_template)
#you can see an object with various properties like what the input variables are and also other things


prompt=prompt_template.invoke({"tone":"energetic",
                               "company":"entrans",
                               "position":"ai engineer",
                               "skill":"ai"})
print(prompt)
#output for print(prompt)
'''
input_variables=['company', 'position', 'tone'] input_types={} partial_variables={} messages=[HumanMessagePromptTemplate(prompt=PromptTemplate(input_variables=['company', 'position', 'tone'], input_types={}, partial_variables={}, template='write a {tone} email to {company} expressing interest in the {position} position, mentioning skill as a key strenght. keep it 4 lines max'), additional_kwargs={})]
messages=[HumanMessage(content='write a energetic email to entrans expressing interest in the ai engineer position, mentioning skill as a key strenght. keep it 4 lines max', additional_kwargs={}, response_metadata={})]
'''

print("*"*10,end="\n")


#sending the prompt above to the chatmodel
#take a prompt, make it into a template and sending it to the llm 
result=llm.invoke(prompt)
print(result.content)


print("*"*10)
#list of tuples
messages=[("system","you are a comedian who tells jokes about {topic}."),
          ("human","tell me {joke_count} jokes."),]
prompt_template1=ChatPromptTemplate.from_template(messages)
prompt1=prompt_template1.invoke({"topic":"police thief jokes","joke_count":5})
print(prompt1)
print("*"*10)
result=llm.invoke(prompt1)
print(result.content)