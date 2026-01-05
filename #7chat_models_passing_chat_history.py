from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os


load_dotenv("langchain_crashcourse.env")


llm=ChatOpenAI(model="gpt-4o-mini")


message=[SystemMessage("you are an expert in social media content stratergy"),
         HumanMessage("give me a short tip to create engaging posts on instagram"),
         AIMessage("To create engaging posts on Instagram, focus on storytelling. " \
         "Share a personal anecdote or behind-the-scenes insight related to your image or video. " \
         "Use captivating visuals, relatable captions, and include a call-to-action like asking followers to share their thoughts or experiences in the comments. " \
         "This encourages interaction and builds a sense of community around your content."),
         HumanMessage("what do you mean by anecdote?")]
#copied the response of human message and then putting it inside the ai message

result= llm.invoke(message)


print(result.content)