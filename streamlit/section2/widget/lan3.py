import streamlit as st 
st.header("vi du ve radio button")
muc_do = st.radio(
    "ban thich streamlit o muc do nao",
    ("rat thich", "binh thuong", "chua ro")

)
st.write(f"ban da chon: {muc_do}")
