import streamlit as st
import random

# ตั้งค่า page
st.set_page_config(page_title="📝 เกมจับคู่คำศัพท์", page_icon="📝", layout="centered")

# Header
st.markdown("<h1 style='text-align: center; color: #FF5733;'>📝 เกมจับคู่คำศัพท์ 📝</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center;'>จับคู่คำศัพท์ภาษาอังกฤษกับความหมายภาษาไทย!</p>", unsafe_allow_html=True)

# dictionary คำศัพท์
คำศัพท์ = {
    "apple": "แอปเปิล",
    "banana": "กล้วย",
    "cat": "แมว",
    "dog": "สุนัข",
    "grape": "องุ่น",
    "orange": "ส้ม"
}

# สุ่มคำศัพท์
if 'คำลับ' not in st.session_state:
    st.session_state.คำลับ = random.choice(list(คำศัพท์.keys()))
if 'รอบ' not in st.session_state:
    st.session_state.รอบ = 1

# รับคำตอบจากผู้เล่น
ทาย = st.selectbox("เลือกคำแปลภาษาไทยที่ถูกต้อง:", list(คำศัพท์.values()))

# ปุ่มตรวจสอบ
if st.button("ตรวจสอบ!"):
    if คำศัพท์[st.session_state.คำลับ] == ทาย:
        st.markdown("<h1 style='text-align: center; font-size:100px;'>🎉</h1>", unsafe_allow_html=True)
        st.success(f"ถูกต้อง! คำว่า **{st.session_state.คำลับ}** แปลว่า **{ทาย}**")
        # สุ่มคำใหม่และรีเซ็ตรอบ
        st.session_state.คำลับ = random.choice(list(คำศัพท์.keys()))
        st.session_state.รอบ = 1
    else:
        st.markdown("<h1 style='text-align: center; font-size:100px;'>❌</h1>", unsafe_allow_html=True)
        st.error(f"ผิดแล้ว! คำว่า **{st.session_state.คำลับ}** แปลว่า **{คำศัพท์[st.session_state.คำลับ]}** 😅")
        st.session_state.รอบ += 1

# แสดงรอบปัจจุบัน
st.info(f"คุณอยู่ในรอบที่ {st.session_state.รอบ}")
