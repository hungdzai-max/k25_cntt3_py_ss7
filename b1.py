# 1. Khởi tạo dữ liệu đầu vào (Giữ nguyên từ hệ thống)
student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

# 2. Thực hiện chuẩn hóa bằng cách liên chuỗi phương thức và gán lại biến
# Xóa khoảng trắng 2 đầu TRƯỚC, viết hoa chữ cái đầu mỗi từ SAU
student_name = student_name.strip().title()

# Xóa khoảng trắng 2 đầu TRƯỚC, viết hoa toàn bộ SAU
student_code = student_code.strip().upper()

# Xóa khoảng trắng 2 đầu TRƯỚC, viết thường toàn bộ SAU
email = email.strip().lower()

# 3. In kết quả kiểm tra
print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)
