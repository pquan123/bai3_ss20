import logging


def setup_logging():
    """
    Cấu hình logging cho hệ thống tournament.
    """
    logging.basicConfig(
        filename="tournament_app.log",
        level=logging.INFO,
        format='[%(asctime)s] - [%(levelname)s] - %(message)s'
    )


match_list = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]


def find_match(match_list, match_id):
    """
    Tìm trận đấu theo match_id.
    """
    for match in match_list:
        if match["match_id"] == match_id:
            return match
    return None


def determine_winner(match):
    """
    Xác định đội thắng.
    """
    if match.get("status") == "Pending":
        return "Not Started"

    if match.get("score_a") == match.get("score_b"):
        return "Draw"

    return (
        match["team_a"]
        if match["score_a"] > match["score_b"]
        else match["team_b"]
    )


def display_matches(match_list):
    """
    Hiển thị danh sách trận đấu.
    """
    print("\n--- LỊCH THI ĐẤU & KẾT QUẢ ---")

    if not match_list:
        print("Hiện chưa có trận đấu nào trong hệ thống.")
        return

    print("Mã trận | Đội A | Đội B | Tỷ số | Trạng thái")
    print("-" * 60)

    for m in match_list:
        try:
            print(
                f"{m['match_id']} | {m['team_a']} | {m['team_b']} | "
                f"{m['score_a']}-{m['score_b']} | {m['status']}"
            )
        except KeyError as e:
            logging.error(f"Missing key in match data: {e}")

    logging.info("User viewed the match list.")


def add_match(match_list):
    """
    Thêm trận đấu mới.
    """
    print("\n--- THÊM TRẬN ĐẤU MỚI ---")

    match_id = input("Nhập mã trận đấu: ").strip()
    if not match_id:
        logging.warning("User tried to add empty match ID.")
        print("Mã trận đấu không được để trống.")
        return

    if find_match(match_list, match_id):
        logging.warning(f"Match ID {match_id} already exists.")
        print(f"Lỗi: Mã trận đấu {match_id} đã tồn tại.")
        return

    team_a = input("Nhập tên Đội A: ").strip()
    team_b = input("Nhập tên Đội B: ").strip()

    if not team_a or not team_b:
        logging.warning("User tried to add match with empty team name.")
        print("Tên đội không được để trống.")
        return

    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }

    match_list.append(new_match)
    logging.info(f"Match {match_id} added successfully")
    print(f"Thành công: Đã thêm trận đấu {match_id}.")


def get_score(prompt):
    """
    Nhập điểm hợp lệ >= 0.
    """
    while True:
        try:
            value = int(input(prompt))

            if value < 0:
                logging.error(f"Negative score input detected: {value}")
                print("Điểm phải >= 0.")
                continue

            return value

        except ValueError as e:
            logging.error(f"Invalid score input: {e}")
            print("Điểm số phải là số nguyên.")


def update_score(match_list):
    """
    Cập nhật tỷ số trận đấu.
    """
    print("\n--- CẬP NHẬT TỶ SỐ TRẬN ĐẤU ---")

    match_id = input("Nhập mã trận đấu: ").strip()
    match = find_match(match_list, match_id)

    if not match:
        logging.warning(f"User tried to update non-existing match {match_id}")
        print("Không tìm thấy trận đấu.")
        return

    print(f"Trận: {match['team_a']} vs {match['team_b']}")

    try:
        score_a = get_score("Nhập điểm Đội A: ")
        score_b = get_score("Nhập điểm Đội B: ")

        if score_a == 0 and score_b == 0:
            confirm = input("Xác nhận hoàn thành? (y/n): ").lower()
            if confirm == "n":
                match["status"] = "Pending"
                logging.info("Match kept as Pending (0-0 not confirmed)")
                print("Giữ trạng thái Pending.")
                return

        match["score_a"] = score_a
        match["score_b"] = score_b
        match["status"] = "Completed"

        logging.info(f"Match {match_id} score updated successfully")
        print("Cập nhật thành công!")

    except Exception as e:
        logging.error(f"Unexpected error: {e}")


def generate_report(match_list):
    """
    Báo cáo thống kê.
    """
    print("\n--- BÁO CÁO THỐNG KÊ ---")

    completed = 0

    for match in match_list:
        if match.get("status") == "Completed":
            winner = determine_winner(match)
            print(
                f"{match['match_id']}: "
                f"{match['team_a']} {match['score_a']}-"
                f"{match['score_b']} {match['team_b']} | Winner: {winner}"
            )
            completed += 1

    if completed == 0:
        print("Chưa có trận đấu hoàn thành.")

    print(f"Tổng số trận đã hoàn thành: {completed}")
    logging.info("User generated tournament report.")


def menu():
    setup_logging()

    while True:
        print("\n===== RIKKEI ESPORTS SYSTEM =====")
        print("1. Hiển thị trận đấu")
        print("2. Thêm trận đấu")
        print("3. Cập nhật tỷ số")
        print("4. Báo cáo")
        print("5. Thoát")

        choice = input("Chọn (1-5): ").strip()

        if choice == "1":
            display_matches(match_list)

        elif choice == "2":
            add_match(match_list)

        elif choice == "3":
            update_score(match_list)

        elif choice == "4":
            generate_report(match_list)

        elif choice == "5":
            logging.info("System shutdown")
            print("Thoát hệ thống...")
            break

        else:
            logging.warning("Invalid menu choice selected")
            print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    menu()