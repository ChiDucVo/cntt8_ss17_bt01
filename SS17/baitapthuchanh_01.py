current_playlist = [
            {
                "song_title" : "Stay",
                "artist_name" : "JUSTIN",
                "genres_string": "pop, dance, hiphop"
            },
            {
                "song_title" : "Come My Way ",
                "artist_name" : "SƠN TÙNG MTP",
                "genres_string": "pop, dance, hiphop"
            },
            {
                "song_title" : "Never",
                "artist_name" : "YPOOOOO",
                "genres_string": "pop, dance, hiphop"
            },
]

def format_song_and_artist(content):
    while True:
        user_input = input(f"{content}: ").strip()
        if user_input:
            return user_input
        
        print("Tên bài hát và nghệ sĩ không được để trống")
  

def display_menu (title, title_lenght, *option): # sử dụng để in ra danh sách menu
    header = f"{title}".center(title_lenght, "=")
    menu = ""
    for index, option in enumerate(option, 1):
        menu += f"{index}.{option}\n"
    menu_footer = "=" * len(header)
    print(f"{header}\n{menu}{menu_footer}")   

def format_string (song): # Sử dụng để in ra danh sách đang chưa các bài hát
    print("Thông tin bài hát sau khi chuẩn hóa:")
    print(f"Tên bài hát: {song["song_title"]}")
    print(f"Nghệ sĩ:: {song["artist_name"]}")
    print(f"Danh sách thể loại: {song["genre_list"]}")


def add_new_song_by_index(): # sử dụng để thêm bài hát mới theo vị trí index
        insert_index = int(input("Nhập vị trí index muốn chèn: "))
        if insert_index > len(current_playlist):
            print("Vị trí chèn không hợp lệ.")
            print("Bài hát sẽ được thêm vào cuối Playlist.")
            new_song_title = input("Nhập tên bài hát: ").strip().title()
            new_artist_name = input("Nhập tên nghệ sĩ: ").strip().upper()
            new_genres_string = input("Nhập danh sách thể loại, cách nhau bởi dấu phẩy: ")
            full_song = f"{new_song_title + ' - ' + new_artist_name}"
            genres_list = new_genres_string.split(",")
            genres_list = [genre.strip() for genre in genres_list]
            new_song_dis = {
                        "song_title": new_song_title,
                        "artist_name": new_artist_name,
                        "genre_list": genres_list
                    }
            current_playlist.insert(insert_index, new_song_dis)
            print("Thông tin bài hát sau khi chuẩn hóa:")
            print(f"Tên bài hát: {new_song_title}")
            print(f"Nghệ sĩ:: {new_artist_name}")
            print(f"Danh sách thể loại: {new_genres_string}")
            print(f"Số lượng thể loại: {len(genres_list)}")


            print (f"Đã thêm bài hát vào cuối Playlist: {full_song}") 
            print(current_playlist)


            
        else:
            new_song_title = input("Nhập tên bài hát: ").strip().title()
            new_artist_name = input("Nhập tên nghệ sĩ: ").strip().upper()
            new_genres_string = input("Nhập danh sách thể loại, cách nhau bởi dấu phẩy: ")
            
            genres_list = new_genres_string.split(",")
            genres_list = [genre.strip() for genre in genres_list]
            new_song_dis = {
                        "song_title": new_song_title,
                        "artist_name": new_artist_name,
                        "genre_list": genres_list
                    }
            current_playlist.insert(insert_index, new_song_dis)
            print("Thông tin bài hát sau khi chuẩn hóa:")
            print(f"Tên bài hát: {new_song_title}")
            print(f"Nghệ sĩ:: {new_artist_name}")
            print(f"Danh sách thể loại: {new_genres_string}")
            print(f"Số lượng thể loại: {len(genres_list)}")


            print (f"Đã thêm bài hát mới vào cuối tại vị trí {insert_index}") 
            print(current_playlist)


