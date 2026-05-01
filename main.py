import streamlit as st

st.title("📝 AI Blog Generator")

topic = st.text_input("Enter Blog Topic")
tone = st.selectbox("Select Tone", ["Formal", "Casual", "Professional", "Friendly"])
length = st.selectbox("Select Length", ["Short", "Medium", "Long"])

if st.button("Generate Blog"):
    if topic == "":
        st.warning("Please enter a topic")
    else:
        blog = f"""
### {topic}

This is a {length.lower()} blog written in a {tone.lower()} tone.

{topic} is an important subject that is widely discussed today. It has many benefits and real-world applications.

People are learning about {topic} to improve their skills and knowledge. It plays a key role in modern development.

In conclusion, {topic} is very useful and has a bright future.
"""
        st.write(blog)
