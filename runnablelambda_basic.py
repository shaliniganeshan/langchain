from langchain_core.runnables import RunnableLambda

def isupper_(text):
    print(text)
    return text.upper()

runnable = RunnableLambda(isupper_)

print(runnable.invoke("hello langchain"))