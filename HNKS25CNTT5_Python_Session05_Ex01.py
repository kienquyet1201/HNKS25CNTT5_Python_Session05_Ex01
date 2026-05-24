branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3
revenues = {} # Sử dụng từ điển để lưu doanh thu theo cặp (tháng, chi nhánh)

# Nhập dữ liệu
for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        value = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))
        revenues[(month, branch)] = value # Lưu vào từ điển

# In dữ liệu
for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        # Lấy giá trị tương ứng từ revenues
        current_revenue = revenues[(month, branch)]
        print(f"Chi nhánh {branch}, tháng {month}: {current_revenue} triệu đồng")
