from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings

from langchain.vectorstores import Chroma

loader = TextLoader(r"C:\Users\shali\Documents\practice_level_3\rag_notes.txt")
document = loader.load()
print(document)

splitter = RecursiveCharacterTextSplitter(chunk_size = 100,chunk_overlap = 20)
chunk_text = splitter.split_documents(document)
print(len(chunk_text))
print(chunk_text)

embadiing_model = HuggingFaceEmbeddings(model_name = "sentence-transformers/all-MiniLM-L6-v2")

vector_store = Chroma.from_documents(chunk_text,embadiing_model,persist_directory="./chroma_db")
vector_store.persist()

retriver = vector_store.as_retriever()
docs = retriver.invoke("what is ai?")
print(docs)