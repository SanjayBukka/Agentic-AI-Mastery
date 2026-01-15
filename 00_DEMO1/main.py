import streamlit as st
from pathlib import Path
import google.generativeai as genai

# Configure API key
genai.configure(api_key="AIzaSyAbCkYsRpzd7C2x3YQWxF4c2BMY7SzKec8")

# Use the correct image-capable model
model = genai.GenerativeModel('models/gemini-3-pro-image-preview')

system_prompt = """
You are an advanced ai medical image analysis system 
Your responsibity includes 
detialed examination if image and give a detailed 200 words explantionthat should include the causes and precautions"""

generation_config = {
    "temperature": 1,
    "top_p": 0.95,
    "top_k": 40,
    "max_output_tokens": 8192,
    "response_mine_type": "text/plain",
}

# Layout of the page 
st.set_page_config(page_title="diagnostic analytics", page_icon=":robot")
upload_file = st.file_uploader(
    "please upload your medical image for the analysis",
    type=["png", "jpeg", "jpg"]
)

submit_button = st.button("generate image analysis")

if submit_button and upload_file is not None:
    image_data = upload_file.getvalue()

    image_parts = [
        {
            "mime_type": upload_file.type,
            "data": image_data
        },
    ]
    prompt_parts = [
        image_parts[0],
        system_prompt,
    ]

    response = model.generate_content(prompt_parts)
    st.write(response.text)