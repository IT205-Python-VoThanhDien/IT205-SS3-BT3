print("=== HỆ THỐNG KIOSK NHẬP LIỆU NHÂN SỰ SỐ ===")
print("Bắt đầu quy trình onboarding cho 3 nhân sự mới...\n")

for i in range(1, 4):
    print(f"--- Nhập thông tin cho nhân sự thứ {i}/3 ---")
    
    employee_id = input("Nhập Mã nhân viên (VD: NV001): ")
    full_name = input("Nhập Họ và tên nhân viên: ")
    department = input("Nhập Phòng ban công tác: ")
    
    if employee_id.strip() == "" or full_name.strip() == "":
        print("\n[!] CẢNH BÁO ĐỎ: LỖI NHẬP LIỆU!")
        print("Mã nhân viên và Họ tên không được để trống hoặc chỉ chứa khoảng trắng.")
        print("-> Đã hủy khởi tạo hồ sơ cho nhân sự này.\n")
    else:
        print("\n" + "="*40)
        print("       PHIẾU HỒ SƠ NHÂN SỰ ĐIỆN TỬ")
        print("="*40)
        print(f"Mã nhân viên : {employee_id.strip().upper()}") # In hoa mã nhân viên cho đẹp
        print(f"Họ và tên    : {full_name.strip().title()}")  # In hoa chữ cái đầu của tên
        print(f"Phòng ban    : {department.strip().title() if department.strip() != '' else 'Chưa cập nhật'}")
        print("="*40 + "\n")
        
print("=== ĐÃ HOÀN TẤT QUY TRÌNH ONBOARDING ===")