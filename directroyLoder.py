# from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader
# loader = DirectoryLoader(
#     path='stack',
#     glob='*.pdf',
#     loader_cls=PyPDFLoader
# )

# doc = loader.load()
# print(len(doc))
# print(doc[0].page_content)
# print(doc[0].metadata)



# directory is used when there is multiple files in a folder and we want to load all the files at once. It is also used when we want to load files of different formats. For example, if we have a folder that contains both text files and pdf files, we can use directory loader to load all the files at once. We can also specify the glob pattern to load only specific types of files. For example, if we want to load only pdf files, we can specify glob='*.pdf'.

from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader
loader = DirectoryLoader(
    path='stack',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)

doc = loader.lazy_load()
# print(len(doc))
for document in doc:
    print(document.page_content)
    print(document.metadata)
