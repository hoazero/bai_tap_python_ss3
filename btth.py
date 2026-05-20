while True:
    number_of_employees = int(input('Nhập số lượng nhân viên:'))
    for i in range(1,number_of_employees + 1):
        employeese_name = input('Nhập tên nhân viên:')
        number_of_works_days = int(input('Nhập số ngày đi làm:'))
    print('\nThông tin nhân viên')
    print(f'Tên nhân viên: {employeese_name}')
    print(f'Số ngày đi làm: {number_of_works_days}')
    if number_of_works_days < 20:
        print('Cần cải thiện chuyên cần')
    else:
        print('Nhân viên chuyên cần tốt')  
    programm = input('Tiếp tục chương trình? (y/n): ').lower()
    if programm == 'n':
        break
print('Chương trình kế thúc')