import os
from dotenv import load_dotenv
from google import genai 
from google.genai import Client

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

def question_generator(user_prompt):
    prompt = "Generate questions from the following content:\n\n" + user_prompt
    response = client.models.generate_content (
        model = "gemini-2.5-flash",
        contents = user_prompt
    )
    return response 
     

output =question_generator("Generative AI.")
print(output.text)
    
    #complete this function
