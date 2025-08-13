import streamlit as st
st.header("vi du ve o nhap van ban")
ten = st.text_input("nhap ten cua ban ")
if ten:
    st.write(f"chao ban {ten}")