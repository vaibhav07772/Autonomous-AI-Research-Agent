import streamlit as st
import os
from dotenv import load_dotenv

# Import your CrewAI setup (assuming your file is named agent_crew.py)
# Agar file ka naam agent_crew.py nahi hai toh yahan change karna.
from agent_crew import crew, llm  # crew aur llm ko import karo

# ---------- Page Config ----------
st.set_page_config(page_title="AI Research Agent", page_icon="🤖", layout="wide")

st.title("🤖 Autonomous AI Research & Writing Agent")
st.markdown("Enter a topic, and my AI team (Researcher + Writer + Editor) will write a polished article for you!")

# ---------- Sidebar (Optional) ----------
with st.sidebar:
    st.header("⚙️ How it works")
    st.markdown("""
    1. **Researcher** 🔍: Searches Google for latest info.
    2. **Writer** ✍️: Writes a draft article.
    3. **Editor** 👀: Reviews and gives feedback.
    4. **Writer** 🚀: Improves the article based on feedback.
    """)
    st.divider()
    st.caption("Powered by CrewAI, Groq (Llama 3.3), and Serper API.")

# ---------- Main Input ----------
topic = st.text_input("Enter your research topic:", placeholder="e.g., Future of Quantum Computing")

if st.button("🚀 Generate Article", type="primary"):
    if not topic:
        st.error("Please enter a topic!")
    else:
        # Status container to show live updates
        status_placeholder = st.status("⏳ Initializing AI Agents...", expanded=True)
        
        try:
            # Step 1: Show that agents are starting
            status_placeholder.update(label="🔍 Researcher is searching the web...", state="running")
            
            # Actually run the crew
            # Note: crew.kickoff is synchronous and may take time.
            # Streamlit default timeout is 60s. Groq is fast, so it should run under 60s.
            # If it takes longer, we handle it gracefully.
            result = crew.kickoff(inputs={"topic": topic})
            
            # Step 2: Success
            status_placeholder.update(label="✅ Article Generated Successfully!", state="complete")
            
            # Display the result in a nice container
            with st.container(border=True):
                st.subheader("📄 Final Polished Article")
                st.markdown(result)
                
        except Exception as e:
            status_placeholder.update(label="❌ Generation Failed", state="error")
            st.error(f"An error occurred: {str(e)}")
            st.info("💡 Tip: Ensure your `.env` file has valid Groq and Serper API keys.")

# ---------- Footer ----------
st.divider()
st.caption("🔒 Your API keys are safe. No data is stored.")