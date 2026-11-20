import math
import json
import threading
import urllib.request
import tkinter as tk
import settings
WIDTH = 240
HEIGHT = 280
PAGER_H = 20
name = "..."
got_file = False
stamp = 0
shown_stamp = -1
pieces = []
pictures = []

def watch_fix():
    return "", ""

def find_point():
    lat,lon = watch_fix()
    if lat != "" and lon != "":
        return lat,lon,""
    if settings.lat != "" and settings.lon != "":
        return settings.lat,settings.lon,settings.city
    for row in settings.places:
        if row[0] == settings.country:
            return str(row[3]),str(row[4]),""
    return "","",""

def place_name(lat,lon,backup):
    if backup != "":
        return backup
    url = "https://geocoding-api.open-meteo.com/v1/reverse?latitude=" + str(lat) + "&longitude=" + str(lon) + "&count=1"
    try:
        with urllib.request.urlopen(url,timeout=20) as r:
            data = json.loads(r.read().decode())
        return data["results"][0]["name"]
    except Exception:
        if settings.country != "":
            return settings.country
        return "no place"

def save_map(lat,lon):
    global pieces
    zoom = 14
    n= 2**zoom
    lat_f = float(lat)
    lon_f = float(lon)
    x = (lon_f +180) / 360*n
    rad = lat_f *math.pi / 180
    y = (1-math.log(math.tan(rad)+1 / math.cos(rad))/math.pi) / 2*n
    px = x*256
    py = y*256
    left = px-120
    top = py - 100
    ix0 = int(left // 256)
    iy0 = int(top // 256)
    ix1 = int((left + 239)// 256)
    iy1 = int((top+199)//256)
    found = []
    for tx in range(ix0,ix1+1):
        for ty in range(iy0,iy1+1):
            if tx <0 or ty <0 or tx >= n or ty >= n:
                continue
            url = "https://tile.openstreetmap.org/" + str(zoom) + "/" + str(tx) + "/" + str(ty) + ".png"
            req = urllib.request.Request(url,headers={"User-Agent":"SmartWatchOS"})
            with urllib.request.urlopen(req, timeout=20) as r:
                data = r.read()
            file = "map_" + str(tx) + "_" + str(ty)+ ".png"
            with open(file, "wb") as f:
                f.write(data)
            sx = int(tx*256 - left)
            sy = int(ty*256 - top)
            found.append((file,sx,sy))
    pieces = found
def load():
    global name,got_file,stamp
    got_file = False
    lat,lon,backup = find_point()
    if lat == "" or lon == "":
        name = "no place"
        return
    name = place_name(lat,lon,backup)
    try:
        save_map(lat,lon)
        got_file=  True
        stamp = stamp+1
    except Exception:
        got_file = False

def load_later(done):
    def work():
        load()
        done()
    threading.Thread(target=work, daemon=True).start()

def cut(text):
    if len(text)>18:
        return text[:17] + "."
    return text

def show_screen(screen):
    global pictures,shown_stamp
    if got_file and shown_stamp != stamp:
        pictures = []
        for file,sx,sy in pieces:
            img = tk.PhotoImage(file=file)
            pictures.append((img,sx,sy))
        shown_stamp = stamp
    if got_file:
        for img,sx,sy in pictures:
            screen.create_image(sx,sy,image=img,anchor="nw")
        screen.create_oval(115, 95, 125, 105, fill="#7ec8e3", outline="#111111")
    screen.create_text(120,214,text=cut(name),fill="#111111", font=("Segoe UI",14))
    screen.create_line(8,HEIGHT-PAGER_H,WIDTH-8,HEIGHT-PAGER_H,fill= "#c8c2b4")
    mid = WIDTH//2
    ay = HEIGHT - PAGER_H //2
    screen.create_line(
        mid-28,ay-4,mid,ay+4,mid+28,ay-4,
        fill = "#f2f2f2",width=2,joinstyle="miter",capstyle="butt"
    )
    return []