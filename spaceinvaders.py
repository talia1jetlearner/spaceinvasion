import pygame
import os
pygame.font.init()
pygame.mixer.init()
pygame.init()

WIDTH= 900
HEIGHT=600
sswidth= 55
ssheight= 40
yx=200
yy=300
rx=650
ry=300
screen= pygame.display.set_mode((WIDTH,HEIGHT))
image= pygame.image.load("space2.png")
image=pygame.transform.scale(image,(WIDTH,HEIGHT))
red= pygame.image.load("red.png")
red=pygame.transform.scale(red,(sswidth,ssheight))
red= pygame.transform.rotate(red,270)
yellow= pygame.image.load("yellow.png")
yellow=pygame.transform.scale(yellow,(sswidth,ssheight))
yellow= pygame.transform.rotate(yellow,90)

healthf= pygame.font.SysFont("Arial",40)
healtht= healthf.render("Health",True,(0,0,0))
winnerf= pygame.font.SysFont("Arial",100)
winntert= winnerf.render("Winner",True,(0,0,0))

border= pygame.rect(WIDTH//2-5,0,10,HEIGHT)
def drawwindow(red,yellow,redbullet,yellowbullet,healtht,winnert):
    pygame.draw.rect(screen,"white",border)

while True:
    
    screen.blit(image,(0,0))
    pygame.display.update()
    for event in pygame.event.get():
        if event.type== pygame.QUIT:
            pygame.quit()

    screen.blit(red,(rx,ry)) 
    screen.blit(yellow,(yx,yy))  
    drawwindow() 
    pygame.display.update()
