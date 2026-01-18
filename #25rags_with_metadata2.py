import os
from langchain_chroma import Chroma
from langchain_community.embeddings.huggingface import HuggingFaceEmbeddings
from langchain_openai import ChatOpenAI
from langchain.messages import HumanMessage,SystemMessage
from dotenv import load_dotenv


load_dotenv("langchain_crashcourse.env")


#define the persistent directory 
current_dir=os.path.dirname(os.path.abspath(__file__))
persistent_directory=os.path.join(current_dir,"chroma_db_with_metadata")


#define the embedding model
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")


#load the existing vector store with embedding function 
db=Chroma(persist_directory=persistent_directory, embedding_function=embeddings)


#define the users query
query='what is datascience?'


#retrieve relevant documents based on the query
retriever=db.as_retriever(search_type="similarity_score_threshold",search_kwargs={"k":3,"score_threshold":0.1})
relevant_docs=retriever.invoke(query)


#display the relevant results with metadata
print("\n---relevant documents---")
for i,doc in enumerate(relevant_docs,1):
    print(f"document {i}:\n {doc.page_content}\n")
    if doc.metadata:
        print(f"source: {doc.metadata.get("source","unknown")}\n")


print("\n"*20)


#combine the query and relevant documents
combined_input=("here are some important documents that might help you to answer the question:"
                +query
                +"\n\nrelevant documents:\n"
                +"\n\n".join([doc.page_content for doc in relevant_docs])
                +"\nplease provide a rough answer based on the provided documents. if the answer is not found in the documents, respond with im not sure..")

#create a chatopenai model
llm=ChatOpenAI(model="gpt-4o-mini")


#define the messages for the model
messages=[
    SystemMessage(content="you are a helpful assistant"),
    HumanMessage(content=combined_input)
]


#invoke the model with the combined input
result=llm.invoke(messages)


#display the full result and content only
print("\n---generated response---\n")
print(result)
print("\ncontent only:\n")
print(result.content)