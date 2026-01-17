import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
#from langchain_openai import OpenAIEmbeddings
#openai embeddings cost more so im using huggingface free embeddings
from langchain_community.embeddings.huggingface import HuggingFaceEmbeddings


#pip install chromadb- this will contain all the core modules needed to create the vector store
#pip install langchain-chroma- this will be a wrapper that connects our langchain application with the vector store


#define the directory containing the text file and persistent directory 
current_dir=os.path.dirname(os.path.abspath(__file__))
file_path=os.path.join(current_dir,"Data Science from Scratch.pdf")
persistent_directory=os.path.join(current_dir,"chroma_db")


#check if the chroma vector store already exists
if not os.path.exists(persistent_directory):
    print("persistent directory does not exists. initializing the vector store")
    #ensure the text files exists
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"the file {file_path} does not exist, please check the path")
    
    #read the text content from the file 
    loader=PyPDFLoader(file_path)
    documents=loader.load()

    #split the documents into the chunks
    text_splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=50)
    docs=text_splitter.split_documents(documents)

    #display information about the split documents
    print("\n---document chunks information---")
    print(f"number of documents chunks: {len(docs)}")
    print(f"sample chunk:\n{docs[0].page_content}\n")

    #create embeddings
    print("\n---creating embeddings---")
    '''embeddings=OpenAIEmbeddings(
       model="text-embedding-3-small''' #openai embeddings costs more so we are moving to hugging face free embeddings
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    #update to valid embedding model if needed
    print("\n ---finished creating embeddings---")

    #create the vector store and persist it automatically 
    print("\n---creating vector store---")
    db=Chroma.from_documents(docs,embeddings,persist_directory=persistent_directory)
    print("\n---finished creating vector store---")

else:
    print("vector store already exist no need to initialize")
