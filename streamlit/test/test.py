import streamlit as st

st.header("Ví dụ về Nút bấm")
if st.button("Nhấn vào đây!"):
    st.write("Bạn vừa nhấn nút!")
else:
    st.write("Chưa có gì được nhấn.")


st.header("Ví dụ về Selectbox")
mon_an = st.selectbox(
    "Món ăn yêu thích của bạn là gì?",
    ("Phở", "Bún chả", "Bánh mì", "Cơm tấm")
)
st.write(f"Món ăn bạn chọn là: {mon_an}")



st.header("Ví dụ về Hộp kiểm")
mua_cafe = st.checkbox("Bạn có muốn mua cà phê không?")
if mua_cafe:
    st.write("Tuyệt vời! Cà phê đang trên đường đến.")
else:
    st.write("Có lẽ lần sau vậy.")


st.header("Ví dụ về Radio Button")
muc_do = st.radio(
    "Bạn thích Streamlit ở mức độ nào?",
    ("Rất thích", "Bình thường", "Chưa rõ")
)
st.write(f"Bạn đã chọn: {muc_do}")


st.header("Ví dụ về Multiselect")
ngon_ngu_hoc = st.multiselect(
    "Bạn muốn học những ngôn ngữ lập trình nào?",
    ["Python", "JavaScript", "Java", "C++", "Go"]
)
st.write("Bạn đã chọn:", ngon_ngu_hoc)



container = st.container(border=True)
container.write("This is inside the container")
st.write("This is outside the container")

# Now insert some more in the container
container.write("This is inside too")

long_text = "This is inside too. " * 1000

with st.container(height=300):
    st.markdown(long_text)




row1 = st.columns(3)
row2 = st.columns(3)

for col in row1 + row2:
    tile = col.container(height=120)
    tile.title(":one:")