# Bài 10.Điều chỉnh thành phần
# hỏi người dùng muốn làm bao nhiêu bánh quy, sau đó hiển thị số cốc của mỗi 
# thành phần cần thiết cho số lượng bánh quy được chỉ định
# Tác giả: Nguyễn Minh Triết

CHENDUONG = 1.5
CHENBO = 1
CHENBOTMI = 2.75
BANHQUY = 48
banh_quy_muon = int(input("Số bánh quy muốn làm: "))

ti_le = banh_quy_muon / BANHQUY
chen_duong_can = CHENDUONG * ti_le
chen_bo_can = CHENBO * ti_le
chen_bot_mi_can = CHENBOTMI * ti_le

print("Cần")
print(chen_duong_can,"chén đường")
print(chen_bo_can,"chén bơ")
print(chen_bot_mi_can,"chén bột mì")
print("Để làm",banh_quy_muon,"bánh quy")

