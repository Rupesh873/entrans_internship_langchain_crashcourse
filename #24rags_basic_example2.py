import os
from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings


#define the persistent directory
current_dir=current_dir=os.path.dirname(os.path.abspath(__file__))
persistent_directory=os.path.join(current_dir,"chroma_db")


#define the embedding model
#Uses the same embedding model as before
#⚠️ This must match the model used during vector creation
#(otherwise similarity search will break)
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")



#load the existing vector store with embedding function 
db=Chroma(persist_directory=persistent_directory, embedding_function=embeddings)
'''
Loads the already-created Chroma database from disk
Attaches the embedding function so:
Your query can be converted into a vector
It can be compared against stored vectors
👉 No embeddings are created again here
👉 You’re only querying the existing ones
'''


#define the users question
query="give me datascience roadmap?"


#retrieve relevant documents based on the query
retriever=db.as_retriever(search_type="similarity_score_threshold",search_kwargs={"k":3,"score_threshold":0.2})
'''
Converts the vector store into a retriever
search_type="similarity_score_threshold" means:
Only return documents whose similarity score ≥ threshold
k=3 → return at most 3 documents
score_threshold=0.5 → filters out weak matches
'''
relevant_docs=retriever.invoke(query)
'''
Steps happening internally:
Query is converted into an embedding
Compared with stored embeddings
Best-matching chunks are returned
relevant_docs is a list of Document objects
'''


#display the relevant results with metadata
print("\n---relevant documents---")
for i,doc in enumerate(relevant_docs,1):
    print(f"document {i}:\n {doc.page_content}\n")
    if doc.metadata:
        print(f"source: {doc.metadata.get("source","unknown")}\n")
        '''
        Prints metadata like:
        PDF file path
        Page number (if available)
        "unknown" is used if metadata key doesn’t exist
        '''