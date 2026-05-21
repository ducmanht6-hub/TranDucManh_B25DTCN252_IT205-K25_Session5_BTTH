employee_num = int(input('Nhập số lượng nhân viên: '))

for i in range(employee_num):   
    name = input('Nhập tên nhân viên: ')
    day_work = int(input('Nhập số ngày làm: '))
    if day_work < 0 or day_work > 22:
        print('Dữ liệu không hợp lệ!')
        continue
    elif day_work == 0:
        print('Nhân viên nghỉ toàn bộ tháng!')
    else:
        for total_days in range(day_work,day_work + 1):
            print(f'{name}:' + '*' * total_days)
            for days_check in range(day_work,day_work + 1):
                if day_work >= 18:
                    print('Làm việc chăm chỉ')
                elif day_work < 10:
                    print('Làm việc ít')
                else:
                    print('Làm việc bình thường')
