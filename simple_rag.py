from langchain_community.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

loader = TextLoader(r"C:\Users\shali\Documents\practice_level_3\rag_notes.txt")
document = loader.load()
document_text = document[0].page_content
print(document[0].page_content[:200])

splitter = RecursiveCharacterTextSplitter(
        chunk_size = 100,
        chunk_overlap = 20
)
chunk_text = splitter.split_documents(document)
print(chunk_text)
print(len(chunk_text))