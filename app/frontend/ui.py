import streamlit as st
import requests
from app.config.settings import settings
from app.common.custom_exception import CustomException
from app.common.logger import get_logger

logger = get_logger(__name__)

st.set_page_config(page_title="Multi-use AI Agent", page_icon="🤖")
st.title("Multi-use AI Agent")

system_prompt = st.text_area("Define your system prompt for the AI agent:", height=70)
selected_model = st.selectbox("Select the AI model:", settings.ALLOWED_MODEL_NAMES)
allow_web_search = st.checkbox("Allow web search")
user_query = st.text_area("Enter your query for the AI agent:", height=150)

api_url = "http://127.0.0.1:5000/agent_chat/"

if st.button("Ask Agent") and user_query.strip():

    payload = {
        "model_name": selected_model,
        "system_prompt": system_prompt,
        "messages": [user_query],
        "allow_search": allow_web_search
    }

    try:
        logger.info("Sending request to backend API")

        response = requests.post(api_url, json=payload)

        if response.status_code == 200:
            agent_response = response.json().get("response", "")
            logger.info("Successfully received response from backend API")

            st.subheader("Agent Response:")
            st.markdown(agent_response.replace("\n", "<br>"),unsafe_allow_html=True)
        else:
            logger.error(f"Error from backend API: {response.text}")
            st.error(f"Error: {response.status_code} - {response.text}")
    
    except Exception as e:
        logger.error(f"Error while sending request to backend API")
        st.error(str(CustomException('failed to communicate with backend API')))