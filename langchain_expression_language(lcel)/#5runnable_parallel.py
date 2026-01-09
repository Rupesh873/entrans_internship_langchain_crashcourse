from langchain_core.runnables import RunnablePassthrough, RunnableLambda, RunnableParallel


# RunnableParallel takes ONE input, sends the SAME input to multiple runnables, collects their outputs, and returns them as a dictionary.   
chain1= RunnableParallel({"x":RunnablePassthrough(),"y":RunnablePassthrough()})
print(chain1.invoke("hello"))
print(chain1.invoke({"input1":"hello","input2":"goodbye"}))#this dictionary is one single input


chain2=RunnableParallel({"x":RunnablePassthrough(),"y":lambda z: z["input2"]}) #z=the dictionary passed in, z["input2"] gives the value of the key input2
print(chain2.invoke({"input1":"hello","input2":"goodbye"}))