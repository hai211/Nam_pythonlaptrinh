import streamlit as st
import pandas as pd
st.header("vi du ve st.dataframe")

data = {
    'san pham': ['laptop', "dien thoai", 'may tinh bang', 'dong ho'],
    'gia(VND)': [30000,8000,5000,2000],
    'so luong ton': [20, 123, 70, 213]

}
df_san_pham = pd.DataFrame(data)
st.dataframe(df_san_pham)