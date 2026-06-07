# Khởi tạo danh sách cầu thủ mặc định ban đầu trực tiếp trong code (Không dùng file nữa)
players_data = [
    {
        "ma_ct": "CR7",
        "ten_ct": "Ronaldo",
        "so_tran": 20,
        "ban_thang": 15,
        "kien_tao": 5,
        "diem_thanh_tich": 35,
        "danh_hieu": "Bạc",
    }
]


# Tự động tính toán điểm số và danh hiệu
def calculate_player_stats(goals, assists):
    score = (goals * 2) + assists
    if score > 40:
        badge = "Vàng"
    elif score > 20:
        badge = "Bạc"
    else:
        badge = "Đồng"
    return score, badge


# Nhập số nguyên lớn hơn hoặc bằng 0
def get_valid_integer(prompt):
    while True:
        user_input = input(prompt).strip()
        if user_input.isdigit():
            return int(user_input)
        print("Giá trị nhập vào phải là số nguyên lớn hơn hoặc bằng 0!")


# 1. Hiển thị danh sách cầu thủ
def display_all_players(players_list):
    if not players_list:
        print("\nDanh sách cầu thủ trống!")
        return

    print("\n" + "=" * 88)
    print(
        f"| {'Mã CT':<8} | {'Tên Cầu Thủ':<18} | {'Số Trận':<7} | {'Bàn Thắng':<9} | {'Kiến Tạo':<8} | {'Điểm TT':<8} | {'Danh Hiệu':<9} |"
    )
    print("=" * 88)
    for p in players_list:
        print(
            f"| {p['ma_ct']:<8} | {p['ten_ct']:<18} | {p['so_tran']:<7} | {p['ban_thang']:<9} | {p['kien_tao']:<8} | {p['diem_thanh_tich']:<8} | {p['danh_hieu']:<9} |"
        )
    print("=" * 88)


# 2. Thêm mới cầu thủ
def add_new_player(players_list):
    print("\n--- THÊM MỚI CẦU THỦ ---")
    while True:
        player_id = input("Nhập Mã CT: ").strip()
        if player_id == "":
            print("Mã cầu thủ không được để trống!")
            continue

        is_duplicate = False
        for p in players_list:
            if p["ma_ct"] == player_id:
                is_duplicate = True
                break

        if is_duplicate:
            print("Mã cầu thủ đã tồn tại! Vui lòng nhập mã khác.")
        else:
            break

    player_name = input("Nhập Tên cầu thủ: ").strip()
    matches = get_valid_integer("Nhập số trận: ")
    goals = get_valid_integer("Nhập số bàn thắng: ")
    assists = get_valid_integer("Nhập số kiến tạo: ")

    score, badge = calculate_player_stats(goals, assists)

    new_player = {
        "ma_ct": player_id,
        "ten_ct": player_name,
        "so_tran": matches,
        "ban_thang": goals,
        "kien_tao": assists,
        "diem_thanh_tich": score,
        "danh_hieu": badge,
    }

    players_list.append(new_player)
    print(f"Thêm cầu thủ {player_name} thành công!")


# 3. Cập nhật chỉ số
def update_player_stats(players_list):
    print("\n--- CẬP NHẬT CHỈ SỐ ---")
    player_id = input("Nhập Mã CT cần cập nhật: ").strip()
    for p in players_list:
        if p["ma_ct"] == player_id:
            print(f"Tìm thấy cầu thủ: {p['ten_ct']}")
            p["ban_thang"] = get_valid_integer("Nhập số bàn thắng mới: ")
            p["kien_tao"] = get_valid_integer("Nhập số kiến tạo mới: ")

            score, badge = calculate_player_stats(p["ban_thang"], p["kien_tao"])
            p["diem_thanh_tich"] = score
            p["danh_hieu"] = badge
            print("Cập nhật thông tin thành công!")
            return
    print("Không tìm thấy cầu thủ có mã này!")


# 4. Xóa cầu thủ
def delete_player(players_list):
    print("\n--- XÓA CẦU THỦ ---")
    player_id = input("Nhập Mã CT cần xóa: ").strip()
    for p in players_list:
        if p["ma_ct"] == player_id:
            confirm = (
                input(f"Bạn có chắc muốn xóa cầu thủ {p['ten_ct']}? (Y/N): ")
                .strip()
                .lower()
            )
            if confirm == "y":
                players_list.remove(p)
                print("Xóa cầu thủ thành công!")
            else:
                print("Đã hủy thao tác xóa.")
            return
    print("Không tìm thấy cầu thủ có mã này!")


# 5. Tìm kiếm cầu thủ
def search_player(players_list):
    print("\n--- TÌM KIẾM CẦU THỦ ---")
    keyword = input("Nhập Mã CT hoặc Tên cầu thủ cần tìm: ").strip().lower()

    results = []
    for p in players_list:
        if keyword in p["ma_ct"].lower() or keyword in p["ten_ct"].lower():
            results.append(p)

    if results:
        print(f"\nTìm thấy {len(results)} kết quả phù hợp:")
        display_all_players(results)
    else:
        print("Không tìm thấy cầu thủ nào phù hợp.")


