import datetime
import settings
import hc
import print3d
WIDTH = 240
HEIGHT = 280
PAGER_H = 20

def show_screen(screen):
    boxes = []
    screen.create_text(120,68,text=settings.hour(datetime.datetime.now()), fill="#f2f2f2",font=("Segoe UI",34))
    screen.create_text(120,108,text=settings.day_line(),fill="#c8c2b4",font=("Segoe UI",13))
    screen.create_line(48,126,192,126,fill="#2a2a2a")
    screen.create_text(20,160,text="today",anchor="w",fill="#c8c2b4",font=("Segoe UI",14))
    screen.create_text(220,160,text=hc.today,anchor="e",fill="#f2f2f2",font=("Segoe UI",16))
    screen.create_line(20,180,220,180,fill="#2a2a2a")
    boxes.append((0,136,WIDTH,186,"today"))
    words = print3d.state
    ink = "#f2f2f2"
    if print3d.state == "printing" and print3d.percent != "":
        words = "printing " + print3d.percent
        ink = "#7ec8e3"
    if print3d.state == "no address" or print3d.state == "no printer" or print3d.state == "...":
        ink = "#c8c2b4"
    screen.create_text(20,214,text="printer",anchor="w",fill="#c8c2b4",font=("Segoe UI",14))
    screen.create_text(220,214,text=words,anchor="e",fill=ink,font=("Segoe UI",14))
    screen.create_line(20,234,220,234,fill="#2a2a2a")
    boxes.append((0,190,WIDTH,248,"printer"))
    screen.create_line(8,HEIGHT-PAGER_H,WIDTH-8,HEIGHT-PAGER_H,fill="#c8c2b4")
    mid = WIDTH // 2
    ay = HEIGHT-PAGER_H // 2
    screen.create_line(
        mid-28,ay-4,mid,ay+4,mid+28,ay-4,
        fill = "#f2f2f2",width=2,joinstyle="miter",capstyle="butt"
    )
    return boxes