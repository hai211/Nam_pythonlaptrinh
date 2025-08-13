import streamlit as st

st.set_page_config(page_title="Trang Đăng Ký Của Tôi",layout="centered")

st.title("Tạo Tài Khoản Mới Của Bạn")

with st.form("reregister_form"):
    
    st.subheader("Vui lòng điền thông tin vào đây:")
    
    username = st.text_input("Tên người dùng", placeholder="Nhập tên của bạn")
    
    password = st.text_input("Mật khẩu", type="password", placeholder="Nhập mật khẩu")
    
    confirm_password = st.text_input("Xác nhận mật khẩu", type="password", placeholder="Nhập lại mật khẩu")
    
    submitted = st.form_submit_button("Đăng ký")


if not username or not password or not confirm_password:
    st.warning("Vui lòng điền đầy đủ tất cả các trường.")
 
elif password != confirm_password:
    st.error("Mật khẩu và xác nhận mật khẩu không khớp.")

else:
    st.success("Đăng ký thành công! Chào mừng bạn.")
    st.info("Lưu ý: Thông tin này chỉ để hiển thị, không được lưu trữ.")

st.markdown("---")
st.write("Cảm ơn bạn đã ghé thăm ứng dụng đơn giản này!")

def add_bg_from_url():
   st.markdown(
       f"""
       <style>
       .stApp {{
           background-image: url("https://images.pexels.com/photos/632280/pexels-photo-632280.jpeg");
           background-size: cover;
       }}
       </style>
       """,
       unsafe_allow_html=True
   )
add_bg_from_url()