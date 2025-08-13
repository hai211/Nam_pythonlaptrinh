






import streamlit as st
import pandas as pd 
import numpy as np
st.header("vi du ve bieu do")

chart_data = pd.DataFrame(
    np.random.randn(20,3),
    columns = ['a','b','c']

)
st.subheader("bieu do cot (bar chart)")
st.bar_chart(chart_data)
st.subheader("bieu do vung (area chart)")
st.area_chart(chart_data)
st.subheader("bieu do duong (line chart)")
st.line_chart(chart_data)
