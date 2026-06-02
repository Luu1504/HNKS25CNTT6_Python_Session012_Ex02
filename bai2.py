saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:
    menu = """
    ===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====
    1. Xem danh sách sổ tiết kiệm
    2. Mở sổ tiết kiệm mới
    3. Cập nhật thông tin sổ tiết kiệm
    4. Tất toán hoặc xóa sổ tiết kiệm
    5. Tính lãi dự kiến khi đến hạn
    6. Kiểm tra điều kiện rút trước hạn
    7. Thoát chương trình
    =========================================================
    """
    print(menu)
    
    choice = input("Nhập lựa chọn của bạn (1-7): ").strip()
    
    # Bẫy 8: Nhập ngoài phạm vi hoặc nhập chữ
    if not choice.isdigit() or int(choice) < 1 or int(choice) > 7:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    choice_int = int(choice)
    
    match choice_int:
        case 1:
            # Chức năng 1: Xem danh sách
            if not saving_accounts:
                print("Danh sách sổ tiết kiệm hiện đang trống")
                continue
                
            print("\nDanh sách sổ tiết kiệm: ")
            for index, acc in enumerate(saving_accounts):
                stt = f"{index + 1}."
                lai_suat_str = f"{acc['interest_rate']}%/năm"
                ky_han_str = f"{acc['term_months']} tháng"
                print(f"{stt:<3} Mã sổ: {acc['account_id']:<7} | Khách hàng: {acc['customer_name']:<20} | Số tiền gửi: {acc['balance']:<12} | Kỳ hạn: {ky_han_str:<8} | Lãi suất: {lai_suat_str:<9} | Trạng thái: {acc['status']}")
                
        case 2:
            # Chức năng 2: Mở sổ tiết kiệm mới
            new_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            if new_id == "":
                print("Mã sổ không được để trống!")
                continue
                
            # Bẫy 1: Trùng mã sổ
            is_duplicate = False
            for acc in saving_accounts:
                if acc['account_id'] == new_id:
                    is_duplicate = True
                    break
                    
            if is_duplicate:
                print("Mã sổ tiết kiệm đã tồn tại!")
                continue
                
            # Bẫy 2: Bỏ trống tên
            new_name = input("Nhập tên khách hàng: ").strip().title()
            if new_name == "":
                print("Tên khách hàng không được để trống!")
                continue
                
            # Bẫy 3: Tiền và kỳ hạn không hợp lệ
            balance_str = input("Nhập số tiền gửi: ").strip()
            if not balance_str.isdigit() or int(balance_str) <= 0:
                print("Số tiền gửi không hợp lệ!")
                continue
                
            term_str = input("Nhập kỳ hạn gửi theo tháng: ").strip()
            if not term_str.isdigit() or int(term_str) <= 0:
                print("Kỳ hạn không hợp lệ!")
                continue
                
            # Bẫy 4: Lãi suất không hợp lệ (kiểm tra cả số thập phân)
            rate_str = input("Nhập lãi suất năm: ").strip()
            if not rate_str.replace('.', '', 1).isdigit() or float(rate_str) <= 0:
                print("Lãi suất không hợp lệ!")
                continue
                
            # Thêm vào hệ thống
            new_acc = {
                "account_id": new_id,
                "customer_name": new_name,
                "balance": int(balance_str),
                "term_months": int(term_str),
                "interest_rate": float(rate_str),
                "status": "active"
            }
            saving_accounts.append(new_acc)
            print("Đã mở sổ tiết kiệm thành công!")
            
        case 3:
            # Chức năng 3: Cập nhật thông tin sổ
            update_id = input("Nhập mã sổ tiết kiệm cần cập nhật: ").strip().upper()
            is_found = False
            
            for acc in saving_accounts:
                if acc['account_id'] == update_id:
                    is_found = True
                    
                    # Bẫy 6: Thao tác sổ đã đóng
                    if acc['status'] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
                        break
                        
                    new_name = input("Nhập tên khách hàng mới: ").strip().title()
                    if new_name == "":
                        print("Tên khách hàng không được để trống!")
                        break
                        
                    balance_str = input("Nhập số tiền gửi mới: ").strip()
                    if not balance_str.isdigit() or int(balance_str) <= 0:
                        print("Số tiền gửi không hợp lệ!")
                        break
                        
                    term_str = input("Nhập kỳ hạn mới theo tháng: ").strip()
                    if not term_str.isdigit() or int(term_str) <= 0:
                        print("Kỳ hạn không hợp lệ!")
                        break
                        
                    rate_str = input("Nhập lãi suất năm mới: ").strip()
                    if not rate_str.replace('.', '', 1).isdigit() or float(rate_str) <= 0:
                        print("Lãi suất không hợp lệ!")
                        break
                        
                    # Cập nhật dữ liệu
                    acc['customer_name'] = new_name
                    acc['balance'] = int(balance_str)
                    acc['term_months'] = int(term_str)
                    acc['interest_rate'] = float(rate_str)
                    print("Cập nhật thông tin thành công!")
                    break
                    
            # Bẫy 5: Không tìm thấy mã
            if not is_found:
                print("Không tìm thấy mã sổ tiết kiệm!")
                
        case 4:
            # Chức năng 4: Tất toán sổ
            close_id = input("Nhập mã sổ tiết kiệm cần tất toán/xóa: ").strip().upper()
            is_found = False
            
            for acc in saving_accounts:
                if acc['account_id'] == close_id:
                    is_found = True
                    if acc['status'] == "closed":
                        print("Sổ này đã được tất toán từ trước!")
                    else:
                        acc['status'] = "closed"
                        print(f"Đã tất toán thành công sổ {close_id}.")
                    break
                    
            if not is_found:
                print("Không tìm thấy mã sổ tiết kiệm!")
                
        case 5:
            # Chức năng 5: Tính lãi dự kiến
            calc_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
            is_found = False
            
            for acc in saving_accounts:
                if acc['account_id'] == calc_id:
                    is_found = True
                    
                    if acc['status'] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
                        break
                        
                    tien_lai = acc['balance'] * (acc['interest_rate'] / 100) * (acc['term_months'] / 12)
                    tong_tien = acc['balance'] + tien_lai
                    
                    print(f"Tiền lãi dự kiến khi đến hạn: {int(tien_lai):,} VNĐ")
                    print(f"Tổng tiền nhận khi đến hạn: {int(tong_tien):,} VNĐ")
                    break
                    
            if not is_found:
                print("Không tìm thấy mã sổ tiết kiệm!")
                
        case 6:
            # Chức năng 6: Kiểm tra rút trước hạn
            check_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
            is_found = False
            
            for acc in saving_accounts:
                if acc['account_id'] == check_id:
                    is_found = True
                    
                    if acc['status'] == "closed":
                        print("Không thể thao tác với sổ tiết kiệm đã tất toán!")
                        break
                        
                    actual_months_str = input("Nhập số tháng thực gửi: ").strip()
                    
                    # Bẫy 7: Số tháng thực gửi không hợp lệ
                    if not actual_months_str.isdigit() or int(actual_months_str) <= 0:
                        print("Số tháng thực gửi không hợp lệ!")
                        break
                        
                    actual_months = int(actual_months_str)
                    
                    # Xác định mức lãi suất áp dụng
                    if actual_months < acc['term_months']:
                        applied_rate = 0.5
                        print("=> Rút trước hạn. Áp dụng lãi suất không kỳ hạn: 0.5%/năm")
                    else:
                        applied_rate = acc['interest_rate']
                        print(f"=> Đủ kỳ hạn. Áp dụng mức lãi suất ban đầu: {applied_rate}%/năm")
                        
                    tien_lai_thuc = acc['balance'] * (applied_rate / 100) * (actual_months / 12)
                    tong_tien_thuc = acc['balance'] + tien_lai_thuc
                    
                    print(f"Tiền lãi thực nhận: {int(tien_lai_thuc):,} VNĐ")
                    print(f"Tổng tiền thực nhận: {int(tong_tien_thuc):,} VNĐ")
                    break
                    
            if not is_found:
                print("Không tìm thấy mã sổ tiết kiệm!")
                
        case 7:
            print("Đã thoát chương trình quản lý TechBank. Tạm biệt!")
            break