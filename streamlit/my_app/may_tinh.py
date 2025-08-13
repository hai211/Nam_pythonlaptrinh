import streamlit as st
st.set_page_config(page_title="Máy Tính Bỏ Túi Của Tôi",layout="centered")
st.title("Máy Tính Bỏ Túi Đơn Giản")
st.header("Nhập các số của bạn:")
num1 = st.number_input("Số thứ nhất", value=0.0)
num2 = st.number_input("Số thứ hai", value=0.0)
st.header("Chọn phép toán:")
operation = st.selectbox(
    "Phép toán",
    ("Cộng (+)", "Trừ (-)", "Nhân (*)", "Chia (/)")

)
st.button("Tính toán")


if st.button:
    result = 0
    if operation == "Cộng (+)":
        result = num1 + num2
    
    elif operation == "Trừ (-)":
        result = num1 - num2
    
    elif operation == "Nhân (*)":
        result = num1 * num2
    
    elif operation == "Chia (/)":
        
        if num2 != 0:
            result = num1 / num2
        
        else:
            st.error("Lỗi: Không thể chia cho 0!")    
            st.stop()
    
    
    st.success(f"Kết quả: {result}")
    