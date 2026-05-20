# for variable_name in range (start, stop, step)

# for i in range(1,11,1): # start bỏ trống = 0, step bỏ trống = 1
#     print(i)

# for i in range(5,-3,-1):
#     print(i)

# user_input = int(input("Nhập số bất kỳ"))

# while user_input != 0:
#     print("Chưa đúng")
#     user_input = int(input("Nhập số bất kỳ"))


full_name = ""
choice = ""
while choice != 3:
    choice = int(input("nhập lựa chọn: "))
    match choice:
        case 1:
            full_name = input("nhập tên: ")
            print(f"xin chào {full_name}")
            
        case 2:
            print(f"tạm biệt {full_name}")
            full_name = ""
            
        case _:
            print("nhập sai !!!")
            
print("thoát")