playlist = []


def get_integer_input(message):
    while True:
        value = input(message)

        if not value.isdigit():
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
            continue

        return int(value)


def view_playlist():
    if len(playlist) == 0:
        print("Danh sách phát hiện đang trống!")
        return

    print("\n===== DANH SÁCH PHÁT =====")

    for index, song in enumerate(playlist, start=1):
        print(f"{index}. {song}")


def add_song():
    print("\n===== THÊM BÀI HÁT =====")
    print("1. Thêm vào cuối danh sách")
    print("2. Chèn vào vị trí bất kỳ")

    choice = get_integer_input("Nhập lựa chọn: ")

    if choice == 1:
        song_name = input("Nhập tên bài hát: ")

        playlist.append(song_name)

        print("Thêm bài hát thành công.")
        print(f"Số lượng bài hát hiện tại: {len(playlist)}")

    elif choice == 2:
        song_name = input("Nhập tên bài hát: ")

        position = get_integer_input(
            "Nhập vị trí muốn chèn (bắt đầu từ 1): "
        )

        if position < 1 or position > len(playlist) + 1:
            print("Vị trí không hợp lệ.")
            return

        playlist.insert(position - 1, song_name)

        print("Thêm bài hát thành công.")
        print(f"Số lượng bài hát hiện tại: {len(playlist)}")

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")


def delete_song():
    if len(playlist) == 0:
        print("Danh sách phát hiện đang trống!")
        return

    print("\n===== XÓA BÀI HÁT =====")
    print("1. Xóa theo tên")
    print("2. Xóa theo vị trí")

    choice = get_integer_input("Nhập lựa chọn: ")

    if choice == 1:
        song_name = input("Nhập tên bài hát cần xóa: ")

        if song_name in playlist:
            playlist.remove(song_name)
            print(f"Đã xóa bài hát {song_name} khỏi danh sách.")
        else:
            print("Không tìm thấy bài hát trong danh sách phát.")

    elif choice == 2:
        position = get_integer_input(
            "Nhập vị trí cần xóa (bắt đầu từ 1): "
        )

        if position < 1 or position > len(playlist):
            print("Vị trí không hợp lệ.")
            return

        removed_song = playlist.pop(position - 1)

        print(f"Đã xóa bài hát {removed_song} khỏi danh sách.")

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")


def sort_and_extract():
    if len(playlist) == 0:
        print("Danh sách phát hiện đang trống!")
        return

    print("\n===== SẮP XẾP / TRÍCH XUẤT =====")
    print("1. Sắp xếp A-Z")
    print("2. Sắp xếp Z-A")
    print("3. Trích xuất 3 bài đầu tiên")

    choice = get_integer_input("Nhập lựa chọn: ")

    if choice == 1:
        playlist.sort()

        print("\nDanh sách sau khi sắp xếp A-Z:")
        view_playlist()

    elif choice == 2:
        playlist.sort(reverse=True)

        print("\nDanh sách sau khi sắp xếp Z-A:")
        view_playlist()

    elif choice == 3:
        print("\n===== 3 BÀI HÁT ĐẦU TIÊN =====")

        for index, song in enumerate(playlist[:3], start=1):
            print(f"{index}. {song}")

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")


while True:
    print("\n===== MENU QUẢN LÝ PLAYLIST =====")
    print("1. Thêm bài hát")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát")
    print("4. Sắp xếp / Trích xuất")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")
        continue

    choice = int(choice)

    if choice == 1:
        add_song()

    elif choice == 2:
        view_playlist()

    elif choice == 3:
        delete_song()

    elif choice == 4:
        sort_and_extract()

    elif choice == 5:
        print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên.")