import pygame
import sys
import time
pygame.init()
screen=pygame.display.set_mode(size=(1500,800))
pygame.display.set_caption('animation')
bday1=pygame.image.load('PyGame/Animation/images/Bday1.jpg')
size=pygame.transform.scale(bday1,(400,480))
bday2=pygame.image.load('PyGame/Animation/images/Bday2.jpg')
bday3=pygame.image.load('PyGame/Animation/images/Bday3.jpg')
font=pygame.font.SysFont('Comic sans',50)
while True:
    text=font.render('Yay birthday',True,'green')
    
    screen.blit(size,(0,0))
    screen.blit(text,(700,400))
    pygame.display.update()
    time.sleep(2)
    screen.blit(bday2,(600,200))
    pygame.display.update()
    time.sleep(2.3)
    screen.blit(bday3,(600,200))
    pygame.display.update()
    time.sleep(2.3)
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()