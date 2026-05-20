# input new_num_employee đặt mặc định là số âm
# vòng lặp while điều kiện new_num_employee <= 0
# trong while cho nhập lại số new_num_employee
# và kiểm tra điều kiện if else nếu new_num_employee <= 0 thì in ra lỗi
# nếu ngược lại in ra thành công và kết thúc chương trình



new_num_employee = -1

while new_num_employee <= 0:
    new_num_employee = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này:"))

    if new_num_employee <= 0:
        print(f"[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn {new_num_employee}")
    else:
        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {new_num_employee} nhân sự mới!")

print("CHƯƠNG TRÌNH KẾT THÚC")