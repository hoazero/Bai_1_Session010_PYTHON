cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]

choice = 0

while choice != 5:
    choice = input(f'''
{'=' * 60}                    
{' ' * 15}SHOPEE CART MANAGEMENT SYSTEM{' ' * 16}
{'=' * 60}  
1. Xem chi tiêt giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn sô lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
{'=' * 60}  
Mời bạn chọn chức năng (1-5): _''')
    if choice.isdigit() != True:
        print("Lỗi! nhập từ 1-5")
    else:
        choice = int(choice)

        match choice:
            case 1:
                print("── CHI TIẾT GIỎ HÀNG ──")
                print(f"{'STT':<4} | {'Mã SP':<8} | {'Tên Sản Phẩm':<25} | {'SL':<4} | {'Đơn Giá':<15} | {'Thành Tiền'}")
                print("-" * 80)

                tong_sl = 0
                tong_tien = 0

                for i, item in enumerate(cart_items, 1):
                    ma_sp = item[0]
                    ten_sp = item[1]
                    sl = item[2]
                    don_gia = item[3]
                    thanh_tien = sl * don_gia

                    tong_sl += sl
                    tong_tien += thanh_tien

                    print(f'{i:<4} | {ma_sp:<8} | {ten_sp:<25} | {sl:<4} | {don_gia:<15,}đ| {thanh_tien:,}đ')

                print("-" * 80)

                print(f'=> Tổng số lượng sản phẩm trong giỏ: {tong_sl}')
                print(f'TỔNG TIỀN THANH TOÁN {tong_tien}')

            case 2:
                ma_sp = input("Nhập mã sản phẩm: ")
                ten_sp = 'h'
                sl = int(input("Nhập số lượng: "))
                don_gia = 0
                
                if sl <= 0 or don_gia < 0:
                    print("Lỗi! Số lượng phải > 0 và đơn giá không được âm")

                else:
                    tim_thay = False

                    for item in cart_items:

                        if item[0] == ma_sp:
                            item[2] += sl
                            tim_thay = True

                            print("Sản phẩm đã tồn tại")
                            print(f"Đã cộng thêm {sl} sản phẩm")
                            break

                    if tim_thay == False:
                        ten_sp = input("Nhập tên sản phẩm: ")
                        don_gia = int(input("Nhập đơn giá: "))

                        cart_items.append([ma_sp, ten_sp, sl, don_gia])

                        print("Đã thêm sản phẩm mới")
            case 3:
                ma_sp = input("Nhập mã sản phẩm cần cập nhật: ")
                sl_moi = int(input("Nhập số lượng mới: "))

                if sl_moi <= 0:
                    print("Lỗi! Số lượng phải > 0")

                else:
                    tim_thay = False

                    for item in cart_items:

                        if item[0] == ma_sp:
                            item[2] = sl_moi
                            tim_thay = True

                            print("Cập nhật thành công")
                            break

                    if not tim_thay:
                        print("Mã sản phẩm không tồn tại trong giỏ hàng")
            case 4:
                ma_sp = input("Nhập mã sản phẩm cần xóa: ")

                tim_thay = False

                for item in cart_items:

                    if item[0] == ma_sp:
                        cart_items.remove(item)

                        tim_thay = True
                        print("Đã xóa sản phẩm")
                        break

                if not tim_thay:
                    print("Mã sản phẩm không tồn tại trong giỏ hàng")
            case 5:
                print('Thoát chương trình')
            case _:
                print('Lỗi! nhập lại')
        