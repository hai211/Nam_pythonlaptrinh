import streamlit as  st
st.header("vi du ve hop kiem")
mua_cafe = st.checkbox("ban co muon mua ca phe khong")
if mua_cafe:
    st.write("cam on ban da mua ca phe")
else:
    st.write("co le lan sau vay")
    