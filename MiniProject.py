# Khoi tao bien dem
qty_laptop = 0
qty_phone = 0
qty_tablet = 0
choice = ""
# Tao menu
while True:
    print("\n" + "="*30)
    print("   HỆ THỐNG QUẢN LÝ KHO HÀNG   ")
    print("="*30)
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    print("="*30)
    choice =input("Vui long chon chuc nang tu(0-4): ")

    if choice == '5':
            print("\nCảm ơn bạn đã sử dụng hệ thống! Tạm biệt.")
            break
    elif choice == '1':
            print("\n--- BÁO CÁO TỒN KHO (BIỂU ĐỒ TRỰC QUAN) ---")
            # Hien thi bieu do cho laptop
            print(f"1. Laptop ({qty_laptop}): ", end="")
            for i in range(qty_laptop):
                print("*", end="")
            print()
            # Hien thi bieu do cho phone
            print(f"2. Điện thoại ({qty_phone}): ", end="")
            for i in range(qty_phone):
                print("*", end="")
            print()
            # Hien thi bieu do cho tablet
            print(f"3. Máy tính bảng ({qty_tablet}): ", end="")
            for i in range(qty_tablet):
                print("*", end="")
            print()
    elif choice == '2':
        print("\n--- NGHIỆP VỤ NHẬP KHO ---")
        print("1. Laptop\n2. Điện thoại (Phone)\n3. Máy tính bảng (Tablet)")
        item_choice = input("Chọn mặt hàng muốn nhập (1-3): ")
        
        if item_choice in ["1", "2", "3"]:
            # Kiem tra validate du lieu am
            while True:
                qty_input = int(input("Nhập số lượng cần thêm vào kho: "))
                if qty_input >= 0:
                    break 
                else:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
            # Thuc hien cong khi them vao kho
            if item_choice == "1":
                qty_laptop += qty_input
                print(f"Đã nhập thành công {qty_input} Laptop vào kho.")
            elif item_choice == "2":
                qty_phone += qty_input
                print(f"Đã nhập thành công {qty_input} Điện thoại vào kho.")
            elif item_choice == "3":
                qty_tablet += qty_input
                print(f"Đã nhập thành công {qty_input} Máy tính bảng vào kho.")
        else:
            print("Mặt hàng chọn không hợp lệ! Hủy giao dịch nhập kho.")

    # Chuc nang xuat kho
    elif choice == '3':
        print("\n--- NGHIỆP VỤ XUẤT KHO ---")
        print("1. Laptop\n2. Điện thoại (Phone)\n3. Máy tính bảng (Tablet)")
        item_choice = input("Chọn mặt hàng muốn xuất (1-3): ")
        
        if item_choice in ["1", "2", "3"]:
        #    Valiedate kiem tra du lieu am
            while True:
                qty_output = int(input("Nhập số lượng cần xuất kho: "))
                if qty_output >= 0:
                    break
                else:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
            
        #  Kiem tra du lieu vao ton kho neu ko du ko xuat hang
            if item_choice == "1":
                if qty_output <= qty_laptop:
                    qty_laptop -= qty_output
                    print(f"Xuất kho thành công {qty_output} Laptop.")
                else:
                    print("Không đủ hàng! Hủy giao dịch.")
                    
            elif item_choice == "2":
                if qty_output <= qty_phone:
                    qty_phone -= qty_output
                    print(f"Xuất kho thành công {qty_output} Điện thoại.")
                else:
                    print("Không đủ hàng! Hủy giao dịch.")
                    
            elif item_choice == "3":
                if qty_output <= qty_tablet:
                    qty_tablet -= qty_output
                    print(f"Xuất kho thành công {qty_output} Máy tính bảng.")
                else:
                    print("Không đủ hàng! Hủy giao dịch.")
        else:
            print("Mặt hàng chọn không hợp lệ! Hủy giao dịch xuất kho.")
    elif choice == '4':
        print("\n--- HỆ THỐNG KIỂM TRA & CẢNH BÁO TỒN KHO ---")
        has_warning = False 

        if qty_laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {qty_laptop} sản phẩm).")
            has_warning = True
            
        if qty_phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn {qty_phone} sản phẩm).")
            has_warning = True
            
        if qty_tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Máy tính bảng sắp hết (Chỉ còn {qty_tablet} sản phẩm).")
            has_warning = True
            
        if not has_warning:
            print("Tất cả các mặt hàng đều an toàn (Tồn kho >= 10).")
    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 0 đến 4.")