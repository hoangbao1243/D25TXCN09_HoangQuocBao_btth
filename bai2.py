players = [
  {
            "ma_ct": "CR7",
            "ten_ct": "Ronaldo",
            "so_tran": 20,
            "ban_thang": 15,
            "kien_tao": 5,
            "diem_thanh_tich": 0,
            "danh_hieu": ""

}
]


def danh_hieu(diem):
    if diem > 40:
        return "Vang"
    elif diem > 20:
        return "Bac"
    else:
        return "Dong"


while True:
    print("""
                    1. Hiển thị danh sách
                    2. Thêm cầu thủ
                    3. Cập nhật cầu thủ
                    4. Xóa cầu thủ
                    5. Tìm kiếm cầu thủ
                    6. Sắp xếp
                    7. Thống kê danh hiệu
                    8. Thống kê số lượng theo danh hiệu
                    9. Nhiều danh hiệu nhất / ít danh hiệu nhất
                    10. Thoát
""")

    choice = input("Chọn: ")

    if choice == "1":
        for p in players:
            print(p)

    elif choice == "2":
        ma = input("Mã cầu thủ: ")

        check = False
        for p in players:
            if p["ma_ct"] == ma:
                check = True

        if check:
            print("Mã đã tồn tại")
            continue

        ten = input("Tên cầu thủ: ")
        so_tran = int(input("Số trận: "))
        ban_thang = int(input("Bàn thắng: "))
        kien_tao = int(input("Kiến tạo: "))

        diem = ban_thang * 2 + kien_tao

        players.append({
            "ma_ct": ma,
            "ten_ct": ten,
            "so_tran": so_tran,
            "ban_thang": ban_thang,
            "kien_tao": kien_tao,
            "diem_thanh_tich": diem,
            "danh_hieu": danh_hieu(diem)
        })

        print("Thêm thành công")

    elif choice == "3":
        ma = input("Nhập mã cầu thủ: ")

        for p in players:
            if p["ma_ct"] == ma:

                p["ban_thang"] = int(input("Bàn thắng mới: "))
                p["kien_tao"] = int(input("Kiến tạo mới: "))

                p["diem_thanh_tich"] = (
                    p["ban_thang"] * 2 + p["kien_tao"]
                )

                p["danh_hieu"] = danh_hieu(
                    p["diem_thanh_tich"]
                )

                print("Đã cập nhật")
                break

    elif choice == "4":
        ma = input("Nhập mã cầu thủ: ")

        for p in players:
            if p["ma_ct"] == ma:

                xac_nhan = input("Bạn có chắc muốn xóa? (y/n): ")

                if xac_nhan.lower() == "y":
                    players.remove(p)
                    print("Đã xóa")

                break

    elif choice == "5":
        key = input("Nhập tên hoặc mã: ").lower()

        for p in players:
            if key in p["ten_ct"].lower() or key == p["ma_ct"].lower():
                print(p)

    elif choice == "6":
        print("1. Điểm thành tích giảm dần")
        print("2. Bàn thắng giảm dần")

        chon = input("Chọn: ")

        if chon == "1":
            players.sort(
                key=lambda x: x["diem_thanh_tich"],
                reverse=True
            )
        else:
            players.sort(
                key=lambda x: x["ban_thang"],
                reverse=True
            )

        for p in players:
            print(p)

    elif choice == "7":
        vang = 0
        bac = 0
        dong = 0

        for p in players:
            if p["danh_hieu"] == "Vang":
                vang += 1
            elif p["danh_hieu"] == "Bac":
                bac += 1
            else:
                dong += 1

        print("Vàng:", vang)
        print("Bạc:", bac)
        print("Đồng:", dong)

    elif choice == "8":
        vang = bac = dong = 0

        for p in players:
            if p["danh_hieu"] == "Vang":
                vang += 1
            elif p["danh_hieu"] == "Bac":
                bac += 1
            else:
                dong += 1

        print({
            "Vang": vang,
            "Bac": bac,
            "Dong": dong
        })

    elif choice == "9":

        if len(players) > 0:

            max_diem = max(
                p["diem_thanh_tich"]
                for p in players
            )

            min_diem = min(
                p["diem_thanh_tich"]
                for p in players
            )

            print("Cầu thủ thành tích cao nhất")

            for p in players:
                if p["diem_thanh_tich"] == max_diem:
                    print(p)

            print("Cầu thủ thành tích thấp nhất")

            for p in players:
                if p["diem_thanh_tich"] == min_diem:
                    print(p)

    elif choice == "10":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ")