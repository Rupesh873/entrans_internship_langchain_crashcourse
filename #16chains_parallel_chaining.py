from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.runnables import RunnableLambda,RunnableParallel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate


#load environment variables from .env
load_dotenv("langchain_crashcourse.env")


#create a chatopenai model
llm=ChatOpenAI(model="gpt-4o-mini")


#define a prompt template for movie summary
summary_template=ChatPromptTemplate.from_messages([("system","you are a movie critic"),
                                                   ("human","provide me a brief summary of the {movie_name}")])


#define plot analysis step
def analyze_plot(plot):
    plot_template=ChatPromptTemplate.from_messages([("system","you are a movie critic"),
                                                    ("human","analyze the plot:{the_plot}. what are its strength and weakness?")])
    return plot_template.format_prompt(the_plot=plot)
    #format_prompt() only fills the prompt variables, while invoke() runs the runnable (formatting + chaining + model call if present).


#define character analysis step
def analyze_characters(characters):
    character_template=ChatPromptTemplate.from_messages([("system","you are a movie critic"),
                                                         ("human","analyze the characters: {the_characters}. what are their strength and weaknesses?")])
    return character_template.format_prompt(the_characters=characters)


#combine analysis into a final verdict 
def combine_verdicts(plot_analysis,character_analysis):
    return f"plot analysis:\n {plot_analysis}\n\n character_analysis:\n{character_analysis}"


#simplify branches with lcel
plot_branch_chain=(
    RunnableLambda(lambda x: analyze_plot(x))|llm|StrOutputParser()
)


character_branch_chain=(
    RunnableLambda(lambda x: analyze_characters(x))|llm|StrOutputParser()
)


#create the combined chain using langchain expression language(lcel)
chain=(
    summary_template|llm|StrOutputParser()|
    RunnableParallel({"plot":plot_branch_chain,"characters":character_branch_chain})|
    RunnableLambda(lambda x: combine_verdicts(x["plot"],x["characters"]))
)


#run the chain
result= chain.invoke({"movie_name":"inception"})
print(result)