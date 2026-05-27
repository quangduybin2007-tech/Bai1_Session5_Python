# ==========================================
# QUẢN LÝ DOANH THU CHI NHÁNH
# ==========================================

branch_count = 3
month_count = 3

# Danh sách lưu doanh thu
revenue_data = []

# ==========================================
# NHẬP DỮ LIỆU
# ==========================================

for branch in range(branch_count):

    monthly_revenue = []

    print(f"\n===== Nhập doanh thu Chi nhánh {branch + 1} =====")

    for month in range(month_count):

        revenue = int(input(
            f"Nhập doanh thu tháng {month + 1} (triệu đồng): "
        ))

        monthly_revenue.append(revenue)

    revenue_data.append(monthly_revenue)

# ==========================================
# HIỂN THỊ BÁO CÁO
# ==========================================

print("\n")
print("============== BÁO CÁO DOANH THU ==============")

for branch in range(branch_count):

    print(f"\n--- Chi nhánh {branch + 1} ---")

    for month in range(month_count):

        print(
            f"Tháng {month + 1}: "
            f"{revenue_data[branch][month]} triệu đồng"
        )