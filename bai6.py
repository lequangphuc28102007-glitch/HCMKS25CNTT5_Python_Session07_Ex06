raw_batch = (
    " LAP-VN-23-001 ; mou-us-24-012 ; "
    "KEY-vn-23-abc ; lap-JP-22-045 ; "
    "MOn-vn-24-099 "
)

def get_product_list():
    return raw_batch.split(";")

while True:

    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if not choice.isdigit():
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 4:
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")
        continue

    if choice == 1:
        print("\n===== DỮ LIỆU GỐC =====")
        print(raw_batch)

    elif choice == 2:

        print("\n================ BÁO CÁO KIỂM KÊ ================")

        print(
            f"{'MÃ SP':<10}"
            f"{'XUẤT XỨ':<12}"
            f"{'NĂM SX':<10}"
            f"{'SERIAL':<10}"
            f"{'TRẠNG THÁI'}"
        )

        products = get_product_list()

        total_products = 0
        valid_products = 0

        for product in products:

            product = product.strip().upper()

            if product == "":
                continue

            total_products += 1

            parts = product.split("-")

            if len(parts) != 4:
                continue

            product_code = parts[0]
            country = parts[1]
            year = "20" + parts[2]
            serial = parts[3]

            if serial.isdigit():
                status = "Pass"
                valid_products += 1
            else:
                status = "Lỗi Serial - Reject"

            # In báo cáo
            print(
                f"{product_code:<10}"
                f"{country:<12}"
                f"{year:<10}"
                f"{serial:<10}"
                f"{status}"
            )

        # Tổng kết
        print("\n===== TỔNG KẾT =====")
        print(
            f"Đã giải mã thành công "
            f"{valid_products} sản phẩm hợp lệ / "
            f"Tổng số {total_products} sản phẩm."
        )

    elif choice == 3:

        search_serial = input(
            "Nhập 2 số cuối Serial cần tìm: "
        ).strip()

        products = get_product_list()

        found = False

        for product in products:

            product = product.strip().upper()

            if product == "":
                continue

            parts = product.split("-")

            if len(parts) != 4:
                continue

            product_code = parts[0]
            country = parts[1]
            year = "20" + parts[2]
            serial = parts[3]

            if serial[-2:] == search_serial:

                if serial.isdigit():
                    status = "Pass"
                else:
                    status = "Lỗi Serial - Reject"

                print("\n===== ĐÃ TÌM THẤY SẢN PHẨM =====")

                print(f"Mã SP: {product_code}")
                print(f"Xuất xứ: {country}")
                print(f"Năm SX: {year}")
                print(f"Serial: {serial}")
                print(f"Trạng thái: {status}")

                found = True

        if not found:
            print("Không tìm thấy sản phẩm phù hợp")

    elif choice == 4:
        print("Đóng ca kiểm kho. Chào tạm biệt!")
        break