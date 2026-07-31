from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.messages import SystemMessage,HumanMessage,AIMessage

load_dotenv()

llm=ChatGroq(model="Llama-3.3-70B-Versatile")

print("ask any question you want")
print("type quit to to exit")

memory=[
    SystemMessage("you are very intelligent chat bot ")
]


while True:
    user_prompt=input("you:-")
    memory.append(HumanMessage(content=user_prompt))


    if user_prompt in ["quit","Quit","QUIT"]:
        print("thanks for using")
        break

    response=llm.invoke(memory)
    memory.append(AIMessage(content=response.content))
    print(f"bot:-{response.content}")

