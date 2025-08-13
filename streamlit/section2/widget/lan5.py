import streamlit as st
st.header("vi du ve multiselect")
ngon_ngu_hoc = st.multiselect(
    "ban muon hoc nhung ngon ngu lap trinh nao?",
    ["Python", "JavaScript", "HTML", "Java", "C++", "Go"]

)
st.write("ban da chon:",ngon_ngu_hoc)
