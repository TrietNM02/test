# Bài 11. Tỉ lệ phần trăm nam nữ
# Hiển thị tỷ lệ phần trăm nam và nữ trong lớp.
# Tác giả: Nguyễn Minh Triết
PHANTRAMCALOP = 100
nam = int(input("Mời nhập vào số lượng học sinh nam: "))
nu = int(input("Mời nhập vào số lượng học sinh nữ: "))

lop = nam + nu
phanTramNam = (nam * PHANTRAMCALOP) / lop
phanTramNu = (nu * PHANTRAMCALOP) / lop

print(f"Phần trăm học sinh nam trong lớp: {phanTramNam:.2f}%")
print(f"Phần trăm học sinh nữ trong lớp: {phanTramNu:.2f}%")