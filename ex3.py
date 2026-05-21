# input: nhập room , số hàng, số ghế
# output: sơ đồ được in hình ngôi sao

# Đề xuất giải pháp: sử dụng for để duyệt từng phòng học, dùng if để kiểm tra điều kiện, continue để bỏ qua, break để
#     thoát khỏi chương trinhg
# Dùng vòng lặp lồng nhau để in sơ đồ ghế:
#     vòng ngoài => hàng ghế
#     vòng trong => ghế trong hàng


room = int(input("Số lượng phòng cần kiểm tra: "))

if room <= 0:
    print("Số lượng phòng học không hợp lệ")
else:
    for i in range(1, room + 1):
        row = int(input("\nNhập số hàng ghế: "))
        number_seat = int(input("Nhập số ghế mỗi hàng: "))
        if(row <= 0 or number_seat <= 0):
            print("Dữ liệu phòng học không hợp lệ. Bỏ qua phòng này")
            continue
        elif(row > 10 or number_seat > 10):
            print("Phòng quá lớn. Dừng nhập dữ liệu")
            break
        else:
            for j in range(row):
                print()
                for k in range(number_seat):
                    print("*", end = " ")


