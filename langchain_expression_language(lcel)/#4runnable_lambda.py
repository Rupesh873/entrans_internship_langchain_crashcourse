from langchain_core.runnables import RunnableLambda,RunnablePassthrough


#sometimes you just want run custom functions and to do this you need to wrap custom function into a runnable lambda 
#so because this normal function does not share the runnable interface and has no invoke method but, the runnable lamda exactly provides that so we just pass in a function to that runnable lambda
def input_to_upper(input:str):
    output=input.upper()
    return output


#we pass in the function to the runnable lambda, and the input gets converted to the whatever we want to
#in this example we are converting it to the upper case
chain=RunnablePassthrough()|RunnableLambda(input_to_upper)|RunnablePassthrough()
print(chain.invoke("hello"))

