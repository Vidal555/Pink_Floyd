import socket
import protocol


def handle_request(code, data):

    responses = {
        protocol.GET_ALBUMS: "Default albums response",
        protocol.GET_ALBUM_SONGS: "Default album songs response",
        protocol.GET_SONG_LENGTH: "Default song length response",
        protocol.GET_SONG_LYRICS: "Default song lyrics response",
        protocol.GET_SONG_ALBUM: "Default song album response",
        protocol.SEARCH_SONG_BY_NAME: "Default search by name response",
        protocol.SEARCH_SONG_BY_LYRICS: "Default search by lyrics response",
        protocol.QUIT: "Goodbye"
    }

    return responses.get(code, "Unknown command")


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