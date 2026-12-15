import pygame
pygame.mixer.init()
pygame.display.init()
pygame.mixer.music.set_volume(1.0)
playlist = [
    {"name": "ylia",
     "file": 'ylia.mp3',
     "image": 'piano.png'
    },
    {"name": "in the pool",
     "file": 'chainsawman.mp3',
     "image": 'reze.png'
    },
    {"name": "cyberpunk",
     "file": 'cyberpunk.mp3',
     "image": 'moon.png'
    }
]
for i in range(len(playlist)):
    print(playlist[i]["name"])

song = input("What song do you want to listen to? ")

if song == "ylia":
    pygame.mixer.music.load("ylia.mp3")
    pygame.mixer.music.play()
