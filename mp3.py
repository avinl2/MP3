import pygame
pygame.mixer.init()

playlist = [
    {"name": "ylia", "file": "your.mp3", "image": "piano.png"},
    {"name": "in the pool", "file": "chainsawman.mp3", "image": "reze.png"},
    {"name": "cyberpunk", "file": "almost.mp3", "image": "moon.png"}
]
for i in range(len(playlist)):
    print(playlist[i]["name"])

song = input("What song do you want to listen to? ")

if song == "ylia":
    pygame.mixer.music.load("your.mp3")
    pygame.mixer.music.play()
    while pygame.mixer.music.get_busy() == True:
        continue
