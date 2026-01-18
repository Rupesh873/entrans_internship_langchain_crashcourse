import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import ChatOpenAI
from langchain_community.embeddings.huggingface import HuggingFaceEmbeddings


#define the directory containing the text files and the persistent directory
current_dir=os.path.dirname(os.path.abspath(__file__))
books_dir=os.path.join(current_dir,"Data Science from Scratch.pdf")
db_dir=os.path.join(current_dir,"chroma_db")
persistent_directory=os.path.join(current_dir,"chroma_db_with_metadata")


print("*"*10)
print(current_dir)
print(f"books directory: {books_dir}")
print(db_dir)
print(f"persistent_directory:{persistent_directory}")
print("*"*10)


#check if chroma vector store already exists 
if not os.path.exists(persistent_directory):
    print("persistent directory doesnot exists. initializing the vector store...")

    #ensure the book directory exists
    if not os.path.exists(books_dir):
        raise FileNotFoundError(f"the directory {books_dir} does not exist. please check the path.")
    
    #list all text files in the directory 
    book_files=[f for f in os.listdir(current_dir) if f.endswith(".pdf")]

    #read the text content from each file and store it with metadata
    documents=[]
    for f in book_files:
        file_path=os.path.join(current_dir,f)
        loader=PyPDFLoader(file_path)
        book_docs=loader.load()
        for g in book_docs:
            print(f"g:{g}\n;g.metadata:{g.metadata}")
            g.metadata={"source":f}
            documents.append(g)
            print("\n"*20)
            print(documents)
            print("\n"*20)

    #split the documents into chunks
    text_splitter= RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=50)
    docs=text_splitter.split_documents(documents)

    #display the information about the split documents
    print("\n---documents chunk information---")
    print(f"number of document chunks : {len(docs)}")

    #create embeddings
    print("\n---creating embeddings---")
    '''embeddings=OpenAIEmbeddings(
       model="text-embedding-3-small''' #openai embeddings costs more so we are moving to hugging face free embeddings
    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    #update to valid embedding model if needed
    print("\n ---finished creating embeddings---")

    #create a vector store and persist it 
    print("\n---creating vector store---")
    db=Chroma.from_documents(docs,embeddings,persist_directory=persistent_directory)
    print("\n---finished creating vector store---")

else:
    print("vector store already exist no need to initialize")