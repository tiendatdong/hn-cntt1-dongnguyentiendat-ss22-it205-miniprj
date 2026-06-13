import logging
def show_devices(devices):
    if not devices:
        print("Hệ thống hiện không có thiết bị nào.")
        return
    print(f"{'ID':<10}{'Location':<25}{'Old Index':<15}{'New Index':<15}{'Status':<10}")
    for d in devices:
        print(f"{d['id']:<10}{d['location']:<25}{d['old_index']:<15}{d['new_index']:<15}{d['status']:<10}")
def update_indices(devices):
    device_id = input("Nhập mã thiết bị cần cập nhật: ").strip()
    found = False
    for d in devices:
        if d['id'] == device_id:
            found = True
            while True:
                try:
                    old_index = int(input("Nhập chỉ số cũ: "))
                    new_index = int(input("Nhập chỉ số mới: "))
                    if old_index < 0 or new_index < 0:
                        print("ERR-E02: Chỉ số phải >= 0. Nhập lại.")
                        continue
                    if new_index < old_index:
                        print("ERR-E02: Chỉ số mới không được nhỏ hơn chỉ số cũ. Nhập lại.")
                        continue
                    d['old_index'] = old_index
                    d['new_index'] = new_index
                    print("Cập nhật thành công.")
                    return
                except ValueError:
                    print("ERR-E02: Vui lòng nhập số hợp lệ.")
    if not found:
        print("ERR-E01: Không tìm thấy mã thiết bị.")
def activate_alert(devices):
    device_id = input("Nhập mã thiết bị cần kiểm tra cảnh báo: ").strip()
    for d in devices:
        if d['id'] == device_id:
            consumption = d['new_index'] - d['old_index']
            if d['status'] == "Overload":
                print("ERR-E04: Thiết bị đã ở trạng thái quá tải từ trước.")
                return
            if consumption > 5000:
                d['status'] = "Overload"
                logging.warning(f"Thiết bị {device_id} vượt mức tiêu thụ cho phép!")
                print("Cảnh báo quá tải đã được kích hoạt.")
            else:
                print("Thiết bị chưa vượt ngưỡng quá tải.")
            return
    print("ERR-E01: Không tìm thấy mã thiết bị.")
def calculate_energy_financials(devices):
    total_consumption = sum(d['new_index'] - d['old_index'] for d in devices)
    unit_price = 3000
    discount = 0.03 if total_consumption >= 50000 else 0
    total_cost = total_consumption * unit_price * (1 - discount)
    return (total_consumption, discount * 100, total_cost)

# Hàm main điều phối
def main():
    logging.basicConfig(level=logging.INFO,
                        format="%(asctime)s - %(levelname)s - %(message)s")

    devices = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
    ]

    while True:
        print("\n--- MENU ---")
        print("1. Xem danh sách thiết bị")
        print("2. Cập nhật chỉ số điện")
        print("3. Kích hoạt cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng")
        print("5. Thoát chương trình")

        try:
            choice = int(input("Nhập lựa chọn: "))
        except ValueError:
            print("Lỗi: Vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == 1:
            show_devices(devices)
        elif choice == 2:
            update_indices(devices)
        elif choice == 3:
            activate_alert(devices)
        elif choice == 4:
            total_consumption, discount, total_cost = calculate_energy_financials(devices)
            print(f"Tổng lượng điện tiêu thụ: {total_consumption} kWh")
            print(f"Chiết khấu áp dụng: {discount}%")
            print(f"Tổng tiền điện sau chiết khấu: {total_cost} VND")
        elif choice == 5:
            print("Cảm ơn bạn đã sử dụng hệ thống. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 5.")

if __name__ == "__main__":
    main()
