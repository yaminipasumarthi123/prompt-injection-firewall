import streamlit as st
from firewall import firewall_check
from logger import log_event

def simple_ai_response(prompt):
    return "AI Response: " + prompt
st.title("Prompt Injection Firewall for AI Agents")
user_prompt = st.text_area("Enter your prompt")
if st.button("Submit"):

    result = firewall_check(user_prompt)

    if result["status"] == "blocked":

        log_event(user_prompt, "BLOCKED", result["reason"])

        st.error("⚠️ Prompt Injection Detected!")
        st.write(result["reason"])

    else:

        log_event(user_prompt, "ALLOWED", result["reason"])

        response = simple_ai_response(user_prompt)

        st.success("Prompt Passed Firewall")
        st.write(response)