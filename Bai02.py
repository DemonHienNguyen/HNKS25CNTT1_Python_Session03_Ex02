
"""
    + Luồng thực thi:
        + Khi người dùng nhập số ngày công trong tháng
        = > Mặc dù có cảnh cáo nhưng vẫn thống báo 
        Email cho người dùng
        Sai khi trong vòng for
        khi người dùng nhập ngày công = 0
        nhưng vẫn thông báo email là bạn nhận 0 đồng
        vấn dề 
    sửa lại code: Thêm coninue ở phần check if
"""

LINE = 67 * "-"

print("--- HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ---")

for employee_number in range(1, 4):

    print("--- Đang xử lý nhân viên số", employee_number, "---")
    working_days = int(input("Nhập số ngày công trong tháng: "))

    if(working_days == 0):
        print("CẢNH CÁO:  Nhân viên nghỉ cả tháng, không xét duyệt thưởng.")
        print(LINE)
        continue 
    
    bonus_amount = working_days * 200000

    print("=> Đã gửi Email: Chúc mừng nhận được", f"{bonus_amount:,}".replace(",", "."), "VNĐ tiền thưởng")
    print(LINE)

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên")