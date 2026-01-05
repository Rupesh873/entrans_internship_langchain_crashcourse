#example source: https://python.langchain.com/v0.2/docs/integrations/memory/google_firestore/


from langchain_openai import ChatOpenAI
from google.cloud import firestore
from langchain_google_firestore import FirestoreChatMessageHistory
from dotenv import load_dotenv


'''
steps to replicate this example:
1.create a firebase account
2.create a new firebase project 
    -copy the project id
3.create a firestore database in the firebase project
4.install google cloud cli on your computer
    -https://cloud.google.com/sdk/docs/install
    -authenticate the google cloud cli with your google account
    -https://cloud.google.com/docs/authentication/provide-credentials-adc#local-dev
    -set your default project to the new firebase project you created
5.enable the firestore api in the google cloud console:
    -https://console.cloud.google.com/apis/enableflow?apiid=firestore.googleapis.com&project=crewai-automation
'''


load_dotenv("langchain_crashcourse.env")


#setup firebase firestore
#firestore- document based nosql database
PROJECT_ID="langchaincrashcourse-a0519"
SESSION_ID="langchaincrashcourse01020304050607"
COLLECTION_NAME="langchain_crashcourse_chat_history"


#two ways to authenticate firestore from python
#1.service account key
#2.gcloud application default credentials(more secure than service account key)


#initialize firestore client
print("initializing firestore client...")
client=firestore.Client(project=PROJECT_ID)


#initialize the firestore chat message history
print("initializing firestore chat message history")
chat_history= FirestoreChatMessageHistory(session_id=SESSION_ID, collection=COLLECTION_NAME, client= client)


print("chat history initialized")
print("current chat history:",chat_history.messages)


#initialize the chat models
llm= ChatOpenAI()
print("start chatting with ai. type 'exit' to quit")


while True:
    human_input=input("user:")
    if human_input.lower()=="exit":
        break
    chat_history.add_user_message(human_input) #add user message
    #genai response using history
    ai_response= llm.invoke(chat_history.messages)
    chat_history.add_ai_message(ai_response)
    print(f"ai: {ai_response.content}")