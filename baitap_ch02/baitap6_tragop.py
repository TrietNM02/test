# Bài 6. Trả góp 
# Mục đích: Cho người dùng biết tổng số tiền mua hàng và mỗi đợt sẽ có giá bao nhiêu. 
# Tác giả: Nguyễn Minh Triết
THUE = 0.05
tienMuaHang = float(input("Số tiền mua hàng: "))
countTraGop = int(input("Số lần trả góp bạn muốn: "))
tienSauThue = tienMuaHang + tienMuaHang * THUE
pricePerTraGop = tienSauThue / countTraGop
print('Tổng tiền mua hàng sau thuế:', tienSauThue, "VNĐ")
print('Số tiền mỗi lần phải trả:', pricePerTraGop,"VNĐ")
