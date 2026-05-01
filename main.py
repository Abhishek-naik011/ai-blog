import streamlit as st
from groq import Groq
import os

# 🔐 Better: use environment variable (optional but recommended)


# Title
st.title("📝 AI Blog Generator")

# User Inputs
topic = st.text_input("Enter Blog Topic")
tone = st.selectbox("Select Tone", ["Formal", "Casual", "Professional", "Friendly"])
length = st.selectbox("Select Length", ["Short", "Medium", "Long"])

# Generate Button
if st.button("Generate Blog"):
    
    if topic == "":
        st.warning("Please enter a topic")
    else:
        # Prompt
        prompt = f"""
        Write a {length} blog on the topic "{topic}" in a {tone} tone.

        Structure:
        1. Catchy Title
        2. Introduction
        3. 3-4 Detailed Paragraphs
        4. Conclusion

        Make it engaging, informative, and human-like.
        """

        # API Call (✅ FIXED MODEL)
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",   # ✅ updated model
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        # Output
        blog = response.choices[0].message.content
        st.write(blog)