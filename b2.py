print("- HỆ THỐNG GỬI EMAIL THƯỜNG TẾT --")
for employee_number in range(1, 4):
    print("--- Đang xử lý nhân viên số ", employee_number, "---")
    working_days = int(input("Nhập số ngày công trong tháng: "))
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghi cả tháng. Không xét duyệt thường.")
    else:
        bonus_amount = working_days * 200000
        print("-> Đã gửi Email: Chúc mừng nhận dược", bonus_amount, "VNĐ tiền thường!")
        print("-------------------------------------------\n")
print("Đã hoàn tất quá trình duyệt thường cho 3 nhân viên!")

"""
* Phân tích lỗi: 
    - Khi nhập ngày công = 0 thì sẽ thực thi dùng lệnh if để kiểm tra xem có = 0 hay không
    - Nếu bằng 0 thì in ra cảnh báo và dòng lệnh else sẽ bị bỏ qua còn không thì sẽ thực thi lệnh else
* Giải thích tại sao hệ thống vẫn tiếp tục chạy xuống phần tính thưởng và gửi email dù đã vào nhánh cảnh báo.
- Vì code của lập trình viên cũ không có dòng lệnh else nên kiểm tra ngày công xong đoạn code logic bên dưới vẫn được thực thi  
"""