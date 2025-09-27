import pgzrun
import random

WIDTH=300
HEIGHT=300
TITLE="rectangular thing"

def draw():
    screen.fill("black")
    width=WIDTH
    height=HEIGHT-200
    r=255
    g=0
    b=random.randint(120,255)
    for i in range(20):
        myRect=Rect((0,0),(width,height))
        myRect.center=150,150
        screen.draw.rect(myRect, (r,g,b))
        r=r-10
        g=g+10
        width=width-10
        height=height+10

pgzrun.go()