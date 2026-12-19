import streamlit as st
import requests
from PIL import Image
import io

st.set_page_config(page_title="Text to Image Generator", page_icon="🎨")
st.title("🎨 Text to Image Generator")
st.write("Convert your text into beautiful AI images!")

prompt = st.text_area("Enter your image description:", placeholder="A beautiful sunset over the mountains...")

style = st.selectbox("Style:", ["Realistic", "Cartoon", "Anime", "3D", "Painting"])

if st.button("Generate Image"):
    if prompt:
        full_prompt = f"{prompt}, {style} style, high quality"
        with st.spinner("Image chesthunnanu..."):
            url = f"https://image.pollinations.ai/prompt/{full_prompt}"
            response = requests.get(url)
            if response.status_code == 200:
                img = Image.open(io.BytesIO(response.content))
                st.image(img, caption=prompt)
                st.download_button("Download Image 📥", response.content, file_name="my_image.png")
            else:
                st.error("Try again frnd!")
    else:
        st.warning("Please enter a prompt.")