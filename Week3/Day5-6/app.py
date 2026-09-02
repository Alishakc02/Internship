import streamlit as st
import os
import requests
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_community.tools import DuckDuckGoSearchRun
from langchain_classic.agents import create_react_agent, AgentExecutor
from langsmith import Client

# ---------- Page Config ----------
st.set_page_config(
    page_title="City Info Agent",
    page_icon="🌍",
    layout="centered"
)

st.title("🌍 City Information Agent")
st.write("Same agent as your Kaggle notebook")

# ---------- PUT YOUR GEMINI API KEY HERE ----------
os.environ["GEMINI_API_KEY"] = "AQ.Ab8RN6LQ30SaZJblvjgnGjrUGLf0TxYPrcBOi-qD7y-W_StbYw"   # ← Paste your real Gemini API key here
# -------------------------------------------------

# ---------- Tools ----------
@tool
def get_weather_data(city: str) -> str:
    """This function fetches the current weather data for a given city"""
    url = f'https://api.weatherstack.com/current?access_key=4d1d8ae207a8c845a52df8a67bf3623e&query={city}'
    response = requests.get(url)
    return response.json()

search_tool = DuckDuckGoSearchRun()

# ---------- LLM ----------
llm = ChatGoogleGenerativeAI(
    model="gemini-3.6-flash",
    google_api_key=os.environ["GEMINI_API_KEY"]
)

# ---------- Prompt from LangSmith Hub ----------
client = Client()
prompt = client.pull_prompt("hwchase17/react", dangerously_pull_public_prompt=True)

# ---------- Create Agent ----------
agent = create_react_agent(
    llm=llm,
    tools=[search_tool, get_weather_data],
    prompt=prompt
)

agent_executor = AgentExecutor(
    agent=agent,
    tools=[search_tool, get_weather_data],
    verbose=True,
    handle_parsing_errors=True
)

# ---------- UI ----------
city = st.text_input("Which city's information do you want to know?", placeholder="e.g. Kathmandu")

if st.button("Get Information", type="primary"):
    if not city:
        st.warning("Please enter a city name.")
    else:
        with st.spinner(f"Searching information about {city}..."):
            try:
                response = agent_executor.invoke({
                    "input": f"Find the current weather and basic information about {city}"
                })
                st.markdown("### Result")
                st.markdown(response["output"])
            except Exception as e:
                st.error(f"Error: {str(e)}")