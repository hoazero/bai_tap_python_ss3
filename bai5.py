# input: employee_id - str, full_name - str, salary - int, score - float, year_experience - int
# dùng while cho từng input nếu thỏa mãn điều kiện lỗi thì in lỗi sau đó bắt nhập lại
# và vòng lặp while sẽ dừng lại khi điều kiện vòng lặp sai tức dữ liệu nhập là dữ liệu đúng
# tất cả nhét vào 1 while lớn với điều kiện choice != "n" nếu chọn n thì kết thúc chương trình 
# và xin ra thông báo kết thúc
# nếu không thì nhập tiếp


choice = "y"

while choice != "n":

    employee_id = input("enter employee id: ").strip()
    full_name = input("enter full name: ").strip()
    salary = int(input("enter current salary in VND (number > 0): "))
    score = float(input("enter performance score (1.0 to 5.0): "))
    year_experience = int(input("enter year of experience (integer >= 0): "))

    while employee_id == "":

        if employee_id == "":
            print("[!]Lỗi: mã không được để trống")

        employee_id = input("enter employee id: ").strip()


    while full_name == "":

        if full_name == "":
            print("[!]Lỗi: tên không được để trống")

        full_name = input("enter full name: ").strip()

    while salary <= 0:

        if salary <= 0:
            print("[!] LỖI: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")

        salary = int(input("enter current salary in VND (number > 0): "))

    while score < 1.0 or score > 5.0:

        if score < 1.0 or score > 5.0:
            print("[!] LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!")

        score = float(input("enter performance score (1.0 to 5.0): "))

    while year_experience < 0:

        if year_experience < 0:
            print("[!] LỖI: năm phải lớn hơn hoặc bằng 0!")

        year_experience = int(input("enter year of experience (integer >= 0): "))

    print("E-PROFILE CẬP NHẬT")

    print(f"ID: {employee_id}")
    print(f"Name: {full_name}")
    print(f"Salary: {salary} VNĐ")
    print(f"KPI Score: {score}/5.0")
    print(f"Experience: {year_experience} years")


    print("IT SYSTEM LOG")

    print(f"employee_id     | {type(employee_id)}")
    print(f"full_name       | {type(full_name)}")
    print(f"salary          | {type(salary)}")
    print(f"score           | {type(score)}")
    print(f"year_experience | {type(year_experience)}")

    choice = input("Do you want to enter another employee? (y/n): ")

print("Đang tắt Kiosk... Tạm biệt!")
