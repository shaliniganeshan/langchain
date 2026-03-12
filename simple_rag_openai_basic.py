from langchain_openai import OpenAIEmbeddings,OpenAI
from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma

from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain.chains import create_retrieval_chain
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()

loader = TextLoader(r"C:\Users\shali\Documents\practice_level_3\rag_notes.txt")
document = loader.load()


splitter = RecursiveCharacterTextSplitter(
    chunk_size = 100,
    chunk_overlap =20
)
chunks = splitter.split_documents(documents=document)
print(chunks)
embadding = OpenAIEmbeddings()

vector_store = Chroma.from_documents(
    chunks,
    embadding,
    persist_directory="./chroma_db"
)

vector_store.persist()
print(vector_store)

retriver = vector_store.as_retriever(
    search_type = "similarity",
    search_kwargs = {"k":3}
)

llm = OpenAI("gpt-4o-mini",temperature = 0)

prompt = ChatPromptTemplate.from_template(
"""
Answer the question based only on the provided context.

<context>
{context}
</context>

Question: {input}
"""
)

chain = prompt | llm | StrOutputParser()

print(chain.invoke({"topic":"What is Deep Learning?"}))