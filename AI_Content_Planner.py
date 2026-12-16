import streamlit as st
from gtts import gTTS
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# ---------- PROFESSIONAL DESIGN - CLEAN WHITE + PURPLE ----------
st.set_page_config(page_title="AI Content Planner PRO", page_icon="✨", layout="wide")

st.markdown("""
<style>
.stApp { background-color: #F8F9FF; }
h1 { color: #2D2D7A !important; text-align: center; }
h3 { color: #2D2D7A !important; }
.stButton > button { background: #6C5CE7; color: white; font-size: 18px; font-weight: bold; border-radius: 12px; padding: 10px 30px; border: none; width: 100%; }
.plan-box { background: white; color: #222; padding: 22px; border-radius: 14px; border: 1px solid #E5E5E5; margin-top: 15px; box-shadow: 0px 4px 15px rgba(0,0,0,0.05); }
</style>
""", unsafe_allow_html=True)

st.title("✨ AI Content Planner PRO")
st.markdown("<center><b>🤖 CrewAI Concept + Groq GPT-OSS + Voice | Made by Nisha</b></center>", unsafe_allow_html=True)
st.markdown("---")

col1, col2 = st.columns([2, 1])
with col1:
    topic = st.text_input("📌 Topic likho:", placeholder="e.g. skin care, Umrah Packages")
with col2:
    audience = st.selectbox("👥 Audience:", ["Business Owners", "Students", "Travelers", "General Public", "Women", "Youth"])

days = st.slider("📅 Kitne din ka plan chahiye?", 3, 30, 7)
plan_type = st.selectbox("🎯 Kis type ka plan chahiye?", ["Blog + Social Media", "Instagram Only", "YouTube Only", "Full Business Plan"])

# ---------- GROQ FUNCTION ----------
def ask_groq(prompt):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    res = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": "You are a professional Content Strategist. Always give clear, structured, correct plan in tables and bullet points. Use simple English."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.5
    )
    return res.choices[0].message.content

# ---------- VOICE FUNCTION - BROWSER VOICE, 100% CHALEGI ----------
# ---------- VOICE FUNCTION - gTTS, 100% CHALEGI ----------
def voice_button(text):
    try:
        import re
        clean = re.sub(r'<[^>]+>', ' ', text)
        clean = clean.replace("#", "").replace("*", "").replace("|", " ").replace("-", " ").replace("_", "").replace("<", " ").replace(">", " ")
        tts = gTTS(text=clean[:3000], lang='en')
        tts.save("plan.mp3")
        st.audio("plan.mp3", format="audio/mp3")
        st.success("🔊 Upar Play dabao, awaz aayegi!")
    except Exception as e:
        st.error(f"Voice me masla: {e}")
        
# ---------- MAIN BUTTON ----------
if st.button("🚀 PROFESSIONAL Plan Banao!"):
    if not topic:
        st.warning("Pehle Topic to likho!")
    else:
        with st.spinner("AI Professional Plan bana raha hai... 20 sec ruko..."):
            p1 = ask_groq(f"For topic '{topic}' and audience '{audience}', give Audience Insights: Age, Problems, Questions they ask on Google, Interests. In table.")
            st.markdown(f'<div class="plan-box"><h3>👥 1. Audience Insights</h3>{p1}</div>', unsafe_allow_html=True)

            p2 = ask_groq(f"Make a {days} days professional content plan for '{topic}' for {plan_type}. For each day give: Day, Title, Platform, Content Idea, Caption Hook, CTA. In a proper TABLE.")
            st.markdown(f'<div class="plan-box"><h3>📅 2. {days} Din ka Professional Plan - {plan_type}</h3>{p2}</div>', unsafe_allow_html=True)

            p3 = ask_groq(f"For '{topic}' give: 15 SEO Keywords, 15 Hashtags, 3 Blog Titles, Meta Description, Instagram Bio Idea. Structured.")
            st.markdown(f'<div class="plan-box"><h3>🔍 3. SEO + Hashtags + Titles</h3>{p3}</div>', unsafe_allow_html=True)

            p4 = ask_groq(f"Write 3 ready-to-post Instagram captions for '{topic}' with emojis and hashtags. And 1 YouTube video script outline.")
            st.markdown(f'<div class="plan-box"><h3>📱 4. Ready Captions + YouTube Script</h3>{p4}</div>', unsafe_allow_html=True)

            full = f"Audience Insights: {p1}\n\nPlan: {p2}\n\nSEO: {p3}\n\nCaptions: {p4}"
            st.success("HO GAYA! Professional Plan Tayyar Hai! 🎉")
            st.download_button("📥 Plan Download Karo", full, file_name="Professional_Plan.txt")

            st.subheader("🔊 Voice Suno:")
            voice_button(full)

st.markdown("---")
st.markdown("<center>Made with ❤️ by Nisha | AI Content Planner PRO</center>", unsafe_allow_html=True)