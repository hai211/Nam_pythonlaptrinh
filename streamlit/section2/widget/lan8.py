import streamlit as st
st.header("vi du ve o nhap so")
so_luong = st.number_input("nhap so luong:",min_value=1, max_value=100, value=10)
st.write(f"ban da nhap so luong:{so_luong}")