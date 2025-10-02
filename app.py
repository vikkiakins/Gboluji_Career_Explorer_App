import streamlit as st
import google.generativeai as genai
from google.api_core.exceptions import ResourceExhausted

# ==============================
# 1. Configure Gemini API key
# ==============================
genai.configure(api_key=st.secrets["GEMINI_API_KEY"])

# ==============================
# 2. Auto-detect available model
# ==============================
available_models = [
    m for m in genai.list_models()
    if "generateContent" in m.supported_generation_methods
]

if not available_models:
    st.error("No available Gemini models found for your API key.")
    st.stop()

model_name = available_models[0].name
model = genai.GenerativeModel(model_name)

st.sidebar.success(f"✅ Using model: {model_name}")

# ==============================
# 3. Streamlit UI
# ==============================
st.title("🎓 Career Explorer for Students")
st.write("Hi! 👋 I’m your friendly AI career guide. Tell me about your interests, and I’ll suggest careers and next steps.")

# Student inputs
name = st.text_input("Your Name")
age = st.number_input("Your Age", min_value=10, max_value=25, step=1)
grade = st.selectbox("Your Class/Grade", ["JSS1", "JSS2", "JSS3", "SS1", "SS2", "SS3"])
subjects = st.text_area("Subjects you enjoy (comma separated)")
hobbies = st.text_area("Your hobbies")
strengths = st.text_area("Your strengths (e.g., writing, teamwork, problem-solving)")
curiosity = st.slider("How curious are you to explore careers?", 1, 10, 5)

if st.button("🔍 Explore Careers"):
    if not name or not subjects:
        st.warning("Please enter at least your name and subjects.")
    else:
        prompt = f"""
You are a friendly career advisor for secondary school students.

Student details:
- Name: {name}
- Age: {age}
- Grade: {grade}
- Subjects: {subjects}
- Hobbies: {hobbies}
- Strengths: {strengths}
- Interest level: {curiosity}/10

Suggest 2–3 possible careers.

For each career:
1) Write one short encouraging sentence why it’s a good match.
2) Give two practical next steps the student can do in school or at home.

Format each career as:

**Career Name**
- Why: ...
- Next Steps: 1) ...  2) ...

Use simple, friendly language suitable for ages 12–18.
"""
        try:
            response = model.generate_content(prompt)
            st.markdown(response.text)

        except ResourceExhausted:
            st.error("⚠️ Sorry, the free AI quota has been used up for today. Here's some advice instead:")

            # Mock fallback response
            mock_response = f"""
**Lawyer**  
- Why: Because you enjoy {subjects} and like speaking up in debates, you could be great at law.  
- Next Steps: 1) Join your school debate or press club.  2) Practice writing short essays on current events.  

**Journalist**  
- Why: Since you enjoy writing and have curiosity ({curiosity}/10), journalism could fit you well.  
- Next Steps: 1) Start a simple school blog or journal.  2) Interview teachers or classmates and write short reports.  
"""
            st.markdown(mock_response)

        except Exception as e:
            st.error("⚠️ Something went wrong. Please try again later.")
            st.write(e)
