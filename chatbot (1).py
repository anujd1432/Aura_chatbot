from dotenv import load_dotenv
from langchain_core import messages
from langchain_core import messages
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import HumanMessage, AIMessage,SystemMessage   
load_dotenv()

model = ChatMistralAI(model='mistral-small-2506' )
# Bucket memory allocation
message_funny = [
    SystemMessage(content="You are a funny AI assistant.")
]
message_sad = [
    SystemMessage(content="You are a sad AI assistant.")
]

message_anger =[
    SystemMessage(content="You are an angry AI assistant.")
]


while True:
    choices = input('Choose a mood for the chatbot (funny, sad, angry): ')
    print(f'Welcome to the {choices} chatbot! Type 0 to exit.')
    prompt = input('You:')
    if choices in ['funny','Funny','FUNNY']:
        messages = message_funny
        messages.append(HumanMessage(content=prompt))
        if prompt == '0':
            break
        response = model.invoke(messages)
        messages.append(AIMessage(content=response.content))
    elif choices in ['sad','Sad','SAD']:
        messages = message_sad
        messages.append(HumanMessage(content=prompt))
        if prompt == '0':
            break
        response = model.invoke(messages )
        messages.append(AIMessage(content=response.content))
    elif choices in ['angry','Angry','ANGRY']:
        messages = message_anger
        messages.append(HumanMessage(content=prompt))
        if prompt == '0':
            break
        response = model.invoke(messages )
        messages.append(AIMessage(content=response.content))
    print('Bot:', response.content)