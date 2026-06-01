cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    print("===================================================")
    print("           SHOPEE CART MANAGEMENT SYSTEM           ")
    print("===================================================")
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền          ")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng           ")
    print("3. Cập nhật số lượng của một sản phẩm              ")
    print("4. Xóa sản phẩm khỏi giỏ hàng                      ")
    print("5. Thoát chương trình                              ")
    print("===================================================")
    choice = int(input("Mời bạn chọn chức năng (1-5): "))
    
    if choice == 1:
        total_price = 0
        final_count_cart = 0
        final_total_price = 0
        print("--- CHI TIẾT GIỎ HÀNG ---")
        print("STT | Mã SP | Tên Sản Phẩm | SL | Đơn Giá | Thành Tiền")
        print("======================================================")
        for i, p in enumerate(cart_items, start=1):
            p_id = p["id"]
            p_name = p["name"]
            p_quantity = p["number"]
            p_price = p["price"]
            total_price = p_price * p_quantity
            final_count_cart += p_quantity
            final_total_price += total_price
            print(f"{i} | {p_id} | {p_name} | {p_quantity} | {p_price} | {total_price}")
        print("======================================================")
        print("Tổng số lượng sản phẩm trong giỏ: ",final_count_cart)
        print(f"TỔNG TIỀN THANH TOÁN: {final_total_price:,}Đ")
    elif choice == 2:
        try_find_items_id = input("Nhập id sản phẩm bạn muốn thêm: ").strip().upper()
        if len(try_find_items_id) == 0:
            print("Id sản phẩm đang để rỗng. Không thể thêm sản phẩm.")
        else:
            is_found = False
            for i in cart_items:
                if try_find_items_id == i["id"]:
                    is_found = True
                    new_quantity = input("Nhập số lượng bạn muốn thêm: ")
                    if new_quantity.isdigit() and int(new_quantity) > 0:
                        i["number"] += int(new_quantity) 
                        print(f"Đã cập nhật số lượng cho sản phẩm {try_find_items_id}.")
                    else:
                        print("Lỗi: Số lượng nhập vào phải là số nguyên lớn hơn 0.")
                    break
            if is_found == False: 
                new_item_name = input("Nhập tên sản phẩm mới: ").strip()
                new_item_price = input("Nhập giá tiền sản phẩm: ")
                new_item_quantity = input("Nhập số lượng sản phẩm: ")
                
                if new_item_price.isdigit() and new_item_quantity.isdigit():
                    price = int(new_item_price)
                    quantity = int(new_item_quantity)
                    new_item = {
                        "id": try_find_items_id,
                        "name": new_item_name,
                        "price": price,
                        "number": quantity
                    }
                    cart_items.append(new_item)
                else:
                    print("Lỗi: Giá tiền và số lượng phải là số nguyên hợp lệ.")
    elif choice == 3:
        try_find_items_id = input("Nhập id sản phẩm bạn muốn cập nhập: ").strip().upper()
        if len(try_find_items_id) == 0:
            print("Id sản phẩm đang để rỗng. Không thể cập nhập sản phẩm.")
        else:
            is_found = False
            for i in cart_items:
                if try_find_items_id == i["id"]:
                    is_found = True
                    new_item_quantity = input("Nhập số lượng mới cho sản phẩm: ")
                    if new_item_quantity.isdigit():
                        new_item_quantity = int(new_item_quantity)
                        if new_item_quantity >= 0:
                            i["number"] = new_item_quantity
                        else:
                            print("Số lượng không được để số âm")
                    else:
                        print("Số lượng nhập vào không phải là số nguyên")
                        break
            if is_found == False:
                print("Không tìm thấy mã sản phẩm trong giỏ hàng. Mã sản phẩm không tồn tại.")
    elif choice == 4:
        try_find_items_id = input("Nhập id sản phẩm bạn muốn xóa: ").strip().upper()
        if len(try_find_items_id) == 0:
            print("Id tìm sản phẩm đang để rỗng. Không thể tìm sản phẩm.")
        else:
            is_found = False
            for i in cart_items:
                if try_find_items_id == i["id"]:
                    is_found = True
                    cart_items.remove(i)
                    break
            if is_found == False:
                print("Không tìm thấy mã sản phẩm trong giỏ hàng. Mã sản phẩm không tồn tại.")
    elif choice == 5:
        print("Thoát chương trình.")
        break
    else:
        print("Chức năng nhập không đúng. Vui lòng nhập lại.")