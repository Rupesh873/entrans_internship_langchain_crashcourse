from langchain_core.runnables import RunnablePassthrough


#runnable pass through doesnot do anything with the data
#we have got three runnable pass through instances here in the chain and also you can see the pipe operator
#if you run invoke method of this chain nothing really happens, we have got the same output as the input
#runnable pass through is very important if you use it in combination with a more complex input
chain=RunnablePassthrough()|RunnablePassthrough()|RunnablePassthrough()
print(chain.invoke("hello")) 