for i in range(3) :
    employee_id = input("Nhập mã nhân viên : ")
    full_name_employee = input("Nhập họ và tên nhân viên : ")
    collab_department = input("Nhập phòng ban công tác : ")
    if employee_id == "" or full_name_employee == "" :
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.\n")
    else :
        print(" \n--- Phiếu Hồ sơ Điện tử --- \n")
        print(f"Mã nhân viên : {employee_id}")
        print(f"Họ và tên : {full_name_employee}")
        print(f"Phòng ban công tác : {collab_department}\n")
        print("Hoàn thành khởi tạo hồ sơ . Đang kết thúc chương trình.")
        
# Phân tích và thiết kế giải pháp :
# 1. Phân tích Input/Output
# Input (Dữ liệu đầu vào):

# Số lần lặp cố định: 3 nhân viên
# Với mỗi nhân viên:
# employee_id: Mã nhân viên (string)
# full_name_employee: Họ và tên (string)
# department: Phòng ban công tác (string)


# Output (Dữ liệu đầu ra mong đợi):

# Nếu dữ liệu không hợp lệ (mã hoặc tên rỗng): In thông báo cảnh báo và bỏ qua in phiếu.
# Nếu dữ liệu hợp lệ: In phiếu hồ sơ điện tử với đầy đủ thông tin.
# Chương trình luôn chạy đủ 3 lần nhập liệu.

# 2. Đề xuất giải pháp

# Sử dụng vòng lặp for với range(3) để đảm bảo chạy đúng 3 lần.
# Kiểm tra dữ liệu hợp lệ bằng điều kiện: if employee_id == "" or full_name_employee == ""
# Sử dụng cấu trúc if - else để tách biệt hai trường hợp (rõ ràng, dễ hiểu).

# 3. Mô tả luồng chương trình:

# Vào vòng lặp 3 lần.
# Nhập 3 thông tin.
# Kiểm tra điều kiện hợp lệ.
# Phân nhánh:
# Không hợp lệ → In cảnh báo → Quay lại vòng lặp mới.
# Hợp lệ → In phiếu hồ sơ → Quay lại vòng lặp mới.
# Sau khi xong 3 nhân viên, chương trình kết thúc.