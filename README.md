# Dusadee Smart Money Manager V1.1 — Cyber Purple
เว็บภาษาไทยสำหรับใช้ส่วนตัวบนเครื่อง Windows ด้วย Python 3.10+ และ SQLite

1. แตก ZIP แล้วเปิด CMD ในโฟลเดอร์ที่มี app.py
2. `python -m venv .venv`
3. `.venv\Scripts\activate.bat`
4. `python -m pip install -r requirements.txt`
5. `python -m streamlit run app.py --server.port 8503`
6. เปิด http://localhost:8503

ฐานข้อมูล money.db สร้างอัตโนมัติ เก็บจำนวนเงินเป็นสตางค์ สำรองไฟล์เมื่อปิดโปรแกรมแล้ว ห้ามอัปโหลดฐานข้อมูลจริงขึ้น GitHub ไม่มีระบบสมาชิกหรือแยกผู้ใช้ ไม่เหมาะกับการเปิดสาธารณะด้วยข้อมูลจริง ธีมปรับสีหลักด้วย CSS ไม่ใช่ทุก widget เมนูย่อเฉพาะชื่อ ไม่ย่อความกว้างของ sidebar ใช้ปุ่มพับ sidebar ของ Streamlit ได้ เป้าหมายออมเป็นตัวติดตามแยกจากยอดเงินสุทธิ

ทดสอบด้วยข้อมูลสมมติ: เพิ่มรายรับ 1000 รายจ่าย 250 ตรวจยอด 750 แก้ไข ลบ ปิดเปิดใหม่ ตรวจข้อมูล ตั้งงบและเป้าหมาย ส่งออก CSV/Excel

## อัปเดตจาก V1.0
ปิดโปรแกรมด้วย Ctrl+C สำรองโฟลเดอร์เดิมและ money.db จากนั้นคัดลอก app.py และโฟลเดอร์ .streamlit จาก ZIP ไปทับในโฟลเดอร์เดิมที่มี money.db ห้ามลบหรือแทนที่ money.db ไม่มีการเปลี่ยน schema หรือคำสั่ง SQL
ใช้ virtual environment เดิมและรันคำสั่งเดิมได้ ธีม Light ใน Sidebar เป็น CSS override ไม่ใช่การเปลี่ยนธีม native ทุก widget; หากต้องการเปลี่ยน native theme ให้ใช้ Settings ของ Streamlit ด้วย
