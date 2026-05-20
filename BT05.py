is_loop = True
is_loop2 = True
is_loop3 = True
out_looping = True
while out_looping == True:
    print("=======================================")
    print("KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI")
    print("=======================================\n")

    print("[Nhập thông tin cá nhân]")
    employee_id = str(input("1. Enter employee id: "))
    employee_name = str(input("2. Enter full name: "))
    while is_loop == True:
        current_salary = float(input("3. Enter current salary in VND (number > 0): "))
        if current_salary <= 0:
            print("[!] LỖI: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")
        else:
            is_loop = False
    while is_loop2 == True:
        perfromance = float(input("4. Enter performance score(1.0 to 5.0): "))
        if perfromance <= 1.0 or perfromance > 5.0:
            print("[!] LỖI: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!")
        else:
            is_loop2 = False
    while is_loop3 == True:
        year_of_experience = int(input("Enter year of experience (Integer >= 0): "))  
        if year_of_experience < 0:
            print("[!] LỖI: Số năm kinh nghiệm cần lớn hơn hoặc bằng 0")
        else:
            is_loop3 = False

    print("=======================================")
    print("         E-PROFILE CẬP NHẬT            ")
    print("=======================================")
    print(f"- ID: {employee_id}")
    print(f"- Name: {employee_name}")
    print(f"- Salary: {current_salary} VND")
    print(f"- KPI Score: {perfromance}/5.0")
    print(f"- Experience: {year_of_experience} year")

    print("=======================================")
    print("             IT SYSTEM LOG             ")
    print("=======================================")

    print("employee_id  | ",type(employee_id))
    print("employee_name    | ",type(employee_name))
    print("current_salary   | ",type(current_salary))
    print("perfromance_score    | ",type(perfromance))
    print("experience_year  | ",type(year_of_experience))
    print("----------------------------------------")
    decision = input("Do you want to enter another employee? (y/n): ")
    if decision == "n":
        out_looping = False
        print("Đang tắt Kiosk... Tạm biệt!")