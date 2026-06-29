# Bài 12. Chương trình giao dịch chứng khoán
# Mục đích:hiển thị các thông tin sau: 
# Số tiền Joe đã trả cho cổ phiếu. 
# Số tiền hoa hồng Joe đã trả cho nhà môi giới của mình khi anh ta mua cổ phiếu. 
# Số tiền mà Joe đã bán cổ phiếu. 
# Số tiền hoa hồng Joe đã trả cho người môi giới của mình khi anh ta bán cổ phiếu.
# Số tiền mà Joe đã để lại khi anh ta bán cổ phiếu và trả tiền cho người môi giới của mình (cả hai lần). 
# Nếu số tiền này là dương, thì Joe đã kiếm được lợi nhuận. Nếu số tiền âm, thì Joe đã mất tiền.
#Tác giả: Nguyễn Minh Triết

PTHOAHONG = 0.03
so_CP_da_mua = 2000
gia_mua_1_CP = 40.00
so_CP_da_ban = 2000
gia_ban_1_CP = 42.75

tong_tien_mua = so_CP_da_mua * gia_mua_1_CP
tong_tien_ban = so_CP_da_ban * gia_ban_1_CP
tong_tien_chi = tong_tien_mua + (tong_tien_mua * PTHOAHONG) + (tong_tien_ban * PTHOAHONG)
ket_qua_doanh_thu = tong_tien_ban - tong_tien_chi


print(f"Số tiền Joe mua {so_CP_da_mua} cổ phiếu: {tong_tien_mua:.2f}$")
print(f"Tiền hoa hồng trả khi mua: {(tong_tien_mua * PTHOAHONG):.2f}$")
print(f"Số tiền Joe bán {so_CP_da_ban} cổ phiếu: {tong_tien_ban:.2f}$")
print(f"Tiền hoa hồng trả khi bán: {(tong_tien_ban * PTHOAHONG):.2f}$")
print(f"Kết quả doanh thu của Joe: {ket_qua_doanh_thu:.2f}")

if(ket_qua_doanh_thu > 0):
    print("Joe đã kiếm được lợi nhuận")

else:
    print("Joe đã mất tiền")

