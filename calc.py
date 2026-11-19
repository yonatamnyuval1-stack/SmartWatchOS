WIDTH = 240
HEIGHT = 280
PAGER_H = 20
shown = "0"
stored = ""
op = ""
fresh = False

def tidy(n):
    n = round(n,8)
    text = str(n)
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    if text == "" or text == "-":
        text = "0"
    if len(text) > 12:
        text = text[:12]
    return text

def equals():
    global shown,stored,op,fresh
    if op == "" or stored == "":
        return
    a = float(stored)
    b = float(shown)
    if op == "+":
        n = a+b
    elif op == "-":
        n = a-b
    elif op == "*":
        n = a*b
    else:
        if b == 0:
            shown = "err"
            stored = ""
            op = ""
            fresh = True
            return
        n = a/b
    shown = tidy(n)
    stored = ""
    op = ""
    fresh = True

def press(name):
    global shown,stored,op,fresh
    if name == "C":
        shown = "0"
        stored = ""
        op  =""
        fresh = False
        return
    if name == ".":
        if fresh or shown == "err":
            shown="0."
            fresh=False
            return
        if "." in shown:
            return
        shown = shown+"."
        return
    if name in "0123456789":
        if fresh or shown == "0" or shown == "err":
            shown = name
            fresh = False
            return
        shown = shown + name
        return
    if name == "+" or name == "-" or name == "*" or name == "/":
        if op != "" and stored != "" and fresh == False:
            equals()
            if shown =="err":
                return
        stored = shown
        op = name
        fresh = True
        return
    if name == "=":
        equals()

def ink(name):
    if name == "C":
        return "#c8c2b4"
    if name == "+" or name == "-" or name == "*" or name == "/" or name == "=":
        return "#7ec8e3"
    return "#f2f2f2"

def label(name):
    if name == "/":
        return "÷"
    if name == "*":
        return "×"
    return name

def show_screen(screen):
    boxes = []
    size = 26
    if len(shown)>9:
        size = 18
    screen.create_text(226,28,text= shown,anchor="e",fill="#f2f2f2",font=("Segoe UI",size))
    screen.create_line(16,46,224,46,fill="#2a2a2a")
    rows = [
        ["C", "/", "*", "-"],
        ["7", "8", "9", "+"],
        ["4", "5", "6", "="],
        ["1", "2", "3", "."],
    ]
    y = 52
    for row in rows:
        x=8
        for name in row:
            screen.create_rectangle(x,y,x+52,y+36,outline="#2a2a2a",width=2)
            screen.create_text(x+26, y+18, text=label(name), fill=ink(name), font=("Segoe UI", 16))
            boxes.append((x,y,x+52,y+36,name))
            x = x+58
        y = y+40
    screen.create_rectangle(8, y, 234, y+36, outline="#2a2a2a", width=2)
    screen.create_text(121,y+18,text="0",fill="#f2f2f2",font=("Segoe UI",16))
    boxes.append((8,y,234,y+36,"0"))
    screen.create_line(8, HEIGHT-PAGER_H,WIDTH,HEIGHT-PAGER_H,fill="#c8c2b4")
    mid = WIDTH // 2
    ay = HEIGHT-PAGER_H//2
    screen.create_line(
        mid-28,ay-4,mid,ay+4,mid+28,ay-4,
        fill="#f2f2f2",width=2,joinstyle="miter",capstyle="butt"
    )
    return boxes