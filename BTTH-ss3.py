while True:
    total_employees = int(input("Nhập số lượng nhân viên: "))
    
    for employee_index in range(1, total_employees + 1):
        print(f"Nhân viên {employee_index}")
        
        employee_name = input("Tên nhân viên: ").strip()
        working_days = int(input("Số ngày đi làm: "))
        
        print("Thông tin nhân viên:")
        print(f"Tên: {employee_name}")
        print(f"Số ngày đi làm: {working_days}")
        
        if working_days < 20:
            print("Cần cải thiện chuyên cần")
        else:
            print("Nhân viên chuyên cần tốt")
            
    confirm = input("Tiếp tục chương trình? (y/n): ").strip().lower()
    
    if confirm == 'n':
        print("Chương trình kết thúc")
        break 