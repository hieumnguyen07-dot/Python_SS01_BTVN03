print("    HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ĐIỆN TỬ    ")

ho_ten = input("1. Nhập Họ và tên bệnh nhân : ").strip()
ma_ba = input("2. Nhập Mã bệnh án (Mã BA)   : ").strip()
khoa_phong = input("3. Nhập Khoa/Phòng chỉ định : ").strip()

print("\n" + "-"*50)

print("    PHIẾU KHÁM BỆNH ĐIỆN TỬ XÁC NHẬN    ")
print("-"*50)

print(f"Bệnh nhân: {ho_ten} - Mã BA: {ma_ba} - Chuyển tới: {khoa_phong}")

print("Hệ thống: Khởi tạo phiếu thành công! Đã đồng bộ dữ liệu.")