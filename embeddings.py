from langchain_huggingface import HuggingFaceEmbeddings

embedding_model = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

text= 'how are you?'
doc = ['Hello, how are you?','I am fine, thank you!','What is your name?']


vector = embedding_model.embed_query(text) # for a single text query, the embed_query method is used to generate a vector representation of the input text. This vector can be used for various tasks such as semantic search, clustering, or classification.
vecors = embedding_model.embed_documents(doc) # for a list of documents, the embed_documents method is used to generate vector representations for each document in the list. This is useful for tasks such as document similarity, information retrieval, or building a vector database.

print(vector)