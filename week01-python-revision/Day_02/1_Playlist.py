# reverse a list of 5 songs in place, then make a reversed copy without changing the original.
songs = ["Song 1", "Song 2", "Song 3", "Song 4", "Song 5"]
reversed_songs = list(reversed(songs))
reversed_songs_copy = reversed_songs.copy()

print("Reversed list of songs in place:", songs)
print("Reversed copy of songs:", reversed_songs_copy)