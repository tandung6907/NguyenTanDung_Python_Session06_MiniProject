def main():
    laptop_stock = 0
    phone_stock = 0
    tablet_stock = 0
    
    while True:
        print("\n=== MENU QUẢN LÝ KHO HÀNG ===")
        print("1. Xem báo cáo tồn kho")
        print("2. Nhập kho")
        print("3. Xuất kho")
        print("4. Cảnh báo hàng tồn kho thấp")
        print("0. Thoát chương trình")
        
        try:
            choice = int(input("Lựa chọn của bạn: "))
            if choice == 1:
                print(f"\nTồn kho hiện tại:")
                print(f"Laptop: {laptop_stock} {'*' * laptop_stock}")
                print(f"Điện thoại: {phone_stock} {'*' * phone_stock}")
                print(f"Máy tính bảng: {tablet_stock} {'*' * tablet_stock}")
            
            elif choice == 2:
                item_choice = int(input("Bạn muốn nhập hàng nào? (1-Laptop, 2-Phone, 3-Tablet): "))
                if item_choice in [1, 2, 3]:
                    while True:
                        try:
                            quantity = int(input("Nhập số lượng cần thêm: "))
                            if quantity < 0:
                                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                            else:
                                if item_choice == 1:
                                    laptop_stock += quantity
                                elif item_choice == 2:
                                    phone_stock += quantity
                                elif item_choice == 3:
                                    tablet_stock += quantity
                                break
                        except ValueError:
                            print("Vui lòng nhập đúng định dạng số.")
                else:
                    print("Lựa chọn không hợp lệ, vui lòng chọn lại.")
            
            elif choice == 3:
                item_choice = int(input("Bạn muốn xuất hàng nào? (1-Laptop, 2-Phone, 3-Tablet): "))
                if item_choice in [1, 2, 3]:
                    while True:
                        try:
                            quantity = int(input("Nhập số lượng cần xuất: "))
                            if quantity < 0:
                                print("Số lượng không hợp lệ, vui lòng nhập lại!")
                            else:
                                if item_choice == 1:
                                    if quantity > laptop_stock:
                                        print("Không đủ hàng")
                                    else:
                                        laptop_stock -= quantity
                                elif item_choice == 2:
                                    if quantity > phone_stock:
                                        print("Không đủ hàng")
                                    else:
                                        phone_stock -= quantity
                                elif item_choice == 3:
                                    if quantity > tablet_stock:
                                        print("Không đủ hàng")
                                    else:
                                        tablet_stock -= quantity
                                break
                        except ValueError:
                            print("Vui lòng nhập đúng định dạng số.")
                else:
                    print("Lựa chọn không hợp lệ, vui lòng chọn lại.")
            elif choice == 4:
                if laptop_stock < 10:
                    print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop_stock} sản phẩm)")
                if phone_stock < 10:
                    print(f"[CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn {phone_stock} sản phẩm)")
                if tablet_stock < 10:
                    print(f"[CẢNH BÁO] Mặt hàng Máy tính bảng sắp hết (Chỉ còn {tablet_stock} sản phẩm)")
            elif choice == 0:
                print("Thoát chương trình. Hẹn gặp lại!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại.")
        except ValueError:
            print("Vui lòng nhập đúng định dạng số.")

if __name__ == "__main__":
    main()