import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Automated Copywriting & Tone Transformer",
    page_icon="✍️",
    layout="centered"
)

# -------------------------------
# Load Environment Variables
# -------------------------------
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("❌ Groq API Key not found!")
    st.stop()

client = Groq(api_key=api_key)

# -------------------------------
# Session State for History
# -------------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# -------------------------------
# Title
# -------------------------------
st.title("✍️ Automated Copywriting & Tone Transformer")
st.write("Generate AI-powered marketing copy for different platforms.")

# -------------------------------
# Sidebar
# -------------------------------
st.sidebar.header("⚙️ Settings")

temperature = st.sidebar.slider(
    "Temperature",
    min_value=0.0,
    max_value=1.0,
    value=0.7,
    step=0.1
)

top_p = st.sidebar.slider(
    "Top P",
    min_value=0.0,
    max_value=1.0,
    value=0.9,
    step=0.1
)

# -------------------------------
# Inputs
# -------------------------------
product_name = st.text_input("Product Name")

product_description = st.text_area("Product Description")

# Character Counter
st.caption(f"Characters: {len(product_description)}")

platform = st.selectbox(
    "Select Platform",
    ["LinkedIn", "Instagram", "Email"]
)

tone = st.selectbox(
    "Select Tone",
    [
        "Professional",
        "Friendly",
        "Casual",
        "Formal",
        "Persuasive",
        "Excited"
    ]
)

# -------------------------------
# Generate Button
# -------------------------------
generate = st.button("🚀 Generate Copy")

if generate:

    if not product_name or not product_description:
        st.warning("Please enter Product Name and Product Description.")
        st.stop()

    prompt = f"""
You are an expert marketing copywriter.

Create high-quality marketing content.

Product Name:
{product_name}

Product Description:
{product_description}

Platform:
{platform}

Tone:
{tone}

Instructions:
- Match the writing style to the selected platform.
- Use the selected tone consistently.
- Keep the content engaging.
- Add hashtags only for Instagram and LinkedIn.
- For Email, include Subject and Body.
"""

    try:

        with st.spinner("🤖 Generating Marketing Copy..."):

            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=temperature,
                top_p=top_p
            )

        output = response.choices[0].message.content

        # Save History
        st.session_state.history.append(output)

        # Success Message
        st.success("✅ Marketing Copy Generated Successfully!")

        # Display Output
        st.subheader(f"{platform} Marketing Copy")

        st.text_area(
            "Generated Copy",
            value=output,
            height=300
        )

        # Download Button
        st.download_button(
            label="📥 Download Copy",
            data=output,
            file_name="marketing_copy.txt",
            mime="text/plain"
        )

    except Exception as e:
        st.error(f"❌ Error: {e}")

# -------------------------------
# Sidebar History
# -------------------------------
st.sidebar.markdown("---")
st.sidebar.subheader("📝 History")

# Clear History Button
if st.sidebar.button("🗑️ Clear History"):
    st.session_state.history = []
    st.rerun()

if st.session_state.history:
    for i, item in enumerate(reversed(st.session_state.history), 1):
        with st.sidebar.expander(f"Copy {i}"):
            st.write(item)
else:
    st.sidebar.write("No history yet.")

# -------------------------------
# Footer
# -------------------------------
st.markdown("---")
st.markdown(
    "<center>Made with ❤️ by Aleeza Umer</center>",
    unsafe_allow_html=True
)