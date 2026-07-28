import streamlit as st
import datetime

st.set_page_config(page_title="Zill AI Assistant", page_icon="🤖", layout="centered")

st.title("🤖 Zill AI Assistant (JARVIS-Style)")
st.write("Welcome to your personal Generative AI Voice & Text Assistant.")

# System Greeting
hour = datetime.datetime.now().hour
if 0 <= hour < 12:
    greeting = "Good Morning, Sir!"
elif 12 <= hour < 18:
    greeting = "Good Afternoon, Sir!"
else:
    greeting = "Good Evening, Sir!"

st.info(f"**JARVIS:** {greeting} How may I assist you today?")

# User Input Box
user_query = st.text_input("Ask Zill AI Assistant something:", placeholder="e.g., What time is it? / Who created you?")

if st.button("Send Query"):
    if user_query:
        query_lower = user_query.lower()
        st.write(f"**You:** {user_query}")
        
        # Simple AI Responses
        if "time" in query_lower:
            response = f"The current time is {datetime.datetime.now().strftime('%I:%M %p')}."
        elif "your name" in query_lower or "who are you" in query_lower:
            response = "I am Zill AI Assistant, created for Generative AI PBL Assignment."
        elif "created" in query_lower or "made" in query_lower:
            response = "I was created as part of the Generative AI course at Superior University."
        else:
            response = f"I received your request: '{user_query}'. Core AI systems are operational!"
            
        st.success(f"**JARVIS:** {response}")
        
        # Browser Text-to-Speech (Voice Output)
        js_speech = f"""
            <script>
                var msg = new SpeechSynthesisUtterance('{response}');
                window.speechSynthesis.speak(msg);
            </script>
        """
        st.components.v1.html(js_speech, height=0)
    else:
        st.warning("Please type a question or command first.")