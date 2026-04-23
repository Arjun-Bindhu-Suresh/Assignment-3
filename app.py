import streamlit as st
from openai import OpenAI
from dotenv import dotenv_values
from knowledge_base import search_knowledge_base

config = dotenv_values(".env")
client = OpenAI(api_key=config["OPENAI_API_KEY"])

st.set_page_config(page_title="AI Health Advisor", page_icon="🏥", layout="wide")

# Sidebar
with st.sidebar:
    st.title("ℹ️ About This App")
    st.markdown("""
    **AI Health Advisor** uses GPT + a medical knowledge base to analyze your symptoms.
    
    **How to use:**
    1. Enter your symptoms
    2. Enter your age
    3. Select symptom duration
    4. Click Analyze!
    
    **Disclaimer:** Always consult a real doctor for proper medical diagnosis.
    """)
    st.divider()
    st.markdown("Built with OpenAI + Streamlit + RAG")

# Main area
st.title("🏥 AI Health Advisor")
st.subheader("Describe your symptoms and get instant guidance")
st.warning("⚠️ This is not a substitute for professional medical advice.")

symptoms = st.text_area("What symptoms are you experiencing?", height=150,
                         placeholder="e.g. I have a headache, sore throat, and mild fever since yesterday...")

col1, col2 = st.columns(2)
with col1:
    age = st.number_input("Your age", min_value=1, max_value=120, value=25)
with col2:
    duration = st.selectbox("How long have you had these symptoms?",
                            ["Less than 24 hours", "1-3 days", "4-7 days", "More than a week"])

if st.button("🔍 Analyze Symptoms", use_container_width=True):
    if symptoms.strip() == "":
        st.error("Please enter your symptoms first.")
    else:
        with st.spinner("Searching knowledge base and analyzing..."):

            # RAG - Search knowledge base first
            matches = search_knowledge_base(symptoms)
            rag_context = ""
            if matches:
                rag_context = "Based on our medical knowledge base, here are relevant conditions:\n"
                for condition, score, data in matches:
                    rag_context += f"\n- **{condition.title()}**: severity={data['severity']}, action={data['action']}"

            # Send to GPT with RAG context
            prompt = f"""You are a medical expert system. A patient has the following information:
- Age: {age}
- Symptoms: {symptoms}
- Duration: {duration}

{rag_context}

Using the above context, please provide:
1. **Possible Conditions** (list 2-3 likely conditions)
2. **Severity Level** (Mild / Moderate / Severe)
3. **Recommended Action** (Home care / See a doctor / Emergency)
4. **Home Remedies** (if applicable)
5. **Warning Signs** to watch for

Always remind the user to consult a real doctor for proper diagnosis."""

            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}]
            )

            result = response.choices[0].message.content

            # Show RAG matches
            if matches:
                st.info(f"📚 Knowledge base matched: {', '.join([m[0].title() for m in matches])}")

            st.markdown("## 📋 Health Analysis")
            st.markdown(result)

            # Save to session history
            if "history" not in st.session_state:
                st.session_state.history = []
            st.session_state.history.append({"symptoms": symptoms, "result": result})

# Show history
if "history" in st.session_state and len(st.session_state.history) > 1:
    st.divider()
    st.markdown("### 🕘 Previous Analyses This Session")
    for i, item in enumerate(st.session_state.history[:-1]):
        with st.expander(f"Analysis {i+1}: {item['symptoms'][:50]}..."):
            st.markdown(item["result"])