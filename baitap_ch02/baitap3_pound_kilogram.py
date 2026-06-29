# Bài 3.Pound sang Kilogram
# Mục đích: nhập khối lượng của một vật thể tính bằng pound, 
# sau đó tính toán và hiển thị khối lượng của vật thể tính bằng kilôgam.
# Tác giả: Nguyễn Minh Triết
CONVERT = 0.454
pound=float(input('Mời nhập vào khối lượng của 1 vật thể(pound): '))

kilogram = pound * CONVERT

print(pound,'pound =', kilogram, 'kilogram')