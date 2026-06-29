# Bài 4. Tổng số tiền mua hàng 
# Mục đích: hiển thị tổng phụ của giao dịch bán, 
# số tiền thuế bán hàng và tổng số
# Tác giả: Nguyễn Minh Triết
TAX = 0.07
matHang1 = float(input("Giá mặt hàng 1: "))
matHang2 = float(input("Giá mặt hàng 2: "))
matHang3 = float(input("Giá mặt hàng 3: "))
matHang4 = float(input("Giá mặt hàng 4: "))
matHang5 = float(input("Giá mặt hàng 5: "))
sum = matHang1 + matHang2 + matHang3 + matHang4 + matHang5
tax = sum * TAX
print('Thuế:',tax)
print('Tổng doanh thu:',sum + tax)
