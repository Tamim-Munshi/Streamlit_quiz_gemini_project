from google import genai
from dotenv import load_dotenv
import os 
from PIL import Image
from gtts import gTTS 
import io

#loading the environment variable 

load_dotenv()

my_api_key = os.getenv("GEMINI_api_KEY")

#initializing a client 

client =  genai.Client(api_key= my_api_key)

#note generator 
def note_generator(images):
    prompt= """sumarize the picture in note format at max 100 words 
    make sure to add necessary markdown to differentiate section"""
    response = client.models.generate_content(
        model= "gemini-3-flash-preview",
        contents=[images,prompt]
    )

    return response.text

def audio_transcription(text):
    speach = gTTS(text,lang = 'en',slow= False)

    audio_buffer = io.BytesIO()
    speach.write_to_fp(audio_buffer)

    return audio_buffer

def quiz_generator(image,difficulity):

    prompt= (f"generate 3 quizes based on the {difficulity}.make sure to add markdown.and at last give the answer with an explenation")
    response = client.models.generate_content(
        model= "gemini-3-flash-preview",
        contents=[image,prompt]
    )
    return response.text