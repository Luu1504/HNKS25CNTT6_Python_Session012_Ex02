# Thông tin nhân viên ban đầu
employee = {
    "employee_id": "NV001",
    "full_name": "Nguyễn Văn An",
    "department": "Python Backend",
    "status": "probation"
}

# Sửa lỗi: Truy cập bằng tên key "employee_id" thay vì dùng index số 0
employee_id = employee["employee_id"]

# Sửa lỗi: Truy cập bằng đúng tên key "full_name" thay vì "name"
full_name = employee["full_name"]

# Sửa lỗi: Gán lại giá trị vào đúng key "status" để cập nhật trạng thái
employee["status"] = "official"

# Sửa lỗi: Thêm key mới bằng cách gán trực tiếp (Dictionary không dùng append)
employee["base_salary"] = 15000000

# Sửa lỗi: Xóa phần tử bằng đúng key "department" thay vì "team"
del employee["department"]

# Hiển thị kết quả ra Console theo đúng định dạng yêu cầu của Yody
print("Mã nhân viên:", employee_id)
print("Họ tên nhân viên:", full_name)
print("Thông tin nhân viên sau xử lý:", employee)