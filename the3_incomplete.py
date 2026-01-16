import json
from datetime import datetime

class MediaItem:

  def __init__(self, title, artist):
    #fill here

class StreamedSong(MediaItem):

  def __init__(self, title, artist, duration, end_time):
    #fill here

class SavedSong(MediaItem):

  def __init__(self, title, artist, added_date):
    #fill here


class Playlist:

  def __init__(self, name, last_modified, description):
    #fill here

  def add_song(self, song):
    #fill here

  def total_songs(self):
    #fill here

class SpotifyUser:

  def __init__(self, user_name):
    #fill here

  def add_playlist(self, playlist):
    #fill here

  def add_streamed_song(self, streamed_song):
    #fill here

class DataLoader:

  def __init__(self, user):
    #fill here

  def load_streaming_history(self, path):
    #fill here

  def load_playlists(self, path):
    #fill here


class SpotifyAnalyzer:

  def __init__(self, user):
    #fill here

  def print_top_n_artists_by_time(self, n):
    #fill here

  def print_top_n_songs_by_count_between_dates(self, n, start_date, end_date):
    #fill here

  def print_listening_time_for_artist(self, artist_name):
    #fill here

  def print_playlists_containing_artist(self, artist_name):
    #fill here

#############################################################
# below is the main part
# you are not allowed to update/insert/delete anything beyond
#############################################################

def main():
  user_name = input("Enter your Spotify user name: ")
  user = SpotifyUser(user_name)

  loader = DataLoader(user)
  loader.load_playlists("playlists.json")
  loader.load_streaming_history("streaming_history.json")

  analyzer = SpotifyAnalyzer(user)

  menu = """
  1. Print the total listening time for an artist with the top 5 songs
  2. Print the top listened N artists by total listening time
  3. Print the top listened N tracks by play count between the given dates
  4. Print playlists containing the given artist
  0. Exit
  """


  while True:
    print()
    print(user_name.capitalize(), "welcome to the Spotify Analyzer: ")
    print(menu)
    choice = input("Your choice: ").strip()

    if choice == "0":
      print("Goodbye!")
      break

    elif choice == "1":
      artist = input("Artist name: ").lower()
      analyzer.print_listening_time_for_artist(artist)

    elif choice == "2":
      n = int(input("N: "))
      analyzer.print_top_n_artists_by_time(n)

    elif choice == "3":
      n = int(input("N: "))
      start_str = input("Start date (DD.MM.YYYY): ").strip()
      start = datetime.strptime(start_str, "%d.%m.%Y")
      end_str   = input("End   date (DD.MM.YYYY): ").strip()
      end   = datetime.strptime(end_str, "%d.%m.%Y")

      analyzer.print_top_n_songs_by_count_between_dates(n, start, end)

    elif choice == "4":
      artist = input("Artist name: ").lower()
      analyzer.print_playlists_containing_artist(artist)

    else:
      print("Invalid choice!")

if __name__ == "__main__":
    main()