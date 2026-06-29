# Bài 8. Tiền boa, thuế và tổng số
# Mục đích: Hiển thị từng số tiền này và tổng số
# Tác giả: Nguyễn Minh Triết
TIENBOA = 0.18
THUE = 0.07
tien_an = float(input("Nhập phí thực phẩm: "))
tienBoa = tien_an * TIENBOA
thueDoanhThu = tien_an * THUE
tongBuaAn = tien_an + tienBoa + thueDoanhThu
print("Tiền boa:", tienBoa)
print("Thue doanh thu:",thueDoanhThu)
print("Tổng tiền cả bữa ăn:", tongBuaAn)