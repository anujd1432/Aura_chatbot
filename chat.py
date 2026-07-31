from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()
model = ChatGroq(model= 'openai/gpt-oss-120b',temperature=0.9,max_tokens=10 )   # temperture greater than 0.7 is considered high, which means the model will generate more creative and diverse responses. A temperature of 0.9 will make the model's output more random and less deterministic.

# max_tokens is the maximum number of tokens that the model can generate in a single response. A token is a unit of text, which can be as short as one character or as long as one word. The default value for max_tokens is 1024, which means that the model can generate up to 1024 tokens in a single response.
response = model.invoke("Hello, how are you?")

print(response.content)
