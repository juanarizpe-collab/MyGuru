from fastapi import FastAPI
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

app = FastAPI()

@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a la API de My Guru"}

@app.get("/meditar")
def generar_meditacion(maestro: str = "Eckhart Tolle", tema: str = "paz interior"):
    prompt = f"Actúa como un guía espiritual basado en {maestro}. Crea una meditación de 3 frases sobre {tema}."
    response = model.generate_content(prompt)
    return {
        "maestro": maestro,
        "tema": tema,
        "meditacion": response.text
    }
