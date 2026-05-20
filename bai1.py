# ở code cũ người ta đã để total_budget = 0 trong vòng lặp 
# nên mỗi khi chạy sang vòng lặp kế tiếp thì total_budget đều được update = 0 
# khiến total_budget chỉ nhận lương của người cuối cùng
# nên để sửa lỗi này ta cần đưa total_budget = 0 ra ngoài vòng lặp0

print("- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ")
# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên 
total_budget = 0

for employee_number in range(1, 4):
    # Khởi tạo chiếc hộp dựng tổng tiến 
    print("Dang xử lý nhân viên số", employee_number)
    # Nhập mức lương
    salary = int(input(" Nhập mức lương (VNĐ): "))
    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp 
    total_budget = total_budget + salary
# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình 
print(" KẾT QUẢ: TỐNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VND")