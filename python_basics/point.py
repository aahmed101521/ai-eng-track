class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []
    
    def add(self, song):
        self.songs.append(song)
        
    def __repr__(self):
        return f"Playlist({self.name}, {len(self.songs)} song)"

road = Playlist("Road trip")
road.add("Song A")
print(road) # Playlist(Road trip, 1 songs)