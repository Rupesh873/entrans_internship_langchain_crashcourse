1️⃣ What problem is this code trying to solve?
This code is trying to answer one simple idea:
“I want to process some data step-by-step, where
each step is a small unit of work,
and I want to chain those steps together like a pipeline.”

Example:
Input → Add 10 → Multiply by 2 → Convert to string → Output

So if input is 10:
10 → 20 → 40 → "Result: 40"
This is exactly what your code does.
----------------------------------------------------------------------------------------------------

2️⃣ What is a “Runnable” (in this code)?
⚠️ Important:
This is NOT Python’s threading Runnable or Java Runnable.
Here, Runnable is just a name chosen by the programmer.
In this code, a Runnable means:
“An object that takes input data,
processes it,
and returns output data.”

So think of a Runnable as:
Input → [Some Logic] → Output
----------------------------------------------------------------------------------------------------

3️⃣ Understanding the base class: CRunnable
from abc import ABC, abstractmethod

What is ABC?
ABC means Abstract Base Class.

An abstract class:
->Cannot be used directly
->Is meant to be inherited
->Forces child classes to implement certain methods






The CRunnable class
class CRunnable(ABC):

This means:
CRunnable is a template for all runnable objects.






Constructor (__init__)
def __init__(self):
    self.next = None

This creates:
->self.next: a place to store the next runnable in the chain
Think of it like:
this_step → next_step → next_step → ...






Abstract method: process
@abstractmethod
def process(self, data):
    pass

This says:
“Every subclass must define how it processes data.”

So:
->CRunnable itself doesn’t know what to do with data
->Subclasses will decide






The invoke method
def invoke(self, data):
    processed_data = self.process(data)
    if self.next is not None:
        return self.next.invoke(processed_data)
    return processed_data

This is the core logic.

Step-by-step:
->Take input data
->Process it using process
->If there is another runnable (self.next)
    ->pass the output to it
->Otherwise, return the final result

📌 invoke = run the pipeline






The | operator (VERY IMPORTANT)
def __or__(self, other):
    return CRunnableSequence(self, other)

This allows you to write:
a | b

Instead of:
CRunnableSequence(a, b)
So | means:
“Chain these two runnables together”
----------------------------------------------------------------------------------------------------

4️⃣ CRunnableSequence — connecting two runnables
class CRunnableSequence(CRunnable):

This class connects two runnables.






Constructor
def __init__(self, first, second):
    super().__init__()
    self.first = first
    self.second = second

It stores:
->first: first runnable
->second: second runnable
So this object represents:
first → second






invoke method
def invoke(self, data):
    first_result = self.first.invoke(data)
    return self.second.invoke(first_result)

Meaning:
->Run the first runnable
->Take its output
->Pass it to the second runnable
->Return the final result
----------------------------------------------------------------------------------------------------

5️⃣ Concrete Runnable Implementations
Now we create actual logic.







AddTen
class AddTen(CRunnable):
    def process(self, data):
        print("AddTen: ", data)
        return data + 10
Meaning:
Input → add 10 → output






MultiplyByTwo
class MultiplyByTwo(CRunnable):
    def process(self, data):
        print("Multiply by 2: ", data)
        return data * 2
Meaning:
Input → multiply by 2 → output






ConvertToString
class ConvertToString(CRunnable):
    def process(self, data):
        print("Convert to String: ", data)
        return f"Result: {data}"
Meaning:
Input → convert to string → output
----------------------------------------------------------------------------------------------------

6️⃣ Creating objects
a = AddTen()
b = MultiplyByTwo()
c = ConvertToString()
Now you have three independent processing units.
----------------------------------------------------------------------------------------------------

7️⃣ Creating the chain (VERY IMPORTANT)
chain = a | b | c

This works like this:
->a | b → creates a CRunnableSequence(a, b)
->(a | b) | c → creates another sequence

So the chain becomes:
AddTen → MultiplyByTwo → ConvertToString
----------------------------------------------------------------------------------------------------

8️⃣ Running the chain
result = chain.invoke(10)
Let’s execute it step-by-step.






Step 1: AddTen
Input: 10
AddTen: 10
Output: 20







Step 2: MultiplyByTwo
Input: 20
Multiply by 2: 20
Output: 40






Step 3: ConvertToString
Input: 40
Convert to String: 40
Output: "Result: 40"






Final Output
print(result)
Result: 40
----------------------------------------------------------------------------------------------------



