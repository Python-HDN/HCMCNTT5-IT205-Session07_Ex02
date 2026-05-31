def main ():
    transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "
    # Gán lại transaction 
    # transaction.strip()
    transaction = transaction.strip()
    # Đổi lại dấu phân cách
    # parts = transaction.split("-")
    parts = transaction.split("|")

    student_name = parts[0].title()
    course_code = parts[1].strip()
    # Ép lại kiểu để dùng f-string
    amount = int (parts[2].strip())
    status = parts[3].upper().strip()

    print("Học viên:", student_name)
    print("Khóa học:", course_code)
    # Định dạng lại f-string của số tiền
    # print("Số tiền:", amount, "VND")
    print(f"Số tiền: {amount:,} VND")
    print("Trạng thái:", status)
    
if __name__ == "__main__":
    main()