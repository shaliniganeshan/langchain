from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader(r"C:\Users\shali\Downloads\ShaliniGanesan (2).pdf")
document = loader.load()
print(len(document))
# print(document[0].page_content)