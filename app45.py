class MusicPlayer:
    def __init__(self):
        self.songs = []
        self.current = 0

    def add_song(self, song):
        self.songs.append(song)

    def play(self):
        if self.songs:
            print("Playing:", self.songs[self.current])

    def next_song(self):
        if self.current < len(self.songs) - 1:
            self.current += 1

    def show(self):
        print(self.songs)


m = MusicPlayer()
m.add_song("Song1")
m.add_song("Song2")
m.play()
m.next_song()
m.play()
m.show()