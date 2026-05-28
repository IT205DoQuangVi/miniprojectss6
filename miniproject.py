laptop_stock = 0
phone_stock = 0
tablet_stock = 0

while True:

    print("\n========== MENU ==========")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":

        print("\n===== BÁO CÁO TỒN KHO =====")

        print(f"Laptop ({laptop_stock}): ", end="")
        for i in range(laptop_stock):
            print("*", end="")
        print()

        print(f"Phone ({phone_stock}): ", end="")
        for i in range(phone_stock):
            print("*", end="")
        print()

        print(f"Tablet ({tablet_stock}): ", end="")
        for i in range(tablet_stock):
            print("*", end="")
        print()

    elif choice == "2":

        print("\n1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = input("Chọn mặt hàng cần nhập: ")

        quantity = int(input("Nhập số lượng cần thêm: "))

        while quantity < 0:

            print("Số lượng không hợp lệ, vui lòng nhập lại!")

            quantity = int(
                input("Nhập lại số lượng: ")
            )

        if product == "1":

            laptop_stock += quantity
            print("Nhập kho Laptop thành công")

        elif product == "2":

            phone_stock += quantity
            print("Nhập kho Phone thành công")

        elif product == "3":

            tablet_stock += quantity
            print("Nhập kho Tablet thành công")

        else:

            print("Mặt hàng không hợp lệ")

    elif choice == "3":

        print("\n1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = input("Chọn mặt hàng cần xuất: ")

        quantity = int(input("Nhập số lượng cần xuất: "))

        while quantity < 0:

            print("Số lượng không hợp lệ, vui lòng nhập lại!")

            quantity = int(
                input("Nhập lại số lượng: ")
            )

        if product == "1":

            if quantity > laptop_stock:

                print("Không đủ hàng")

            else:

                laptop_stock -= quantity
                print("Xuất kho Laptop thành công")

        elif product == "2":

            if quantity > phone_stock:

                print("Không đủ hàng")

            else:

                phone_stock -= quantity
                print("Xuất kho Phone thành công")

        elif product == "3":

            if quantity > tablet_stock:

                print("Không đủ hàng")

            else:

                tablet_stock -= quantity
                print("Xuất kho Tablet thành công")

        else:

            print("Mặt hàng không hợp lệ")

    elif choice == "4":

        print("\n===== CẢNH BÁO TỒN KHO =====")

        if laptop_stock < 10:
            print(
                f"[CẢNH BÁO] Laptop sắp hết "
                f"(Chỉ còn {laptop_stock} sản phẩm)"
            )

        if phone_stock < 10:
            print(
                f"[CẢNH BÁO] Phone sắp hết "
                f"(Chỉ còn {phone_stock} sản phẩm)"
            )

        if tablet_stock < 10:
            print(
                f"[CẢNH BÁO] Tablet sắp hết "
                f"(Chỉ còn {tablet_stock} sản phẩm)"
            )

    elif choice == "5":

        print("Thoát chương trình")
        break

    else:

        print("Lựa chọn không hợp lệ")