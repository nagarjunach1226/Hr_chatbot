import streamlit as st
import requests

st.title("HR Resource Query Chatbot")

# Initialize chat history in session state
if "history" not in st.session_state:
    st.session_state.history = []

def display_chat():
    for entry in st.session_state.history:
        if entry["role"] == "user":
            col1, col2 = st.columns([1, 8])
            with col1:
                st.markdown("🙋‍♂️")
            with col2:
                st.markdown(
                    f"""
                    <div style='
                        background-color:#e3e3e3;
                        color:#222;
                        padding:14px 18px;
                        border-radius:16px;
                        margin-bottom:8px;
                        font-size:1.1em;
                        box-shadow:0 2px 8px rgba(0,0,0,0.04);
                        border:1px solid #ccc;
                        max-width:90%;
                        word-break:break-word;
                    '>{entry['content']}</div>
                    """, unsafe_allow_html=True)
        else:
            col1, col2 = st.columns([8, 1])
            with col2:
                st.markdown("🤖")
            with col1:
                st.markdown(
                    f"""
                    <div style='
                        background-color:#f7ffe0;
                        color:#222;
                        padding:14px 18px;
                        border-radius:16px;
                        margin-bottom:8px;
                        font-size:1.1em;
                        box-shadow:0 2px 8px rgba(0,0,0,0.04);
                        border:1px solid #d4e157;
                        max-width:90%;
                        word-break:break-word;
                    '>{entry['content']}</div>
                    """, unsafe_allow_html=True)

# Show chat history
display_chat()

# Input at bottom
query = st.text_input("Enter your query (e.g., 'Find Python developers with 3+ years experience')", key="input")

if st.button("Submit"):
    if not query:
        st.warning("Please enter a query.")
    else:
        # Add user query to history
        st.session_state.history.append({"role": "user", "content": query})
        try:
            response = requests.post(
                "http://localhost:8000/chat",
                json={"query": query}
            )
            response.raise_for_status()
            try:
                result_json = response.json()
                content = result_json.get("content", response.text)
            except Exception:
                content = response.text
            # Add bot response to history
            st.session_state.history.append({"role": "bot", "content": content})
            st.rerun()  # Refresh to show new messages
        except requests.exceptions.RequestException as e:
            st.session_state.history.append({"role": "bot", "content": f"Error: Could not get response from the server - {str(e)}"})
            st.rerun()