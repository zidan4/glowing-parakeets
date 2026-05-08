import pygame 

pygame.mixer.pre_init(frequency=48000, size=-16, channels=2, buffer=512)

pygame.mixer.init( )

pygame.mixer.music.load("assets/music.mp3")

pygame.mixer.music.play( )

pygame.mixer.music.set_volume(0.5)

while pygame.mixer.music.get_busy( ):
    pygame.time.Clock( ).tick(10)