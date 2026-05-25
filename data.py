FILE_PATH = "Pink_Floyd_DB.txt"


def load_data():
    albums = {}
    current_album = ""
    current_song = None

    with open(FILE_PATH, "r", encoding="utf-8") as file:
        lines = file.read().splitlines()

    for line in lines:
        if line.startswith("#"):
            album_data = line[1:].split("::")
            album_name = album_data[0]
            year = album_data[1]

            albums[album_name] = {
                "year": year,
                "songs": []
            }

            current_album = album_name
            current_song = None

        elif line.startswith("*"):
            song_data = line[1:].split("::", 3)

            current_song = {
                "name": song_data[0],
                "author": song_data[1],
                "length": song_data[2],
                "lyrics": song_data[3]
            }

            albums[current_album]["songs"].append(current_song)

        else:
            if current_song is not None:
                current_song["lyrics"] += "\n" + line

    return albums


def get_albums(albums):
    return list(albums.keys())


def get_album_songs(albums, album_name):
    if album_name not in albums:
        return []

    songs = []

    for song in albums[album_name]["songs"]:
        songs.append(song["name"])

    return songs


def get_song_length(albums, song_name):
    for album in albums:
        for song in albums[album]["songs"]:
            if song["name"] == song_name:
                return song["length"]

    return "Song not found"


def get_song_lyrics(albums, song_name):
    for album in albums:
        for song in albums[album]["songs"]:
            if song["name"] == song_name:
                return song["lyrics"]

    return "Song not found"


def get_song_album(albums, song_name):
    for album in albums:
        for song in albums[album]["songs"]:
            if song["name"] == song_name:
                return album

    return "Song not found"


def search_song_by_name(albums, word):
    result = []
    word = word.lower()

    for album in albums:
        for song in albums[album]["songs"]:
            if word in song["name"].lower():
                result.append(song["name"])

    return result


def search_song_by_lyrics(albums, word):
    result = []
    word = word.lower()

    for album in albums:
        for song in albums[album]["songs"]:
            if word in song["lyrics"].lower():
                result.append(song["name"])

    return result

if __name__ == "__main__":
    albums = load_data()

    print(get_albums(albums))
    print(get_album_songs(albums, "The Wall"))
    print(get_song_length(albums, "Comfortably Numb"))
    print(get_song_album(albums, "Comfortably Numb"))