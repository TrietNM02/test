# Bài 9. Phép đo vòng tròn
# Mục đích: Tính chu vi và diện tích hình tròn
# Tác giả: Nguyễn Minh Triết
import math
ban_kinh = float(input("Nhập bán kính hình tròn: "))
dien_tich = math.pi * ban_kinh**2
chu_vi = 2 * math.pi * ban_kinh
print("Diện tích hình tròn =",dien_tich)
print("Chu vi hình tròn =",chu_vi)