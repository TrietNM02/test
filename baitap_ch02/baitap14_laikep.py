# Bài 14. Lãi kép
# Mục đích: Tính toán và hiển thị số tiền sẽ có trong tài khoản sau số năm được chỉ định. 
# Tác giả: Nguyễn Minh Triết

import math

PHANTRAM = 100
p = float(input("Nhập số tiền gốc ban đầu được gửi vào tài khoản: "))
r = float(input("Nhập lãi xuất hàng năm(%): "))
n = int(input("Nhập số lần lãi kép mỗi năm: "))
t = int(input("Nhập số năm tích lũy: "))

a = p * math.pow((1 + ((r / PHANTRAM) / n)), n * t)

print(f"Số tiền trong tài khoản sau {t} năm: {a:,.2f} VNĐ")
