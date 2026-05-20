# trong đoạn code cũ điệu kiện if mặc dù đúng nhưng khi chạy trương trình 
# vẫn chạy tiếp các câu lệnh phía sau vì ở câu điều kiện hoàn toàn không có hàm dừng chạy 
# vì thế mà dẫn đến việc working_days = 0 thì thông báo tiền thưởng vẫn được gửi đi
# nên ta cần thêm exit() vào trong if


print(" HỆ THỐNG GỬI EMAIL THƯỜNG TẾT -")
# Vòng lặp chạy dúng 3 lần cho 3 nhân viên
for employee_number in range(1, 4):
    print(" Đang xử lý nhân viên số", employee_number, "---")
    # Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))
    # Kiểm tra diều kiện
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghi cả tháng. Không xét duyệt thường.")
        exit()
    bonus_amount = working_days * 200000
    print("→ Đã gửi Email: Chúc mừng nhận dược", bonus_amount, "VNĐ tiền thường!")
    print("-----------------------------------------\n")

print("Đã hoàn tất quá trình duyệt thường cho 3 nhân viên!")