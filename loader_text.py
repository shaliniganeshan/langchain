from langchain_community.document_loaders import TextLoader



loader = TextLoader(r"C:\Users\shali\Documents\practice_level_2\notes.txt")
loader = loader.load()

print(loader[0].metadata)
print(loader[0].page_content)
print(loader[0].page_content[:200])