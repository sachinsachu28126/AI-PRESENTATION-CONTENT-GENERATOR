import streamlit as st
from generator import generate_presentation
import time

st.set_page_config(
    page_title="AI Presentation Generator",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 AI Presentation Content Generator")

st.markdown(
    "Generate professional presentation content in seconds."
)

st.divider()

col1, col2 = st.columns(2)

with col1:
    topic = st.text_input(
        "Presentation Topic",
        placeholder="Example: Artificial Intelligence"
    )

with col2:
    slides = st.slider(
        "Number of Slides",
        3,
        20,
        8
    )

if st.button("🚀 Generate Presentation"):

    if topic == "":
        st.warning("Please enter a topic.")

    else:
        with st.spinner(
            "Generating Presentation..."
        ):
            result = generate_presentation(
                topic,
                slides
            )

            time.sleep(2)

        st.success(
            "Presentation Generated Successfully!"
        )

        st.markdown(result)

        st.download_button(
            label="📥 Download Presentation Content",
            data=result,
            file_name="presentation.txt",
            mime="text/plain"
        )