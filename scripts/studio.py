"""Draw the two profile banners with the Python standard library."""
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parents[1]


def draw(day):
    rng = Random(23)
    pick = rng.choice
    rand = rng.randrange
    theme = "light" if day else "dark"
    sky = ("76c5e1", "ffdcad", "ff9978") if day else ("261e5b", "8051ad", "fd827d")
    ink, wall, edge, rim = ("362e49", "81546a", "bd746d", "ffce8b") if day else (
        "100f26", "262046", "503366", "f58e81")
    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="432" viewBox="0 0 360 108" shape-rendering="crispEdges" role="img" aria-labelledby="title">
  <title id="title">Siddhartha’s desk overlooking Paris at {"sunrise" if day else "dusk"}</title>
  <defs>
    <linearGradient id="sky" x2="0" y2="1">
      <stop stop-color="#{sky[0]}"/><stop offset=".62" stop-color="#{sky[1]}"/><stop offset="1" stop-color="#{sky[2]}"/>
    </linearGradient>
    <radialGradient id="glow"><stop stop-color="#ffd78a" stop-opacity=".6"/><stop offset="1" stop-color="#ff9877" stop-opacity="0"/></radialGradient>
  </defs>
  <style>
    @media (prefers-reduced-motion:no-preference) {{
      .lights {{animation:blink 4s ease-in-out infinite alternate}}
      .steam {{animation:rise 3s ease-out infinite}}
      .cursor {{animation:blink 1s steps(2) infinite alternate}}
      .rain {{animation:fall 1.8s linear infinite}}
    }}
    @keyframes blink {{to {{opacity:.15}}}}
    @keyframes rise {{to {{transform:translate(1px,-5px);opacity:0}}}}
    @keyframes fall {{from {{transform:translate(3px,-10px);opacity:0}} 50% {{opacity:.35}} to {{transform:translate(-3px,10px);opacity:0}}}}
  </style>
  <rect width="360" height="86" fill="url(#sky)"/>''']

    def box(x, y, w, h, color):
        out.append(f'<path fill="#{color}" d="M{x} {y}h{w}v{h}h-{w}z"/>')

    def group(name):
        out.append(f'<g class="{name}">')

    def end():
        out.append('</g>')

    def glow(x, y, r):
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#glow)"/>')

    def sprite(x, y, rows, colors):
        for j, row in enumerate(rows):
            for i, key in enumerate(row):
                if key != '.':
                    box(x+i, y+j, 1, 1, colors[key])

    # Window, sky and distant rooftops
    glow(119, 31, 40)
    for i, w in enumerate([8,12,14,16,18,18,20,20,20,20,20,20,18,18,16,14,12,8]):
        box(119-w//2, 22+i, w, 1, "fff6ce")
    group("lights")
    for _ in range(53):
        box(rand(14,290), rand(0,39), 1, 1, "fff2ca")
    end()
    for _ in range(16):
        x, y = rand(0,260), rand(8,50)
        for j in range(5):
            box(x+rand(-9,9), y+j, rand(6,33), 1, pick(sky[1:]) if day else pick(["aa64ac","c876ad","f89a99"]))
    for layer, color in enumerate(("cf8484","975876","583d63") if day else ("975091","5d4081","35295f")):
        x = 0
        while x < 298:
            w, y = rand(7,18), rand(47,60)+layer*9
            box(x,y,w,85-y,color)
            box(x+2,y-2,w-4,2,color)
            box(x+3,y-5,2,4,color)
            for i in range(x+2,x+w-1,4):
                for j in range(y+2,81,5):
                    if rand(3)==0:
                        box(i,j,2,2,pick([rim,"ffc284","eb8190"]))
            x += w
    # Eiffel Tower, lattice and beacon
    tower = "633c61" if day else "352045"
    for j in range(59):
        dx = 1 + j*j*j//12500
        for sign in (-1,1):
            box(74+sign*dx-1,14+j,3,1,tower)
            if j%4==0:
                box(74+sign*dx,14+j,1,1,"ffca82")
        if j<48 and j%4==0:
            box(74-dx,14+j,2*dx,1,tower)
    for y,w in [(19,4),(40,10),(55,18),(63,26)]:
        box(74-w//2,y,w,3,tower)
        box(74-w//2,y,w,1,rim)
    box(74,9,1,9,tower)
    group("lights")
    box(74,9,1,1,"fff4b7")
    end()
    if not day:
        group("rain")
        for _ in range(85):
            x,y = rand(21,295),rand(0,77)
            box(x,y,1,2,"d6b3ff")
            box(x-1,y+2,1,2,"d6b3ff")
        end()
    for x in (20,148,280):
        box(x,0,6,85,ink)
        box(x+6,0,1,85,edge)
    box(0,0,20,86,wall)
    box(286,0,74,86,wall)
    box(0,81,360,5,ink)
    box(0,81,360,1,rim)
    # Books, shelf and hanging lamp
    for x in range(313,359,6):
        h = rand(10,21)
        c = pick([edge,ink,"94506a","476080"])
        box(x,33-h,5,h,c)
        box(x,36-h,5,1,rim)
    box(302,33,58,4,ink)
    box(302,33,58,1,edge)
    box(294,0,2,18,ink)
    glow(295,26,28)
    box(292,21,6,5,"fff5b4")
    for j in range(8):
        box(291-j,15+j,8+j*2,1,ink)
    box(284,23,22,1,"ffb65f")
    # Walnut desktop
    box(0,86,360,22,ink)
    box(0,86,360,11,edge)
    box(0,86,360,1,rim)
    for _ in range(65):
        box(rand(360),rand(87,97),rand(3,28),1,pick([wall,rim,edge]))
    box(0,97,360,2,wall)
    box(0,98,360,1,rim)

    def plant(x,y,size):
        for _ in range(size):
            slope = rand(-12,13)
            for i in range(rand(size//2,size)):
                box(x+i*slope//10,y-i,3 if i<size//2 else 4,2,
                    pick([ink,"23505b","39777a"]) if day else pick([ink,"19334f","265169"]))
        box(x-9,y,18,12,wall)
        box(x-10,y,20,3,ink)
        box(x-9,y,3,12,edge)
        box(x-10,y,20,1,rim)

    plant(19,77,39)
    plant(339,76,23)
    # Code editors
    for x,y,w,h in [(160,42,44,37),(206,33,68,46)]:
        box(x+w//2-3,y+h,6,8,ink)
        box(x+w//2-12,85,24,2,ink)
        box(x,y,w,h,ink)
        box(x,y,w,1,rim)
        box(x+2,y+2,w-4,h-5,"18203c")
        box(x+2,y+2,w-4,4,"334268")
        for i,c in enumerate(["ff7988","ffbe70","61d7bc"]):
            box(x+4+i*3,y+3,2,2,c)
        box(x+4,y+7,5,h-12,"26355b")
        for j in range(y+8,y+h-5,3):
            start = x+11+rand(4)*2
            for _ in range(rand(2,6)):
                length = rand(2,10)
                if start+length>x+w-4:
                    break
                box(start,j,length,1,pick(["84e8eb","b19cff","ff8aaf","658ac8","ffd695"]))
                start += length+2
        group("cursor")
        box(x+12,y+h-5,4,1,"80ffed")
        end()
    box(175,89,87,5,ink)
    for i in range(16):
        box(177+i*5,90,4,1,"7198b9")
    # Coffee
    box(135,80,6,7,ink)
    box(136,82,3,3,edge)
    box(125,78,12,11,ink)
    box(125,78,12,2,"ffd09e")
    box(126,80,3,8,"bb6572")
    group("steam")
    for i in range(7):
        box(131+i//3%2,69+i,1,1,"fff0d3")
    end()
    # Sleeping ginger cat
    sprite(68,78,[
        "..a...a.....aaaaaaa...",
        "..aa.aa...aabbabbabaa.",
        ".abbbbbaaabbbabbbabbba",
        ".abbbbbbbbbbbbbbbbbbbb",
        "abccbccbbbbbbbbbbbaabb",
        "abbbdbbbbbbbbbbaaaabbb",
        ".addddddddaaaaaaaaaaa.",
        "....ccccccccccccccc..."],
        dict(a="c5694a",b="ffac62",c=ink,d="ffe4b3"))
    # Seated developer, headphones and chair
    for x,y,w,h,c in [
        (259,79,34,11,ink),(254,84,20,7,"bd655f"),(256,84,14,2,rim),
        (269,76,13,14,wall),(277,65,28,25,ink),(275,70,6,16,edge),
        (282,58,14,12,"9b525c"),(276,44,23,19,"ce7461"),(274,54,4,5,rim),
        (276,51,2,10,rim),(276,40,26,10,ink),(280,36,19,6,ink),
        (286,34,8,3,ink),(273,44,7,5,ink),(286,46,18,17,ink),
        (302,43,4,14,ink),(297,61,5,5,ink),(284,38,10,2,"686298"),
        (292,39,3,15,"686298"),(289,49,10,12,wall),(290,50,8,10,"51729d"),
        (292,52,5,6,"71e5ee"),(293,53,4,4,ink),(277,51,10,1,ink),
        (278,52,4,2,"8de5fa"),(281,66,21,3,edge),(284,69,21,4,wall),
        (288,74,32,34,ink),(292,70,24,6,ink),(289,75,3,24,edge),
        (293,72,21,1,edge),(296,76,18,21,wall),(296,95,18,3,ink),
        (281,96,12,4,ink),(282,99,4,9,ink)]:
        box(x,y,w,h,c)
    out.append('</svg>')
    (ROOT / f'assets/studio-{theme}.svg').write_text('\n'.join(out)+'\n')


if __name__ == '__main__':
    for light in (False, True):
        draw(light)
