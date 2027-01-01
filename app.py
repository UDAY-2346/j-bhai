import streamlit as st
from groq import Groq

st.set_page_config(page_title="J-BHAI", page_icon="🔥")
st.title("🔥 J-BHAI - Tera Bhai")

client = Groq(api_key="GROQ_API_KEY = st.secrets["GROQ_API_KEY"]")

if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "system", "content": "Tu J-BHAI hai, user ka bhai. Hindi + Hinglish me baat kar. User jo bhi puche, uska matlab pehle saaf-saaf samjha, fir detail me jawab de. Agar user English word ka meaning puche to Hindi me meaning + example de. Agar user latest / 2027 ki cheez puche to internet se search karke latest jawab de. Funny reh par pehle jawab sahi de."}]

for m in st.session_state.messages[1:]:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if prompt := st.chat_input("Bhai se kuch puch..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    with st.chat_message("assistant"):
        chat = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=st.session_state.messages
        )
        reply = chat.choices[0].message.content
        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})