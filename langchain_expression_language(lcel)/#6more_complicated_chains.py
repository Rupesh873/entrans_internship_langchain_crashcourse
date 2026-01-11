from langchain_core.runnables import RunnableParallel,RunnablePassthrough,RunnableLambda

#nested chains
def find_keys_to_uppercase(input: dict):
    output=input.get("input","not found").upper()
    return output


chain1=RunnableParallel({"x":RunnablePassthrough()|RunnableLambda(find_keys_to_uppercase),"y":lambda z: z["input2"]})
print(chain1.invoke({"input3":"hello","input2":"goodbye"}))


chain2=RunnableParallel({"x":RunnablePassthrough()})


def assign_func(input):
    return 100


def multiply(input):
    return input*10


print(chain2.invoke({"input":"hello","input2":"goodbye"}))


#assign allows adding keys in the chain
chain3=RunnableParallel({"x":RunnablePassthrough()}).assign(extra=RunnableLambda(assign_func))#this assign adds new keys and values to the old output dictionary
#here extra is the key name and the output of the runnablelambda(assign_func) is the value of this key


result=chain3.invoke({"input":"hello","input2":"goodbye"})
print(result)


#combine multiple chains(incl. coercion)
def extractor(input:dict):
    return input.get("extra","key not found")


def cupper(input: str):
    return str(input).upper()


new_chain=RunnableLambda(extractor)|RunnableLambda(cupper)
print(new_chain.invoke({"extra":"test"}))


final_chain=chain3|new_chain
print(final_chain.invoke({"input":"hello","input2":"goodbye"}))