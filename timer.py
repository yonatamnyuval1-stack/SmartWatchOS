import time
WIDTH = 240
HEIGHT = 280
PAGER_H = 20
hours = 0
mins = 0
secs = 0
end = 0
saved = 0

def two(n):
    if n <10:
        return "0" + str(n)
    return str(n)

def picked():
    return hours*3600 + mins*60 +secs

def left():
    if end > time.time():
        return int(end-time.time())
    if end == 0 and saved >0:
        return saved
    if end == 0:
        return picked()
    return 0

def clock():
    n = left()
    h = n // 3600
    m = (n % 3600) // 60
    s = n % 60
    return str(h) + ":" + two(m) + ":" + two(s)

def mark():
    if end > time.time():
        return ""
    if end != 0:
        return "done"
    if saved>0:
        return "paused"
    return ""

def bump(name):
    global hours,mins,secs,end,saved
    if end > time.time():
        return
    end = 0
    saved = 0
    if name == "h+" and hours <99:
        hours = hours+1
    if name == "h-" and hours > 0:
        hours = hours-1
    if name == "m+" and mins <59:
        mins = mins+1
    if name == "m-" and mins > 0:
        mins = mins-1
    if name == "s+" and secs <59:
        secs = secs + 1
    if name == "s-" and secs > 0:
        secs = secs-1
    
def column(screen,boxes,x,kind,number):
    screen.create_text(x,112,text=kind,fill="#c8c2b4",font=("Segoe UI",11))
    screen.create_text(x,136,text="+",fill="#f2f2f2",font=("Segoe UI",16))
    boxes.append((x-22,122,x+22,150,kind+"+"))
    screen.create_text(x,172,text=two(number),fill="#f2f2f2",font=("Segoe UI",18))
    screen.create_text(x,206,text="-",fill="#f2f2f2",font=("Segoe UI",16))
    boxes.append((x-22, 192, x+22, 220, kind + "-"))

def press(name):
    global end,saved
    if name != "go":
        bump(name)
        return
    if end > time.time():
        saved= int(end-time.time())
        if saved <1:
            end = time.time()
            saved = 0
            return
        end = 0
        return
    if end == 0 and saved >0:
        end = time.time()+saved
        return
    total = picked()
    if total <1:
        return
    saved = total
    end = time.time() + saved
def show_screen(screen):
    boxes = []
    screen.create_text(120,52,text=clock(),fill= "#f2f2f2",font=("Segoe UI",32))
    screen.create_text(120,86,text=mark(),fill="#c8c2b4",font=("Segoe UI",13))
    x = 16
    if end <= time.time():
        column(screen,boxes,48,"h",hours)
        column(screen,boxes,120,"m",mins)
        column(screen,boxes,192,"s",secs)
        word = "start"
        ink = "#f2f2f2"
        line = "#1c1c1c"
        if saved >0:
            ink = "#7ec8e3"
            line = "#7ec8e3"
    else:
        word= "pause"
        ink = "#7ec8e3"
        line = "#7ec8e3"
    screen.create_rectangle(16,224,224,250,outline=line,width=2)
    screen.create_text(120, 237, text=word, fill=ink, font=("Segoe UI", 14))
    screen.create_line(8, HEIGHT-PAGER_H,WIDTH-8,HEIGHT-PAGER_H,fill="#c8c2b4")
    boxes.append((16,224,224,250,"go"))
    mid = WIDTH // 2
    ay = HEIGHT-PAGER_H//2
    screen.create_line(
        mid-28,ay-4,mid,ay+4,mid+28,ay-4,
        fill="#f2f2f2",width= 2,joinstyle="miter",capstyle="butt"
    )
    return boxes