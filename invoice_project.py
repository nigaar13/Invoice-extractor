import streamlit as st
from PIL import Image
import google.generativeai as genai
import os
from dotenv import load_dotenv  

# --- Load API Key securely ---
load_dotenv()
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Configure Gemini
genai.configure(api_key=GOOGLE_API_KEY)

# Initialize the Gemini Model
model = genai.GenerativeModel('gemini-2.5-flash')

def get_gemini_response(input_text, image, prompt):
    response = model.generate_content([input_text, image[0], prompt])
    return response.text

def input_image_details(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()
        image_parts = [
            {
                "mime_type": uploaded_file.type,
                "data": bytes_data
            }
        ]
        return image_parts
    else:
        raise FileNotFoundError('No file uploaded')

# --- Streamlit App ---
st.set_page_config(page_title="Multi-Language Invoice Extractor")
st.header('🧾 Multi-Language Invoice Extractor')

uploaded_file = st.file_uploader("Choose an image of the invoice...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=False, width=300)
    st.write("✅ Image uploaded successfully!")
else:
    st.write("Please upload an image file.")

# Prompt input
user_input = st.text_input('Input Prompt:', key="input")

input_prompt = """
You are an expert in understanding invoices. We will upload an image as
an invoice, and you will have to answer any questions based on the uploaded
invoice image.
"""

# Button
submit = st.button('Tell me about the invoice')

if submit:
    if uploaded_file is not None:
        image_data = input_image_details(uploaded_file)
        response = get_gemini_response(input_prompt, image_data, user_input)
        st.subheader("🧠 The Response:")
        st.write(response)
    else:
        st.warning("⚠️ Please upload an invoice image first.")