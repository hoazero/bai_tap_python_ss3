# input employee_id, employee_name, departments kiểu str có .strip()
# điều kiện if nếu employee_id hoặc employee_name bằng rỗng thì hiển thị lỗi và dừng code
# sau đó in ra phiếu nhân viên


for employees in range(1,4):
    employee_id = input("Mã nhân viên: ").strip()
    employee_name = input("Họ và tên nhân viên: ").strip()
    departments = input("Phòng ban công tác: ").strip()

    if employee_id == "" or employee_name == "":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        exit()

    print("------PHIẾU NHÂN VIÊN------")
    print(f"Mã       : {employee_id}")
    print(f"Tên      : {employee_name}")
    print(f"Phòng ban: {departments}")