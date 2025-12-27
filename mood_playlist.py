# Mood-Based Music Playlist Generator
# This program suggests songs based on your mood

import random  # For shuffling the playlist

# Step 1: Create a small database of songs
songs_db = {
    "happy": ["Happy - Pharrell Williams", "Can't Stop the Feeling - Justin Timberlake", "Best Day of My Life - American Authors"],
    "sad": ["Someone Like You - Adele", "Stay With Me - Sam Smith", "Fix You - Coldplay"],
    "relaxed": ["Weightless - Marconi Union", "Clair de Lune - Debussy", "Ocean Eyes - Billie Eilish"],
    "energetic": ["Eye of the Tiger - Survivor", "Stronger - Kanye West", "Don't Stop Me Now - Queen"]
}

# Step 2: Greet the user and ask for their mood
print("Welcome to the Mood-Based Music Playlist Generator!")
print("Available moods: happy, sad, relaxed, energetic")
user_mood = input("How are you feeling today? ").lower()

# Step 3: Check if the mood is in our database
if user_mood in songs_db:
    playlist = songs_db[user_mood]

    # Step 4: Shuffle the playlist
    random.shuffle(playlist)

    # Step 5: Display the playlist
    print(f"\nHere is your '{user_mood}' playlist:")
    for i, song in enumerate(playlist, start=1):
        print(f"{i}. {song}")

else:
    print("Sorry, mood not found. Please choose from happy, sad, relaxed, or energetic.")