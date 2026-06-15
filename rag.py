from langchain_community.document_loaders import TextLoader

loader = TextLoader("knowledge/company_info.txt")

documents = loader.load()

print(documents)