# 6. Sắp xếp danh sách (Bubble Sort)
def sort_players(players_list):
    print("\n--- SẮP XẾP DANH SÁCH ---")
    print("1. Sắp xếp theo Điểm thành tích giảm dần")
    print("2. Sắp xếp theo Bàn thắng giảm dần")
    choice = input("Chọn kiểu sắp xếp (1-2): ").strip()

    cloned_list = list(players_list)
    n = len(cloned_list)

    if choice == "1":
        for i in range(n):
            for j in range(0, n - i - 1):
                if (
                    cloned_list[j]["diem_thanh_tich"]
                    < cloned_list[j + 1]["diem_thanh_tich"]
                ):
                    cloned_list[j], cloned_list[j + 1] = (
                        cloned_list[j + 1],
                        cloned_list[j],
                    )
        print("\nDanh sách sau khi sắp xếp theo Điểm thành tích giảm dần:")
        display_all_players(cloned_list)
    elif choice == "2":
        for i in range(n):
            for j in range(0, n - i - 1):
                if cloned_list[j]["ban_thang"] < cloned_list[j + 1]["ban_thang"]:
                    cloned_list[j], cloned_list[j + 1] = (
                        cloned_list[j + 1],
                        cloned_list[j],
                    )
        print("\nDanh sách sau khi sắp xếp theo Bàn thắng giảm dần:")
        display_all_players(cloned_list)
    else:
        print("Lựa chọn không hợp lệ!")


# 7 & 8. Thống kê số lượng cầu thủ theo từng danh hiệu
def count_by_badge(players_list):
    print("\n--- THỐNG KÊ SỐ LƯỢNG THEO DANH HIỆU ---")
    gold_count = 0
    silver_count = 0
    bronze_count = 0

    for p in players_list:
        badge = p.get("danh_hieu", "Đồng")
        if badge == "Vàng":
            gold_count += 1
        elif badge == "Bạc":
            silver_count += 1
        else:
            bronze_count += 1

    print("-" * 35)
    print(f"| {'Danh hiệu':<12} | {'Số lượng cầu thủ':<14} |")
    print("-" * 35)
    print(f"| {'Vàng':<12} | {gold_count:<14} |")
    print(f"| {'Bạc':<12} | {silver_count:<14} |")
    print(f"| {'Đồng':<12} | {bronze_count:<14} |")
    print("-" * 35)


# 9. Hiển thị danh sách cầu thủ có thành tích cao nhất/thấp nhất
def display_extremes(players_list):
    if not players_list:
        print("\nDanh sách trống!")
        return

    print("\n--- CẦU THỦ THÀNH TÍCH CAO NHẤT & THẤP NHẤT ---")
    max_score = players_list[0]["diem_thanh_tich"]
    min_score = players_list[0]["diem_thanh_tich"]

    for p in players_list:
        if p["diem_thanh_tich"] > max_score:
            max_score = p["diem_thanh_tich"]
        if p["diem_thanh_tich"] < min_score:
            min_score = p["diem_thanh_tich"]

    best_players = [p for p in players_list if p["diem_thanh_tich"] == max_score]
    worst_players = [p for p in players_list if p["diem_thanh_tich"] == min_score]

    print(f"\n(*) Cầu thủ có thành tích cao nhất ({max_score} điểm):")
    display_all_players(best_players)

    print(f"\n(*) Cầu thủ có thành tích thấp nhất ({min_score} điểm):")
    display_all_players(worst_players)


# Trình điều khiển Menu chính
def main():
    while True:
        print("\n" + "=" * 20 + " MENU CHỨC NĂNG " + "=" * 20)
        print("1. Hiển thị danh sách cầu thủ")
        print("2. Thêm mới cầu thủ")
        print("3. Cập nhật thông tin cầu thủ")
        print("4. Xoá cầu thủ")
        print("5. Tìm kiếm cầu thủ")
        print("6. Sắp xếp danh sách cầu thủ")
        print("7. Thống kê cầu thủ theo danh hiệu")
        print("8. Thống kê số lượng cầu thủ theo danh hiệu")
        print("9. Hiển thị danh sách cầu thủ có nhiều/ít danh hiệu nhất")
        print("10. Thoát")
        print("=" * 56)

        choice = input("Chọn chức năng (1-10): ").strip()

        if choice == "1":
            display_all_players(players_data)
        elif choice == "2":
            add_new_player(players_data)
        elif choice == "3":
            update_player_stats(players_data)
        elif choice == "4":
            delete_player(players_data)
        elif choice == "5":
            search_player(players_data)
        elif choice == "6":
            sort_players(players_data)
        elif choice in ["7", "8"]:
            count_by_badge(players_data)
        elif choice == "9":
            display_extremes(players_data)
        elif choice == "10":
            print("\nĐang thoát chương trình... Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 10.")


if __name__ == "__main__":
    main()
