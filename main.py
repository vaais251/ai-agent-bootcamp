"""
Day 1: Hello Gemini — exploring temperature.
Goal: feel how temperature changes output character.
"""
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

PROMPT = "Write a one-sentence description of an AI agent."

def generate(temperature: float) -> str:
    model = genai.GenerativeModel(
        model_name="gemini-2.0-flash",
        generation_config={
            "temperature": temperature,
            "max_output_tokens": 100,
        },
    )
    response = model.generate_content(PROMPT)
    return response.text.strip()

if __name__ == "__main__":
    for temp in [0.0, 0.7, 1.5]:
        print(f"\n--- Temperature: {temp} ---")
        # Generate 3 times at each temperature to see variance
        for i in range(3):
            print(f"  [{i+1}] {generate(temp)}")