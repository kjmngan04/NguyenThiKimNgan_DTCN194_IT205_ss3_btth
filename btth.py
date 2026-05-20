count_employee = int(input('NHập số lượng nhân viên:'))
print(count_employee)

isContinue = True

while count_employee > 0 and isContinue:
    while True:
        input_Name = input('Nhập vào tên: ').strip()
        if(input_Name != ""):
            break
        print('Yêu cầu nhập lại')
    while True:
        input_workday = input('Nhập số ngày đi làm').strip()
        if(input_workday != ""):
            workday = int(input_workday)
            if(workday > 0):
                break
            else:
                print("ngày làm phải lớn hơn 0")
        else:
            print(f"yêu cầu nhập lại {input_workday}")

    print("-"*50)
    print(" "*22 + "Thông tin nhân viên" + " "*22)
    print("-"*50)
    print(f"Tên: {input_Name}")
    print(f"Số ngày đi làm: {workday}")
    print("-"*50)
    if(workday < 20):
        print("Cần cải thiện chuyên cần")
    else:
        print("Nhân viên chuyên cần tốt")
    
    count_employee -= 1

    if count_employee == 0:
        print("Đã nhập đủ")
        break
    confirm = input("Tiếp tục chương trình? (y/n): ").strip().lower()
    isContinue = True if confirm == "y" else False
