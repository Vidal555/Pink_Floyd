import socket
import protocol


def print_menu():
    print()
    print("1 Get Albums")
    print("2 Get Album Songs")
    print("3 Get Song Length")
    print("4 Get Song Lyrics")
    print("5 Get Song Album")
    print("6 Search Song by Name")
    print("7 Search Song by Lyrics")
    print("8 Quit")


def build_request(choice):

    if choice == "1":
        return protocol.build_message(protocol.GET_ALBUMS)

    if choice == "2":
        album = input("Enter album name: ")
        return protocol.build_message(protocol.GET_ALBUM_SONGS, album)

    if choice == "3":
        song = input("Enter song name: ")
        return protocol.build_message(protocol.GET_SONG_LENGTH, song)

    if choice == "4":
        song = input("Enter song name: ")
        return protocol.build_message(protocol.GET_SONG_LYRICS, song)

    if choice == "5":
        song = input("Enter song name: ")
        return protocol.build_message(protocol.GET_SONG_ALBUM, song)

    if choice == "6":
        word = input("Enter word to search in song name: ")
        return protocol.build_message(protocol.SEARCH_SONG_BY_NAME, word)

    if choice == "7":
        word = input("Enter word to search in lyrics: ")
        return protocol.build_message(protocol.SEARCH_SONG_BY_LYRICS, word)

    if choice == "8":
        return protocol.build_message(protocol.QUIT)

    return None


def main():

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client_socket.connect((protocol.IP, protocol.PORT))

        welcome = client_socket.recv(protocol.BUFFER_SIZE).decode()
        print(welcome)

        while True:

            print_menu()

            choice = input("Enter choice: ")

            request = build_request(choice)

            if request is None:
                print("Invalid choice")
                continue

            client_socket.send(request.encode())

            response = client_socket.recv(protocol.BUFFER_SIZE).decode()
            print("Server response:", response)

            if choice == "8":
                break

    except Exception as e:
        print("Connection error:", e)

    finally:
        client_socket.close()


if __name__ == "__main__":
    main()