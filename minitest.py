order_student = [
    {
        'id': 'SV001',
        'name': 'Nguyen Van A',
        'math_score': 8.5,
        'physic_score': 7.0,
        'chemistry_score': 9.0,
        'average_score': 8.17,
        'grade': 'Gioi'
    },
    {
        'id': 'SV002',
        'name': 'Le Thi B',
        'math_score': 6.0,
        'physic_score': 5.5,
        'chemistry_score': 6.5,
        'average_score': 6.0,
        'grade': 'Kha'
    }
]

def check_id(id, order_student):
    list_id = [id['id'] for id in order_student]
    if id in list_id:
        return list_id.index(id)
    else:
        return -1   

# def add_score():
#     while True:
#         try:
#             new_math_score = float(input("Cập nhật điểm toán"))
#             if new_math_score < 0:
#                 print("Điểm không thể âm")
#             else:
#                 break
#         except ValueError:
#             print("Vui lòng nhập đúng kiểu dữi liệu")
def add_grade(grade_score):
    if grade_score > 8:
        return "Giỏi"
    elif grade_score > 7:
        return "Khá"
    elif grade_score > 5:
        return "Trung bình"
    else:
        return "Yếu"

def show_student(order_student):
    print("--- DANH SÁCH SINH VIÊN ---")
    for student in order_student:
        print("ID: {id:<6} | Tên: {name:<15} | Toán: {math_score:.2f} | Lý: {physic_score:.2f} | Hóa: {chemistry_score:.2f} | Điểm TB: {average_score:.2f} | Học lực: {grade}".format_map(student))

def add_student(order_student):
    while True:
        add_id = input("Mời bạn nhập id sinh viên: ").upper().strip()
        if not add_id:
            print("Dữ liệu không được để trống!")
        else:
            index = check_id(add_id, order_student)
            if index != -1 :
                print("Mã sinh viên này đã tồn tại.")
            else:
                break

    list_score = []

    while True:
        add_name = input("Mời bạn nhập tên sinh viên: ").strip().title()
        if not add_name:
            print("Dữ liệu không được để trống")
        else:
            break

        
    add_score_math = float(input("Mời bạn nhập điểm Toán: "))
    add_score_physic = float(input("Mời bạn nhập điểm Lý: "))
    add_score_chemistry = float(input("Mời bạn nhập điểm Hóa: "))
    
    list_score.append(add_score_math)
    list_score.append(add_score_physic)
    list_score.append(add_score_chemistry)

    average_total = sum(list_score) / len(list_score)
    grade_student = add_grade(average_total)

    order_student.append({
        'id': add_id,
        'name': add_name,
        'math_score': add_score_math,
        'physic_score': add_score_physic,
        'chemistry_score': add_score_chemistry,
        'average_score': average_total,
        'grade': grade_student
    })
    print("Tiếp nhận sinh viên thành công!")

def update_score(order_student):
    while True:
        find_id = input("Mời bạn nhập mã sinh viên: ").strip().upper()
        if not find_id:
            print("id không được để trống")
        else:
            index = check_id(find_id, order_student)
            if index == -1:
                print(f"Không tìm thấy sinh viên {find_id}")
            else:
                break
    print(f"Cập nhật điểm cho sinh viên {order_student[index]['name']}")
    list_score = []
    while True:
        try:
            new_math_score = float(input("Cập nhật điểm toán: "))
            if new_math_score < 0:
                print("Điểm không thể âm")
            else:
                break
        except ValueError:
            print("Vui lòng nhập đúng kiểu dữi liệu: ")

    while True:
        try:
            new_physic_score = float(input("Cập nhật điểm lý: "))
            if new_physic_score < 0:
                print("Điểm không thể âm")
            else:
                break
        except ValueError:
            print("Vui lòng nhập đúng kiểu dữi liệu")

    while True:
        try:
            new_chemistry_score = float(input("Cập nhật điểm hóa: "))
            if new_chemistry_score < 0:
                print("Điểm không thể âm")
            else:
                break
        except ValueError:
            print("Vui lòng nhập đúng kiểu dữi liệu")

    list_score.append(new_math_score)
    list_score.append(new_physic_score)
    list_score.append(new_chemistry_score)

    new_average_total = sum(list_score) / len(list_score)
    new_grade = add_grade(new_average_total)

    order_student[index]['math_score'] = new_math_score
    order_student[index]['physic_score'] = new_physic_score
    order_student[index]['chemistry_score'] = new_chemistry_score
    order_student[index]['average_score'] = new_average_total
    order_student[index]['grade'] = new_grade

    print(f"Cập nhật điểm thành công cho sinh viên {find_id}")

def delete_student(order_student):
    while True:
        find_id = input("Mời bạn nhập mã sinh viên: ").strip().upper()
        if not find_id:
            print("Mã sinh viên không được để trống!")
            continue
            
        index = check_id(find_id, order_student)
        if index == -1:
            print(f"Không tìm thấy sinh viên {find_id}")
        else:
            break 

    while True:
        is_confirm = input(f"Bạn có chắc chắn muốn xóa sinh viên {find_id} không? (yes/no): ").strip().lower()
        
        if is_confirm == 'yes':
            restore = order_student.pop(index) 
            print(f"Xóa sinh viên {find_id} thành công!")
            return restore 
            
        elif is_confirm == 'no':
            print("Đã hủy thao tác xóa.")
            return None 
            
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chỉ nhập 'yes' hoặc 'no'.")
    
# def find_student(order_student):
#     list_find = []
#     while True:
#         find_id = input("Mời bạn nhập mã sinh viên: ").strip().upper()
#         if not find_id:
#             print("Mã sinh viên không được để trống!")
#             continue
#         else:
#             for idx in order_student:
    

def main():
    while True:
        try:
            choice = int(input('''
    ============= STUDENT MANAGEMENT SYSTEM =============
    1. Hiển thị danh sách sinh viên
    2. Tiếp nhận sinh viên
    3. Cập nhật kết quả học tập
    4. Xóa sinh viên
    5. Tìm kiếm sinh viên
    6. Thống kê điểm TB
    7. Phân loại học lực
    8. Thoát chương trình
    ================================================
    Mời chọn chức năng (1-8):
    '''))
            if choice <= 0 or choice > 8:
                print("Vui lòng chọn đúng menu!")

            match choice:
                case 1:
                    show_student(order_student)
                case 2:
                    add_student(order_student)
                case 3:
                    update_score(order_student)
                case 4:
                    delete_student(order_student)

        except ValueError:
            print("Vui lòng nhập đúng kiểu dữ liệu!")

main()
    