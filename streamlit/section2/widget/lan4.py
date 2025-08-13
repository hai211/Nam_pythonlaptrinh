import streamlit as st
st.header("vi du ve selectbox")
mon_an = st.selectbox(
    "mon an yeu thich cua ban",
    ("pho", "bun cha", "banh mi", "com tam")

)
st.write(f"mon an ban chon la: {mon_an}")
