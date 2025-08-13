import streamlit as st
from streamlit_quill import st_quill
import pandas as pd

st.header("Quản lý bài học")

st.markdown("### Tiến độ khóa học")

thanh_truot = st.slider( " ",0, 100, 70)

content = st_quill()

content

st.markdown("#### Giáo viên (*)")

st.text_input(label=" ", placeholder= "Mời nhập giáo viên")

st.markdown("#### Đánh giá (*)")

danh_gia = st.selectbox(
    " ",
    ('*',"**",'***','****','*****')
)
st.markdown("### Trạng thái hiểu bài (*)")

tinh_trang = st.checkbox("Đã hiểu bài")

tinh_trang_2 = st.checkbox(" Chưa hiểu bài")

st.markdown("### Ca học (*)")

ca_hoc = st.selectbox(
    " ",
    ("Ca 1: 08h30 - 10h30","Ca 2: 14h00 - 16h00","Ca 3: 17h-00 - 19h00","Ca 4: 19h00 - 21h00")
)

st.markdown("### Mã xác nhận từ giáo viên (*)")

st.text_input(label=" ", placeholder="Nhập mã 6 chữ số từ giáo viên") 

st.button("Thêm bài học")
