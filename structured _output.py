from pydantic import BaseModel, Field
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_mistralai import ChatMistralAI
load_dotenv()  
model = ChatMistralAI(model ='mistral-small-2506')

template = ChatPromptTemplate([
    ('system',"""You are an expert anime critic with years of experience watching and reviewing anime across all the geners
    Your job is to write honest welll structures reviews
    when given an anime you must
    1.Give a short summary of the plot
    2.metion the animation quality and art style
    3.talk about the character and their development
    4.Highlight and make it standout focusing specially on {focus_area}
    5.Give rating out of 10
    
    Give the review length {review_length}"""),
    ('human','please review the anime {anime_name} and give your honest opinion about it')
])



class AnimeReview(BaseModel):
    summary: str = Field(...,description="Short summary of the plot")
    animation_quality: str = Field(...,description="Evaluation of animation quality and art style")
    character_development: str = Field(...,description="Analysis of character development")
    standout_highlight: str = Field(...,description="Highlight and standout aspects focusing on the specified area")
    rating: int = Field(...,description="Rating out of 10")

# Step2 Build the model which always gives the output in the structure way

StructuredModel = model.with_structured_output(AnimeReview)
while True:
    anime_name =  input("Enter the anime name you want to review: ")
    if anime_name=="0":
        break
    focus_area = input("What should the review focus on,(eg . Story ,animation ,character)")
    review_length = input("What should be the length of the review (eg. short, medium, long)")
    prompt = template.invoke({"anime_name": anime_name, "focus_area": focus_area, "review_length": review_length})
    response = StructuredModel.invoke(prompt)
    print(response.animation_quality)



