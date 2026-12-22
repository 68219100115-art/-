import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="BOOKING Pet Café",
    page_icon="🐶🐱"
)

#กำหนดราคาแพ็คเกจ
prices = {
    "Trial":79,
    "Standard":129,
    "VIP":199
}

#แสดงหัวข้อเว็บไซต์
st.title("🐶🐱BOOKING Pet Café")
st.write("ระบบจองคิวคาเฟ่สัตว์เลี้ยงออนไลน์")

st.divider()

#แสดงประเภทตั๋ว
st.subheader("แพ็คเกจ")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Trial")
  st.write("79 บาท")

with col2:
  st.info("Standard")
  st.write("129 บาท")

with col3:
  st.info("VIP")
  st.write("199 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มจองคิว")
name = st.text_input("ชื่อผู้จอง")
session = st.selectbox(
    "เลือกแพ็คเกจ",
    ["Trial","Standard","VIP"]
)
quantity = st.number_input(
    "จำนวนคิว",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคา
price = prices[session]
total = price * quantity

st.write("ราคาต่อการจอง: ",price,"บาท")
st.write("จำนวน: ",quantity,"คิว")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการจอง"):
  if name == " ":
    st.error("กรุณากรอกชื่อผู้จอง")
  else:
    st.success("จองคิวเรียบร้อยแล้ว!")

    st.subheader("สรุปการจอง")

    st.write("ชื่อผู้จอง:",name)
    st.write("ประเภทแพ็คเกจ:",session)
    st.write("จำนวน:",quantity,"คิว")
    st.write("ราคาต่อคิว:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("BOOKING Pet Café")
