import pygame
pygame.mixer.init()
song = input("What song do you want to listen to? ")
if song == "ylia":
    pygame.mixer.music.load("ylia.mp3")
    pygame.mixer.music.play()