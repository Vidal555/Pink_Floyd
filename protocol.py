IP = "127.0.0.1"

PORT = 8820

BUFFER_SIZE = 100000

WELCOME_MSG = "Welcome to the Pink-Floyd Server!"


GET_ALBUMS = "001"
GET_ALBUM_SONGS = "002"
GET_SONG_LENGTH = "003"
GET_SONG_LYRICS = "004"
GET_SONG_ALBUM = "005"
SEARCH_SONG_BY_NAME = "006"
SEARCH_SONG_BY_LYRICS = "007"
QUIT = "008"


SEPARATOR = "|"


def build_message(code, data=""):
    return code + SEPARATOR + data


def parse_message(message):

    parts = message.split(SEPARATOR, 1)

    code = parts[0]

    if len(parts) > 1:
        data = parts[1]
    else:
        data = ""

    return code, data