import socket
import protocol
import data

albums = data.load_data()

def list_to_response(result):

    if not result:
        return "Not found"

    return ", ".join(result)


def handle_request(code, client_data):

    if code == protocol.GET_ALBUMS:
        result = data.get_albums(albums)
        return list_to_response(result)

    elif code == protocol.GET_ALBUM_SONGS:
        result = data.get_album_songs(albums, client_data)
        return list_to_response(result)

    elif code == protocol.GET_SONG_LENGTH:
        return data.get_song_length(albums, client_data)

    elif code == protocol.GET_SONG_LYRICS:
        return data.get_song_lyrics(albums, client_data)

    elif code == protocol.GET_SONG_ALBUM:
        return data.get_song_album(albums, client_data)

    elif code == protocol.SEARCH_SONG_BY_NAME:
        result = data.search_song_by_name(albums, client_data)
        return list_to_response(result)

    elif code == protocol.SEARCH_SONG_BY_LYRICS:
        result = data.search_song_by_lyrics(albums, client_data)
        return list_to_response(result)

    elif code == protocol.QUIT:
        return "Goodbye"

    return "Unknown command"


def main():

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server_socket.bind((protocol.IP, protocol.PORT))

    server_socket.listen()

    print("Server is listening...")

    while True:

        client_socket, client_address = server_socket.accept()
        print("Client connected:", client_address)

        try:
            client_socket.send(protocol.WELCOME_MSG.encode())
            while True:
                message = client_socket.recv(protocol.BUFFER_SIZE).decode()

                if message == "":
                    print("Client disconnected")
                    break

                code, data = protocol.parse_message(message)

                response = handle_request(code, data)

                client_socket.send(response.encode())

                if code == protocol.QUIT:
                    break

        except Exception as e:
            print("Error:", e)

        finally:
            client_socket.close()


if __name__ == "__main__":
    main()