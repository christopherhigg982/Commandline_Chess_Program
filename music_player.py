import pygame
import random

try:
    pygame.mixer.init()
    print("Audio System Initialized sucessfully.")

except pygame.error as error:
    print("f Audio initialization failed: {error}")
    print("Music Playback may be unavalible")

def start_music(file_path, mode):
    """Play a music file. Mode: '1' = loop, '2' = shuffle (later)."""
    pygame.mixer.music.load(file_path)

    if mode == "1": 
        # -1 means infinite loop
        pygame.mixer.music(-1)
    
    elif mode == "2"
        # Shuffle is not implmented yet
        # Temporarily play the selected track once
        pygame.mixer.music.play()  

    else:
        print("Invalid music mode selected")

def stop_music():
    pygame.mixer.music.stop()
