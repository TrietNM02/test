# Bài 13. Trồng nho
# Mục đích: tính toán và hiển thị số lượng nho sẽ phù hợp trong hàng
# Tác giả: Nguyễn Minh Triết

r = float(input("Nhập chiều dài của hàng(feet): "))
e = float(input("Nhập khoảng không gian được sử dụng bởi cụm trụ cuối(feet): "))
s = float(input("Nhập khoảng cách giữa các dây leo(feet): "))

v = (r - 2 * e) / s #số lượng nho phù hợp trong hàng

print(f"Số lượng nho phù hợp trồng trên 1 hàng: {int(v)}")