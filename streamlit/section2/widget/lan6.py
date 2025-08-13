import streamlit as st
st.header("vi du ve thanh truot")
gia_tri = st.slider("chon mot so nguyen", 0, 100),
st.write(f"gia tri ban chon la: {gia_tri}")

gia_tri_range = st.slider(
    "chon khoang tuoi ",
    0, 100, (25,75)

)
st.write(f"khoang tuoi cua ban la:{gia_tri_range[0]} den {gia_tri_range[1]}")