while True:
    display_menu(" HỆ THỐNG QUẢN LÝ PLAYLIST SPOTIFY ",50,
                "Thêm bài hát mới & Phân tích dữ liệu",
                "Quản lý danh sách phát",
                "Tìm kiếm và thay thế",
                "Sắp xếp danh sách phát",
                "Thoát chương trình")
    
    user_choice = input("Nhập lựa chọn của bạn: ")

    match user_choice:
        case "1":
            song_tile = format_song_and_artist("Nhập tên bài hát").strip().title()

            artist_name = format_song_and_artist("Nhập tên nghệ sĩ").strip().upper()
            genres_string = input("Nhập danh sách thể loại, cách nhau bởi dấu phẩy: ")


            genres_list = genres_string.split(",")
            genres_list = [genre.strip() for genre in genres_list]
            full_song = f"{song_tile + ' - ' + artist_name}"
            full_song_dis = {
                "song_title" : song_tile,
                "artist_name" : artist_name,
                "genres_string": genres_list
            }
            current_playlist.append(full_song_dis)


            print("Thông tin bài hát sau khi chuẩn hóa:")
            print(f"Tên bài hát: {song_tile}")
            print(f"Nghệ sĩ: {artist_name}")    
            print(f"Danh sách thể loại: {genres_string}")
            print(f"Số lượng thể loại: {len(genres_list)}")   
            print(f"Đã thêm bài hát vào Playlist: {full_song}")
            print(current_playlist)


            continue
        case "2":
            while True:
                display_menu(" HỆ THỐNG QUẢN LÝ PLAYLIST SPOTIFY ",50,
                    "Chèn bài hát vào vị trí bất kỳ",
                    "Xóa bài hát theo tên chính xác",
                    "Xóa bài hát cuối cùng",
                    "Xem Playlist",
                    "Quay lại menu chính")
                user_choice_case_2 = input("Nhập lựa chọn của bạn từ (1-5): ")
                match user_choice_case_2:
                    case "1":
                        print("--- CHÈN BÀI HÁT VÀO PLAYLIST ---")
                        print(current_playlist)
                        
                        add_new_song_by_index()

                    case "2":
                        remove_name_song = input("Nhập chính xác tên bài hát cần xóa: ").strip().upper()
                        found = False
                        for item in current_playlist:
                            if item["song_title"] == remove_name_song:
                                current_playlist.remove(item)
                                print(f"Đã xóa bài hát khỏi Playlist: {item}")
                                print(current_playlist)
                                found = True

                        if not found:
                            print("Bài hát không tồn tại trong Playlist.") 
                            break       
                    case "3":
                        print("--- XÓA BÀI HÁT CUỐI CÙNG ---")
                        if not current_playlist:
                            print("Playlist hiện đang trống, vui lòng thêm bài hát trước (Chức năng 1).")
                        else:    
                            current_playlist.pop(-1)
                            print(f"Đã xóa bài hát cuối cùng: {current_playlist[-1]}")
                        
                    case "4":
                        header = "--- PLAYLIST HIỆN TẠI ---"
                        footer = "-"*len(header)
                        print(header)
                        for index, current in enumerate(current_playlist, start= 1):
                            print(f"{index}. {current['song_title']} - {current['artist_name']} ")
                        print(footer) 
                        print(f"Tổng số bài hát hiện có: {len(current_playlist)}")   
                    case "5":
                        print("chạy ctr 5")
                        break
                    case _:
                        print("Nhập không hợp lệ!")
                        pass                               
                
        case  "3":
            if not current_playlist:
                print(
                    "Playlist hiện đang trống, vui lòng thêm bài hát trước.")
                continue


            print("--- TÌM KIẾM VÀ THAY THẾ TÊN BÀI HÁT --- \n")
            search_keyword = input("Nhập từ khóa cần tìm: ").strip().title()
            replace_keyword = input("Nhập từ khóa thay thế: ").strip().title()

          
            found_count = 0
            print("Các bài hát đã được thay đổi:")

            for index, song in enumerate(current_playlist, start= 1):
                old_title = song["song_title"]
                if search_keyword in old_title:
                    new_title = old_title.replace(search_keyword, replace_keyword)
                    song["song_title"] = new_title
                    print(f"{index}. {old_title} - {song['artist_name']} -> {new_title} - {song['artist_name']}")
                    found_count += 1
            
            if found_count == 0:
                print("\n Không tìm thấy bài hát nào chứa từ khóa này.")
            else:
                print(f"\nTổng số lần thay thế thành công: {found_count}")
           
            print(current_playlist)       
        case "4":
            if not current_playlist:
                print("Playlist hiện đang trống.")
                continue

            print("""
--- SẮP XẾP DANH SÁCH PHÁT ---
1. Sắp xếp A-Z
2. Đảo ngược danh sách
""")
            sort_choice = input("Chọn kiểu sắp xếp: ")
            match sort_choice:
                case "1":
                    current_playlist.sort()
                    print("Đã sắp xếp danh sách từ A-Z")
                    break
                case "2":
                    current_playlist.reverse()
                    print("Đã đảo ngược danh sách")
                    break
        case "5":
            print("Đã thoát chương trình...")
            break
        case _:
            print("Nhập lựa chọn không hợp lệ!")
            continue
    