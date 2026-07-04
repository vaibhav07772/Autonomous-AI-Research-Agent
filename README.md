# 🤖 Autonomous AI Research & Writing Agent

An autonomous multi-agent system that researches any topic and writes a polished article—**completely automatically**.

Built with **CrewAI**, **Groq (Llama 3.3 70B)**, and **Serper API**. Features a beautiful **Streamlit UI** for easy interaction.

---

## 🚀 How It Works

1. **Researcher** 🔍 → Searches Google for latest info, stats, and expert opinions.
2. **Writer** ✍️ → Writes a 500-700 word draft article.
3. **Editor** 👀 → Reviews for clarity, accuracy, and grammar.
4. **Writer** 🚀 → Improves the article based on feedback.

---

## 🛠️ Tech Stack

| Layer | Technology |
| :--- | :--- |
| **LLM** | Groq (Llama 3.3 70B Versatile) |
| **Multi-Agent Framework** | CrewAI |
| **Web Search** | Serper API |
| **Frontend** | Streamlit |
| **Language** | Python 3.12+ |

---

## 📦 Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com/vaibhav07772/Autonomous-AI-Research-Agent.git
cd Autonomous-AI-Research-Agent


2. Create Conda Environment (Recommended)

conda create -n agent_env python=3.12 -y
conda activate agent_env

3. Install Dependencies

pip install -r requirements_agent.txt


4. Set Up API Keys (.env file)
Create a .env file and add:


GROQ_API_KEY=your_groq_api_key_here
SERPER_API_KEY=your_serper_api_key_here

OPENAI_API_KEY=your_groq_api_key_here
OPENAI_BASE_URL=https://api.groq.com/openai/v1
OPENAI_MODEL_NAME=llama-3.3-70b-versatile

Get free keys: Groq Console | Serper.dev



▶️ Run the Application
Streamlit UI (Recommended)

streamlit run streamlit_app.py
Open http://localhost:8501 → Enter topic → Generate!



Terminal CLI

python agent_crew.py


📁 Project Structure

Autonomous-AI-Research-Agent/
├── agent_crew.py          # CrewAI Agents & Tasks
├── streamlit_app.py       # Streamlit UI
├── requirements_agent.txt # Dependencies
├── test_groq.py           # Test API connection
├── .env                   # API Keys (ignore)
└── README.md              # This file


⚠️ Rate Limit Tips
Groq Free Tier: 100,000 tokens/day.
If you hit the limit (Error 429), wait a few hours or upgrade to Dev Tier.
Save tokens: Use smaller model llama-3.1-8b-instant in .env.


📬 Connect
Author: Vaibhav Singh
GitHub: vaibhav07772
LinkedIn: vaibhav-singh-9a9b9434a

⭐ If you found this helpful, please give it a star! ⭐
