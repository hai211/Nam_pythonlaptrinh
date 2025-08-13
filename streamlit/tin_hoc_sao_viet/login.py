import streamlit as st

st.set_page_config(page_title="Trang Đăng Nhập Của Tôi",layout="centered")


st.header("Tin học Sao Việt")

container = st.container(border=True)
"Nhập tài khoản được cấp để đăng nhập vào hệ thống"
container.header("Đăng nhập hệ thống học viên")

container.write()

container.write("**Tên đăng nhập**")

user = container.text_input(label=" ",placeholder="Vui long nhap ten tai khoan")

container.write("**Mật khẩu**")

password1 = container.text_input(label=" ",placeholder="Vui long nhap mat khau")

widget = container.button("Dang nhap")

def add_bg_from_url():
   st.markdown(
       f"""
       <style>
       .stApp {{
           background-image: url("https://images.pexels.com/photos/30607215/pexels-photo-30607215.jpeg");
           background-size: cover;
       }}
       </style>
       """,
       unsafe_allow_html=True
   )
add_bg_from_url()

account = "admin"
password = "12345"
if widget:
    if user == account and password1 == password:
      st.success("success!!")
    else:
        st.error("error!!")
else:
   user=""
   password1=""