from fastapi import FastAPI, Body
from groq import Groq
from dotenv import load_dotenv

load_dotenv()  

client = Groq()


app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/contact")
def read_contact():
    return {"email": "Contact us at 1iM0m@example.com"}

@app.post("/chat")
def chat(
    message: str = Body(...,description="The message to send to the chatbot")
):
    res = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages = [
            {
                "role": "user",
                "content": message
            }
        ]
    )
    return { "Response": res.choices[0].message.content }


    