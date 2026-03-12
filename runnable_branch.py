from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableBranch,RunnableLambda

from dotenv import load_dotenv
load_dotenv()

model = ChatOpenAI(model="gpt-4o-mini")
math_prompt_tempate = PromptTemplate.from_template(
    "Solve the math problem: {question}"
)
gen_prompt_tempate = PromptTemplate.from_template(
    "Answer the question: {question}"
)
parser = StrOutputParser()

def find_question_type(question):
    type_= False
    print(question)
    for i in ["+" , "-" , "*",  "/"]:
        if i in list(str(question)):
            type_ = True
            break
        else:
            type_ = False
    return type_

math_chain = math_prompt_tempate | model | parser
gen_chain = gen_prompt_tempate | model | parser

type_= RunnableLambda(find_question_type)
branch = RunnableBranch(
    (type_,math_chain),
    gen_chain
)

print(branch.invoke({"question": "5 + 3"}))