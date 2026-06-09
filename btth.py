"""
HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI

- Dữ liệu: List of Strings
- Mỗi record: BL001-Nguyen Van A-O+-250-31/12/2026
- Mỗi chức năng tách thành function riêng
"""

blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",  # dữ liệu lỗi cố tình
    "BL003-Le Van C-AB+-250-20/10/2026"
]


# ================= HELPERS =================

def normalize_id(blood_id):
    return blood_id.strip().upper()


def normalize_name(name):
    return " ".join(name.strip().replace("-", " ").split()).title()


def normalize_group(group):
    return group.strip().upper()


def find_index(inventory, blood_id):
    blood_id = normalize_id(blood_id)
    for i, record in enumerate(inventory):
        if record.split("-")[0].upper() == blood_id:
            return i
    return -1


# ================= FIX CORE BUG =================

def safe_parse(record):
    parts = record.split("-")

    # chống lỗi thiếu field hoặc lệch do "--"
    if len(parts) != 5:
        return None

    if parts[3].strip() == "":
        return None

    return parts


def get_total_volume(inventory):
    total = 0

    for record in inventory:
        parts = safe_parse(record)
        if not parts:
            continue

        total += int(parts[3])

    return total


# ================= DISPLAY =================

def display_inventory(inventory):
    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    print("\n--- DANH SÁCH KHO MÁU ---")

    for i, record in enumerate(inventory, 1):
        parts = safe_parse(record)
        if not parts:
            continue

        print(f"{i}. [{parts[0]}] {parts[1]} | Nhóm: {parts[2]} | {parts[3]}ml | HSD: {parts[4]}")

    print(f"\nTổng thể tích máu trong kho: {get_total_volume(inventory)} ml")


# ================= ADD =================

def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")

    blood_id = input("Nhập mã túi máu mới: ").strip()
    if not blood_id:
        print("Lỗi: Mã túi máu không được để trống!")
        return

    blood_id = normalize_id(blood_id)

    if find_index(inventory, blood_id) != -1:
        print(f"Lỗi: Mã túi máu {blood_id} đã tồn tại!")
        return

    name = input("Nhập tên người hiến: ").strip()
    if not name:
        print("Lỗi: Tên người hiến không được để trống!")
        return

    group = normalize_group(input("Nhập nhóm máu: "))

    try:
        volume = int(input("Nhập thể tích (ml): "))
        if volume <= 0:
            print("Lỗi: Thể tích phải > 0!")
            return
    except:
        print("Lỗi: Thể tích phải là số!")
        return

    expiry = input("Nhập ngày hết hạn: ").strip()

    record = f"{blood_id}-{normalize_name(name)}-{group}-{volume}-{expiry}"
    inventory.append(record)

    print("\nThành công!")
    print("Lưu:", record)


# ================= UPDATE =================

def update_expiry(inventory):
    print("\n--- GIA HẠN ---")

    blood_id = input("Nhập mã túi máu: ").strip()
    if not blood_id:
        print("Lỗi: Không được rỗng!")
        return

    idx = find_index(inventory, blood_id)

    if idx == -1:
        print("Không tìm thấy!")
        return

    new_date = input("Nhập ngày mới: ").strip()

    parts = inventory[idx].split("-")
    parts[4] = new_date
    inventory[idx] = "-".join(parts)

    print("Cập nhật thành công!")


# ================= REMOVE =================

def remove_blood_bag(inventory):
    print("\n--- XUẤT KHO ---")

    blood_id = input("Nhập mã túi máu: ").strip()
    if not blood_id:
        print("Lỗi: Không được rỗng!")
        return

    idx = find_index(inventory, blood_id)

    if idx == -1:
        print("Không tìm thấy!")
        return

    removed = inventory.pop(idx)
    print("Đã xóa:", removed.split("-")[0])


# ================= MAIN =================

def main():
    while True:
        print("""
=== KHO MÁU RIKKEI ===
1. Xem kho
2. Thêm túi máu
3. Gia hạn
4. Xuất kho
5. Thoát
""")

        choice = input("Chọn: ").strip()

        if choice == "1":
            display_inventory(blood_inventory)
        elif choice == "2":
            add_blood_bag(blood_inventory)
        elif choice == "3":
            update_expiry(blood_inventory)
        elif choice == "4":
            remove_blood_bag(blood_inventory)
        elif choice == "5":
            print("Tạm biệt.")
            break
        else:
            print("Sai lựa chọn!")


main()