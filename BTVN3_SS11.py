product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]
while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    print("==========================================")
    
    menu_choice = int(input("Nhập lựa chọn của bạn (1-5): ").strip())

    match menu_choice:
        case 1:
            print("\n--- Danh sách sản phẩm hiện tại ---")
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                for index, product in enumerate(product_list, start=1):
                    print(f"{index}. Mã SP: {product['product_id']} | "
                          f"Tên: {product['product_name']} | "
                          f"Giá: {product['price']} | "
                          f"Số lượng: {product['quantity']}")


        case 2:
            print("\n--- TIẾN TRÌNH THÊM SẢN PHẨM MỚI ---")
            raw_id = input("Nhập mã sản phẩm: ")
            
            product_id = raw_id.strip().upper()
            
            if product_id == "":
                print("[Lỗi] Mã sản phẩm không được để trống!")
                continue
                
            is_duplicated = False
            for product in product_list:
                if product["product_id"] == product_id:
                    is_duplicated = True
                    break
            
            if is_duplicated:
                print(f"[Lỗi] Thao tác thất bại: Mã sản phẩm '{product_id}' bị trùng!")
                continue
                
            product_name = input("Nhập tên sản phẩm: ").strip()
            raw_price = input("Nhập giá sản phẩm: ").strip()
            raw_quantity = input("Nhập số lượng sản phẩm: ").strip()
            
            if not (raw_price.isdigit() and raw_quantity.isdigit()):
                print("\n[Lỗi] Giá/Số lượng không hợp lệ! (Phải là ký tự số nguyên dương).")
                continue
                
            price = int(raw_price)
            quantity = int(raw_quantity)
            
            if price <= 0 or quantity <= 0:
                print("\n[Lỗi] Giá/Số lượng không hợp lệ! (Giá trị phải lớn hơn 0).")
                continue
                
            new_product = {
                "product_id": product_id,
                "product_name": product_name,
                "price": price,
                "quantity": quantity
            }
            product_list.append(new_product)
            print("=> Hệ thống ghi nhận: Thêm sản phẩm thành công!")

        case 3:
            print("\n--- TIẾN TRÌNH CẬP NHẬT THÔNG TIN SẢN PHẨM ---")
            raw_id = input("Nhập mã sản phẩm cần cập nhật: ")
            product_id = raw_id.strip().upper()  
            
            is_found = False
            for product in product_list:
                if product["product_id"] == product_id:
                    is_found = True
                    print(f"-> Tìm thấy sản phẩm: {product['product_name']} (Giá cũ: {product['price']} | SL cũ: {product['quantity']})")
                    
                    new_name = input("Nhập tên sản phẩm mới: ").strip()
                    raw_price = input("Nhập giá sản phẩm mới: ").strip()
                    raw_quantity = input("Nhập số lượng tồn kho mới: ").strip()
                    
                    if not (raw_price.isdigit() and raw_quantity.isdigit()):
                        print("\n[Lỗi] Giá/Số lượng không hợp lệ! Không thể cập nhật.")
                        break
                        
                    price = int(raw_price)
                    quantity = int(raw_quantity)
                    
                    if price <= 0 or quantity <= 0:
                        print("\n[Lỗi] Giá/Số lượng không hợp lệ! Giá trị phải lớn hơn 0.")
                        break
                        
                    product["product_name"] = new_name
                    product["price"] = price
                    product["quantity"] = quantity
                    print(f"=> Hệ thống ghi nhận: Cập nhật thành công thông tin mã sản phẩm '{product_id}'!")
                    break
                    
            if not is_found:
                print("\n[Lỗi] Không tìm thấy mã sản phẩm cần cập nhật!")

        case 4:
            print("\n--- TIẾN TRÌNH XÓA SẢN PHẨM ---")
            raw_id = input("Nhập mã sản phẩm cần xóa: ")
            product_id = raw_id.strip().upper()  
            
            is_deleted = False
            for index in range(len(product_list)):
                if product_list[index]["product_id"] == product_id:
                    removed_product = product_list.pop(index)
                    print(f"=> Hệ thống ghi nhận: Đã xóa thành công sản phẩm '{removed_product['product_name']}' ({product_id}) khỏi hệ thống.")
                    is_deleted = True
                    break
                    
            if not is_deleted:
                print("\n[Lỗi] Không tìm thấy mã sản phẩm cần xoá!")

        case 5:
            print("\nThoát chương trình. Hệ thống Yody xin tạm biệt!")
            break
        case _:
            print("\n[Lỗi] Lựa chọn không hợp lệ, vui lòng nhập lại!")
            continue