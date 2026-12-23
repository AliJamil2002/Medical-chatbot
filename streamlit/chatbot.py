import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Medical RAG Chatbot",
    page_icon="🩺",
    layout="centered"
)
API_URL = "http://localhost:8000/api/ask"

# Custom styling
st.markdown("""
<style>
    .main-title {
        text-align: center;
        font-size: 32px;
        font-weight: bold;
    }
    .subtitle {
        text-align: center;
        color: gray;
        margin-bottom: 30px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown(
    '<div class="main-title">🩺 Medical RAG Assistant</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Ask questions about your medical documents</div>',
    unsafe_allow_html=True
)

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat button
if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if question := st.chat_input("Ask a medical question..."):

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Get response from FastAPI
    with st.chat_message("assistant"):
        with st.spinner("Searching medical documents..."):

            try:
                response = requests.post(
                    API_URL,
                    json={"question": question},
                    timeout=120
                )

                response.raise_for_status()
                result = response.json()

                # Update these keys according to your API response
                answer = result.get("answer", "No answer returned.")

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

                # Display retrieved sources if available
                sources = result.get("sources", [])

                if sources:
                    with st.expander("📚 Retrieved Sources"):
                        for source in sources:
                            st.write(source)

            except requests.exceptions.ConnectionError:
                st.error(
                    "Cannot connect to FastAPI. "
                    "Make sure your backend is running."
                )

            except requests.exceptions.RequestException as error:
                st.error(f"API Error: {error}")

            except Exception as error:
                st.error(f"Something went wrong: {error}")