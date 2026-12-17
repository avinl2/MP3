import pygame
pygame.mixer.init()
pygame.mixer.music.set_volume(1.0)

playlist = [
    {"name": "ylia", "file": "your.mp3", "image": "piano.png"},
    {"name": "in the pool", "file": "chainsawman.mp3", "image": "reze.png"},
    {"name": "cyberpunk", "file": "almost.mp3", "image": "moon.png"}
]
for i in range(len(playlist)):
    print(playlist[i]["name"])

song = input("What song do you want to listen to? ")

pygame.mixer.music.pause()

pygame.mixer.music.unpause()

for songs in playlist:
    if song == songs["name"]:
        pygame.mixer.music.load(songs["file"])
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy() == True:
            pygame.mixer.music.get_pos()