students_management = [
    {"student_id": "SV001", "full_name": "Nguyen Van A", "score_management": (8.5, 7.0, 9.0, 8.17), "rank_student": "Giỏi"}
]

def rank_input(avg_score):
    if avg_score >=8:
        return "Giỏi"
    elif avg_score >= 7:
        return "Khá"
    elif avg_score >= 5:
        return "Trung Bình"
    else:
        return "Yếu"
def input_subject(subject):
        try:
            score = float(input(f"Nhập điểm môn {subject}: ").strip())
            if 0<= score <= 10:
                return score
            print("Điểm phải nằm trong khoảng 0-10")
            return
        except ValueError:
            print("Vui lòng chỉ nhập số")

def read_strudents_list(student_list):
    if not student_list:
        print("Danh sách trống")
        return
    print("--- Danh Sách Sinh Viên ---")
    print(f"{'STT':<5} | {'Mã SV':<10} | {'Tên Sinh Viên':<20} | {'Điểm Toán':<10} | {'Điểm Lý':<10} | {'Điểm Hóa':<10} | {'Điểm TB':<10} | {'Xếp loại'}")
    print("-"*110)
    for index, student in enumerate(student_list,1):
        math_score, physic_score, chemis_score, avg_score = student['score_management']
        print(f"{index:<5} | {student['student_id']:<10} | {student['full_name']:<20} | {math_score:<10.2f} | {physic_score:<10.2f} | {chemis_score:<10.2f} | {avg_score:<10.2f} | {student['rank_student']}")
    print("-"*110)
def add_student(student_list):
    student_id = input("Nhập mã sinh viên cần thêm: ").strip().upper()
    if not student_id:
        print("Không được để trống mã sinh viên")
        return
    for student in student_list:
        if student['student_id'] == student_id:
            print("Mã sinh viên đã tồn tại vui lòng nhập mã khác")
            return
    name_input = input("Nhập tên sinh viên: ").strip().title()
    if not name_input:
        print("Tên sinh viên không được để trống")
        return
    math_score_new = input_subject("Toán")
    physic_score_new = input_subject("Lý")
    chemis_score_new = input_subject("Hóa")
    avg_score_new = round((math_score_new + physic_score_new + chemis_score_new)/3, 2)
    rank_student_new = rank_input(avg_score_new)
    new_student = {"student_id": student_id, "full_name": name_input, "score_management":(math_score_new, physic_score_new, chemis_score_new, avg_score_new), "rank_student": rank_student_new}
    student_list.append(new_student)
    print("Đã tiếp nhận thành công !")

def uppdate_student(student_list):
    student_id = input("Nhập mã sinh viên cần cập nhật: ").strip().upper()
    if not student_id:
        print("Không được để trống mã sinh viên")
        return
    for student in student_list:
        if student['student_id'] == student_id:
            math_score_new = input_subject("Toán")
            physic_score_new = input_subject("Lý")
            chemis_score_new = input_subject("Hóa")
            avg_score_new = round((math_score_new + physic_score_new + chemis_score_new)/3, 2)
            rank_student_new = rank_input(avg_score_new)
            student['score_management'] = (math_score_new, physic_score_new, chemis_score_new, avg_score_new)
            student['rank_student'] = rank_student_new
            print("Đã cập nhật điểm sinh viên thành công!")
            return
    print("Mã sinh viên đã không tồn tại vui lòng nhập lại")

def remove_student(student_list):
    student_id = input("Nhập mã sinh viên cần xóa: ").strip().upper()
    if not student_id:
        print("Không được để trống mã sinh viên")
        return
    for student in student_list:
        if student['student_id'] == student_id:
            confirm = input("Bạn chắc chắn muốn xóa sinh viên này ? (y/n): ").strip().lower()
            if not confirm:
                print("Vui lòng nhập lựa chọn")
                return
            if confirm == "y":
                student_list.remove(student)
                print("Đã xóa sinh viên thành công sinh viên")
                return
    print("Sinh viên không tồn tại trong hệ thống")

def search_student(student_list):
    student_id = input("Nhập mã sinh viên cần tìm: ").strip().upper()
    if not student_id:
        print("Không được để trống mã sinh viên")
        return
    for student in student_list:
        if student['student_id'] == student_id:
            print(f"{'Mã SV':<10} | {'Tên Sinh Viên':<20} | {'Điểm Toán':<10} | {'Điểm Lý':<10} | {'Điểm Hóa':<10} | {'Điểm TB':<10} | {'Xếp loại'}")
            print("-"*105)
            math_score, physic_score, chemis_score, avg_score = student['score_management']
            print(f"{student['student_id']:<10} | {student['full_name']:<20} | {math_score:<10.2f} | {physic_score:<10.2f} | {chemis_score:<10.2f} | {avg_score:<10.2f} | {student['rank_student']}")
            print("-"*105)
            return
    print("Không tìm thấy sinh viên")

def report_student(student_list):
    count_good = 0
    count_enought = 0
    count_mid = 0
    count_weak = 0
    for student in student_list:
        avg_score = student['score_management'][3]
        if avg_score >= 8:
            count_good += 1
        elif avg_score >= 7:
            count_enought += 1
        elif avg_score >= 5:
            count_mid += 1
        else:
            count_weak+= 1
    print("Báo cáo thống kê điểm sinh viên")
    print(f"SV Giỏi: {count_good}")
    print(f"SV Khá: {count_enought}")
    print(f"SV Trung bình: {count_mid}")
    print(f"SV Yếu: {count_weak}")


def main():
    while True:
        choice = input("""==== Quản lý Sinh Viên Đẹp Trai ====
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xoá sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm TB 
7. Thoát 
                       
Nhập lựa chọn của bạn: """).strip()
        match choice:
            case "1":
                read_strudents_list(students_management)
            case "2":
                add_student(students_management)
            case "3":
                uppdate_student(students_management)
            case "4":
                remove_student(students_management)
            case "5":
                search_student(students_management)
            case "6":
                report_student(students_management)
            case "7":
                print("Đã thoát chương trình")
                break
            case _:
                print("Không có lựa chọn này")

main()