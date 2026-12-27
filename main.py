# Chuong trinh chon do uong - Nhom Le Dinh Minh & Bui Viet Anh
def show_menu() -> None:
    """Hiển thị menu các loại đồ uống ra màn hình.

    Args:
        Không có.

    Returns:
        None: Chỉ in danh sách đồ uống ra màn hình.
    """
    print("=== MENU ĐỒ UỐNG ===")
    print("1. Nước cam")
    print("2. Nước ép dưa hấu")
    print("3. Trà bí đao")


def get_user_choice() -> str:
    """Nhận lựa chọn đồ uống từ bàn phím của người dùng.

    Args:
        Không có.

    Returns:
        str: Chuỗi ký tự mà người dùng nhập vào (ví dụ: '1', '2', '3').
    """
    return input("Vui lòng chọn đồ uống (1-3): ").strip()


def process_choice(choice: str) -> str:
    """Xử lý lựa chọn của người dùng và trả về thông báo tương ứng.

    Args:
        choice (str): Lựa chọn do người dùng nhập vào ('1', '2', hoặc '3').

    Returns:
        str: Thông báo tên đồ uống đã chọn hoặc thông báo lựa chọn không hợp lệ.
    """
    drinks = {
        "1": "Nước cam",
        "2": "Nước ép dưa hấu",
        "3": "Trà bí đao",
    }
    if choice in drinks:
        return f"Bạn đã chọn: {drinks[choice]}. Chúc bạn ngon miệng!"
    return "Lựa chọn không hợp lệ. Vui lòng chọn 1, 2 hoặc 3."


def main() -> None:
    """Hàm chính điều phối luồng chạy của chương trình.

    Args:
        Không có.

    Returns:
        None: Hiển thị menu, nhận lựa chọn và in kết quả ra màn hình.
    """
    show_menu()
    choice = get_user_choice()
    result = process_choice(choice)
    print(result)


if __name__ == "__main__":
    main()
