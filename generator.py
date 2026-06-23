import google.generativeai as genai
import os
from dotenv import load_dotenv
from prompts import SYSTEM_PROMPT

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-2.5-flash"
)


def generate_presentation(topic, slides):

    prompt = f"""
    {SYSTEM_PROMPT}

    Topic:
    {topic}

    Number of Slides:
    {slides}

    Generate:

    For each slide provide:

    Slide Number
    Slide Title
    5 Bullet Points
    Speaker Notes

    Then provide:

    Conclusion
    Q&A Suggestions
    """

    response = model.generate_content(
        prompt
    )

    return response.text