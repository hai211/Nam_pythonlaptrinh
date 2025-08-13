import streamlit as st
import pandas as pd
st.header("vi du ve st.table")

data_static = {'ten':['A', 'B'], 'diem': [9, 8]}
df_static = pd.DataFrame(data_static)
st.table(df_static)