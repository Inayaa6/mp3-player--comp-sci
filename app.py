import pygame

playlist = [
    {
        "name": "piano one",
        "file": "pianoone.mp3",
        "image": "piano.jpg"
    },
    {
        "name": "La Campanella",
        "file": "La Campanella.mp3",
        "image": "piano with good lighting.jpg"
    },
    {
        "name": "Butterfly",
        "file": "Butterfly.mp3",
        "image": "collage piano.jpg"
    }
]

import tkinter as tk

window = tk.Tk()
window.geometry("300x200")

window.mainloop()

button_row = tk.Frame(window)
button_row.pack(pady=10)

tk.Button(button_row, text="OK").pack(side="left", padx=5)
tk.Button(button_row, text="Cancel").pack(side="left", padx=5)

import tkinter as tk

window = tk.Tk()

label = tk.Label()
window,
text="Welcome!",
font=("Arial", 18, "bold"),
fg="white",          # text color
bg="#e7b1e7",        # background color
padx=20, pady=10,    # space inside the label

window.mainloop()

def music(n, f, i):
    while True:
        y= int(input("Type a number from 0-2 (inclusive) to play a song (type stop to end the music) "))
        pygame.mixer.music.load(playlist[y]["file"], playlist[y]["image"])
        pygame.mixer.music.set_volume(100)
        pygame.time.Clock().tick(100)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy:
            x = input("type 'pause' to stop the music ('unpause' will unpause the music). Type 'skip to go to the next song ")
            x.lower
            if x=="pause":
                pygame.mixer.music.pause()
            if x == "unpause":
                pygame.mixer.music.unpause()
            if x == "skip":
                try:
                    pygame.mixer.music.load(playlist[y+1]["file"], playlist[y+1]["image"])
                    pygame.mixer.music.set_volume(100)
                    pygame.time.Clock().tick(100)
                    pygame.mixer.music.play()
                except IndexError:
                    pygame.mixer.music.load(playlist[0]["file"], playlist[0]["image"])
                    pygame.mixer.music.set_volume(100)
                    pygame.time.Clock().tick(100)
                    pygame.mixer.music.play()
music("name", "file", "image")