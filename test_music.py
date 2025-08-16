import pygame
import os

pygame.mixer.init()

music_file = "music.mp3"

if os.path.exists(music_file):
    print("✅ Found music.mp3")
    pygame.mixer.music.load(music_file)
    pygame.mixer.music.play()
    input("🎵 Music playing... Press Enter to stop.")
else:
    print("❌ File not found")