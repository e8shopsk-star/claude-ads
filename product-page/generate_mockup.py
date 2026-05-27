"""Generate a pixel-accurate mockup of the auto/moto product page."""

from PIL import Image, ImageDraw, ImageFont
import os, math

W, H = 1440, 4200
RED    = (227, 28, 35)
RED_DK = (183, 20, 24)
BLACK  = (13, 13, 13)
G900   = (26, 26, 26)
G800   = (42, 42, 42)
G700   = (60, 60, 60)
G600   = (85, 85, 85)
G400   = (153, 153, 153)
G200   = (232, 232, 232)
WHITE  = (255, 255, 255)
GOLD   = (245, 166, 35)
GREEN  = (34, 197, 94)
BLUE   = (26, 79, 160)
PURPLE = (168, 85, 247)

img = Image.new("RGB", (W, H), BLACK)
d   = ImageDraw.Draw(img)

def try_font(size, bold=False):
    paths = [
        f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if bold else ''}.ttf",
        f"/usr/share/fonts/truetype/liberation/LiberationSans-{'Bold' if bold else 'Regular'}.ttf",
        "/usr/share/fonts/truetype/freefont/FreeSansBold.ttf",
    ]
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

F10  = try_font(10)
F11  = try_font(11)
F12  = try_font(12)
F13  = try_font(13)
F14  = try_font(14)
F15  = try_font(15)
F16  = try_font(16)
F18  = try_font(18)
F20  = try_font(20)
F24  = try_font(24)
F28  = try_font(28)
F32  = try_font(32)
F40  = try_font(40)
F48  = try_font(48)
F11B = try_font(11, True)
F12B = try_font(12, True)
F13B = try_font(13, True)
F14B = try_font(14, True)
F15B = try_font(15, True)
F16B = try_font(16, True)
F18B = try_font(18, True)
F20B = try_font(20, True)
F22B = try_font(22, True)
F24B = try_font(24, True)
F28B = try_font(28, True)
F32B = try_font(32, True)
F40B = try_font(40, True)
F48B = try_font(48, True)

def rect(xy, fill, radius=0):
    x0,y0,x1,y1 = xy
    if radius == 0:
        d.rectangle(xy, fill=fill)
    else:
        d.rounded_rectangle(xy, radius=radius, fill=fill)

def pill(xy, fill, text, color, font):
    d.rounded_rectangle(xy, radius=20, fill=fill)
    tw = d.textlength(text, font=font)
    cx = (xy[0]+xy[2])//2
    cy = (xy[1]+xy[3])//2
    d.text((cx - tw//2, cy - font.size//2), text, fill=color, font=font)

def center_text(x, y, text, font, fill, width=W):
    tw = d.textlength(text, font=font)
    d.text((x + (width - tw)//2, y), text, fill=fill, font=font)

def text(xy, t, font, fill):
    d.text(xy, t, fill=fill, font=font)

# ─────────────────────────────────────────────
# 1. TOPBAR
# ─────────────────────────────────────────────
rect([0,0,W,38], RED)
center_text(0, 10, "DOPRAVA ZADARMO od 49€  |  Doručenie do 2 pracovných dní  |  Vrátenie tovaru 30 dní zadarmo", F13B, WHITE)

# ─────────────────────────────────────────────
# 2. NAV
# ─────────────────────────────────────────────
rect([0,38,W,94], G900)
d.rectangle([0,93,W,94], fill=G800)
# logo
d.text((36,55), "MOTO", fill=WHITE, font=F24B)
lw = d.textlength("MOTO", font=F24B)
d.text((36+lw, 55), "WEAR", fill=RED, font=F24B)
# trust
for i,t in enumerate(["✓ Prémiová kvalita", "✓ 4.9/5 hodnotenie", "✓ 2 000+ zákazníkov"]):
    d.text((780 + i*190, 60), t, fill=G400, font=F12)
# cart button
d.rounded_rectangle([1320,50,1404,84], radius=8, fill=RED)
d.text((1334,60), "Košík", fill=WHITE, font=F14B)

# ─────────────────────────────────────────────
# 3. HERO
# ─────────────────────────────────────────────
hero_top = 110

# -- Product image (left) --
img_x0, img_y0 = 72, hero_top
img_x1, img_y1 = 660, hero_top + 610
d.rounded_rectangle([img_x0,img_y0,img_x1,img_y1], radius=16, fill=G900)

# gradient highlight at top
for i in range(100):
    alpha = int(40 * (1 - i/100))
    d.rectangle([img_x0, img_y0+i, img_x1, img_y0+i+1], fill=(227,28,35,alpha) if False else G900)

# t-shirt silhouette (polygon)
cx, cy = (img_x0+img_x1)//2, img_y0+320
s = 1.8
pts = [
    (cx-80*s, cy-120*s),(cx-130*s,cy-90*s),(cx-110*s,cy-55*s),
    (cx-80*s, cy-70*s),(cx-80*s, cy+70*s),(cx+80*s, cy+70*s),
    (cx+80*s, cy-70*s),(cx+110*s,cy-55*s),(cx+130*s,cy-90*s),(cx+80*s, cy-120*s),
    (cx+30*s, cy-135*s),(cx, cy-110*s),(cx-30*s, cy-135*s)
]
d.polygon(pts, fill=G800, outline=G700)
# collar
d.arc([cx-35,cy-200,cx+35,cy-150], 0, 180, fill=G700, width=3)
# MOTO text on shirt
tw = d.textlength("MOTO", font=F40B)
d.text((cx-tw//2, cy-60), "MOTO", fill=RED, font=F40B)
tw2 = d.textlength("RACING CO.", font=F16)
d.text((cx-tw2//2, cy-10), "RACING CO.", fill=G600, font=F16)
# speed line
d.line([cx-70,cy+30,cx+70,cy+30], fill=G700, width=2)
d.ellipse([cx-6,cy+44,cx+6,cy+56], fill=RED)

# badges
d.rounded_rectangle([img_x0+16,img_y0+16,img_x0+120,img_y0+42], radius=20, fill=RED)
d.text((img_x0+28,img_y0+23), "Nový dizajn", fill=WHITE, font=F12)
d.rounded_rectangle([img_x1-92,img_y0+16,img_x1-16,img_y0+42], radius=20, fill=GOLD)
d.text((img_x1-82,img_y0+23), "-25%", fill=BLACK, font=F13B)

# thumbnails
for i,emoji in enumerate(["👕","🏍","🔴","📦"]):
    tx = img_x0 + i*76
    ty = img_y1+16
    d.rounded_rectangle([tx,ty,tx+64,ty+64], radius=8,
                         fill=G800, outline=RED if i==0 else G800, width=2)
    d.text((tx+16, ty+14), emoji, fill=WHITE, font=F28)

# -- Product info (right) --
px = 760
py = hero_top

# category tag
d.rounded_rectangle([px,py,px+200,py+28], radius=14, fill=(60,8,8))
d.text((px+18,py+7), "Auto & Moto Oblečenie", fill=RED, font=F11)

# headline
py += 44
d.text((px,py),   "Tričko Racing Edition", fill=WHITE, font=F40B)
py += 52
d.text((px,py),   "pre Skutočných Jazdcov", fill=RED,   font=F40B)

# stars
py += 66
d.text((px, py), "★★★★★", fill=GOLD, font=F20)
sw = d.textlength("★★★★★", font=F20)
d.text((px+sw+10, py+2), "4.9", fill=WHITE, font=F16B)
d.text((px+sw+50, py+2), "(312 hodnotení)", fill=G400, font=F14)

# price
py += 40
d.text((px, py), "29,90 €", fill=WHITE, font=F48B)
pw = d.textlength("29,90 €", font=F48B)
d.text((px+pw+20, py+14), "39,90 €", fill=G400, font=F24)
d.rounded_rectangle([px+pw+160,py+14,px+pw+280,py+42], radius=12, fill=(10,40,20))
d.text((px+pw+174,py+20), "Ušetríš 10 €", fill=GREEN, font=F13B)

py += 66
d.text((px,py), "Vrátane DPH · Doprava od 49 € zadarmo", fill=G400, font=F13)

# Type picker
py += 36
d.text((px,py), "TYP OBLEČENIA", fill=G400, font=F11)
py += 22
for i,(lbl,active) in enumerate([("👕  Tričko",True),("🧥  Mikina  +20€",False)]):
    bx = px + i*200
    d.rounded_rectangle([bx,py,bx+180,py+42], radius=8,
                         fill=(60,8,8) if active else G900,
                         outline=RED if active else G800, width=2)
    d.text((bx+18, py+12), lbl, fill=WHITE, font=F14B if active else F14)

# Design picker
py += 60
d.text((px,py), "DIZAJN — Racing Edition", fill=G400, font=F11)
py += 22
designs = ["🏁 Racing","🔧 V8 Classic","🏍 Enduro","🇯🇵 JDM","💨 Drift"]
for i,lbl in enumerate(designs):
    bx = px + i*124
    active = i==0
    d.rounded_rectangle([bx,py,bx+114,py+36], radius=8,
                         fill=(60,8,8) if active else G900,
                         outline=RED if active else G800, width=2)
    d.text((bx+10,py+9), lbl, fill=WHITE, font=F13B if active else F13)

# Color picker
py += 54
d.text((px,py), "FARBA — Čierna", fill=G400, font=F11)
py += 22
colors = [(13,13,13),(58,58,58),(227,28,35),(245,245,245),(26,79,160)]
for i,c in enumerate(colors):
    cx2 = px + i*50
    d.ellipse([cx2,py,cx2+36,py+36], fill=c, outline=WHITE if i==0 else G700, width=3)

# Size picker
py += 54
d.text((px,py), "VEĽKOSŤ — M", fill=G400, font=F11)
py += 22
sizes = ["XS","S","M","L","XL","XXL","3XL"]
for i,sz in enumerate(sizes):
    bx = px + i*74
    active = sz == "M"
    out = sz == "3XL"
    fill = (60,8,8) if active else (G900 if not out else BLACK)
    brd  = RED if active else (G800 if not out else G700)
    d.rounded_rectangle([bx,py,bx+60,py+40], radius=8, fill=fill, outline=brd, width=2)
    d.text((bx+14,py+11), sz, fill=(G400 if out else WHITE),
           font=(F14B if active else F14))

# Urgency bar
py += 58
d.rounded_rectangle([px,py,px+610,py+42], radius=8, fill=(40,30,5), outline=(100,75,10), width=1)
d.ellipse([px+14,py+17,px+22,py+25], fill=GOLD)
d.text((px+34,py+12), "🔥  Iba 7 kusov na sklade v tejto veľkosti — 15 ľudí si prezerá", fill=GOLD, font=F13B)

# CTA button
py += 60
d.rounded_rectangle([px,py,px+490,py+58], radius=10, fill=RED)
lbl = "🛒  Pridať do košíka  —  29,90 €"
tw = d.textlength(lbl, font=F18B)
d.text((px + (490-tw)//2, py+18), lbl, fill=WHITE, font=F18B)
d.rounded_rectangle([px+500,py,px+556,py+58], radius=10, fill=G800)
d.text((px+516,py+18), "♡", fill=WHITE, font=F20)

# Trust pills
py += 76
trust = ["🚚 Doprava od 49€ zadarmo","↩️ 30 dní vrátenie","🔒 Bezpečná platba","🏭 Made in EU"]
for i,t in enumerate(trust):
    tw = d.textlength(t, font=F12)
    bx = px + sum(d.textlength(trust[j],font=F12)+48 for j in range(i))
    bx = int(bx)
    d.rounded_rectangle([bx,py,bx+int(tw)+28,py+30], radius=15, fill=G900, outline=G800, width=1)
    d.text((bx+10,py+7), t, fill=G400, font=F12)

# ─────────────────────────────────────────────
# 4. SOCIAL PROOF BAR
# ─────────────────────────────────────────────
spbar_y = hero_top + 750
rect([0,spbar_y,W,spbar_y+90], G900)
d.rectangle([0,spbar_y,W,spbar_y+1], fill=G800)
d.rectangle([0,spbar_y+89,W,spbar_y+90], fill=G800)

stats = [("2 000+","Spokojných zákazníkov"),("4.9★","Priemerné hodnotenie"),
         ("48h","Doručenie po SR/ČR"),("100%","Bavlna prémiová"),("30 dní","Vrátenie zadarmo")]
col_w = W // len(stats)
for i,(num,lbl) in enumerate(stats):
    cx3 = i*col_w + col_w//2
    nw = d.textlength(num, font=F28B)
    d.text((cx3-nw//2, spbar_y+12), num, fill=WHITE, font=F28B)
    lw2 = d.textlength(lbl, font=F11)
    d.text((cx3-lw2//2, spbar_y+52), lbl, fill=G400, font=F11)
    if i < len(stats)-1:
        d.line([i*col_w+col_w, spbar_y+20, i*col_w+col_w, spbar_y+70], fill=G800, width=1)

# ─────────────────────────────────────────────
# 5. FEATURES SECTION
# ─────────────────────────────────────────────
sec_y = spbar_y + 120
center_text(0, sec_y, "PREČO MOTOWEAR?", F12B, RED)
center_text(0, sec_y+26, "Kvalita, Ktorú Pocítiš Na Koži", F40B, WHITE)

feats = [
    ("🧵","220g/m² Prémiová Bavlna","Ťažká gramáž, ktorá nepriepúšťa\na nekrčí sa. Komfort celý deň."),
    ("🎨","DTG Tlač — Farby Vydržia","Odolná voči praniu. Bez praskania\nani po 50+ praní."),
    ("📐","Strih Pre Aktívny Pohyb","Anatómický strih nezviazuje\nramená pri jazde ani garáži."),
    ("🌍","Vyrobené V Európe","Produkcia v EU — spravodlivá mzda,\ncertifikát GOTS."),
    ("♻️","Udržateľná Výroba","Organická bavlna, šetrné farby,\nrecyklovaný obal."),
    ("🏁","Exkluzívne Dizajny","Každý vzor kreslí skutočný jazdec.\nLimitované edície."),
]
sec_y += 90
card_w = (W - 144) // 3
for i,(_icon,title,desc) in enumerate(feats):
    col = i % 3
    row = i // 3
    cx4 = 72 + col*(card_w+24)
    cy4 = sec_y + row*200
    d.rounded_rectangle([cx4,cy4,cx4+card_w,cy4+180], radius=14, fill=G900, outline=G800, width=1)
    d.text((cx4+22, cy4+20), _icon, fill=WHITE, font=F32)
    d.text((cx4+22, cy4+68), title, fill=WHITE, font=F15B)
    for j,line in enumerate(desc.split("\n")):
        d.text((cx4+22, cy4+96+j*20), line, fill=G400, font=F13)

# ─────────────────────────────────────────────
# 6. DESIGNS GRID
# ─────────────────────────────────────────────
dg_y = sec_y + 430
center_text(0, dg_y, "KOLEKCIA 2025", F12B, RED)
center_text(0, dg_y+26, "Vyber Si Svoj Štýl", F40B, WHITE)

designs_data = [
    ("🏁","Racing Edition","od 29,90 €","Bestseller", GOLD, (40,30,5)),
    ("🔧","V8 Classic Garage","od 29,90 €","Nové", RED,(50,8,8)),
    ("🏍","Enduro Beast","od 29,90 €","Bestseller",GOLD,(40,30,5)),
    ("🇯🇵","JDM Legend","od 29,90 €","Limitovaná",PURPLE,(30,10,50)),
    ("💨","Drift King","od 29,90 €","Nové",RED,(50,8,8)),
    ("🏆","Podium Edition","od 34,90 €","Limitovaná",PURPLE,(30,10,50)),
    ("⚡","Electric Speed","od 29,90 €","Nové",RED,(50,8,8)),
    ("🔥","Hell Rider","od 29,90 €","Bestseller",GOLD,(40,30,5)),
]
dg_y += 72
card_dw = (W - 144 - 3*16) // 4
for i,(em,name,price,badge,bc,bfill) in enumerate(designs_data):
    col = i % 4; row = i // 4
    cx5 = 72 + col*(card_dw+16)
    cy5 = dg_y + row*(card_dw+70)
    d.rounded_rectangle([cx5,cy5,cx5+card_dw,cy5+card_dw+76], radius=14, fill=G900, outline=G800, width=1)
    # preview area
    d.rounded_rectangle([cx5+2,cy5+2,cx5+card_dw-2,cy5+card_dw-2], radius=12, fill=G800)
    d.text((cx5+card_dw//2-20, cy5+card_dw//2-28), em, fill=WHITE, font=F48)
    # info
    d.rounded_rectangle([cx5+12,cy5+card_dw+8,cx5+12+80,cy5+card_dw+26], radius=10, fill=bfill)
    d.text((cx5+18,cy5+card_dw+10), badge, fill=bc, font=F11)
    d.text((cx5+12,cy5+card_dw+32), name, fill=WHITE, font=F14B)
    d.text((cx5+12,cy5+card_dw+54), price, fill=RED, font=F16B)

# ─────────────────────────────────────────────
# 7. REVIEWS
# ─────────────────────────────────────────────
rev_y = dg_y + 2*(card_dw+70) + 80
rect([0,rev_y,W,rev_y+720], G900)
d.rectangle([0,rev_y,W,rev_y+1], fill=G800)
center_text(0, rev_y+24, "ZÁKAZNÍCI HOVORIA", F12B, RED)
center_text(0, rev_y+50, "312 Hodnotení Od Skutočných Jazdcov", F32B, WHITE)

# big score
d.text((72, rev_y+110), "4.9", fill=WHITE, font=F48B)
d.text((200, rev_y+114), "★★★★★", fill=GOLD, font=F28B)
d.text((200, rev_y+156), "z 5 — 97% by odporučilo", fill=G400, font=F14)

reviews = [
    ("MK","Martin K.","Verifikovaný zákazník · Bratislava",RED,
     "Konečne tričko, ktoré skutočne sedí pod kusom. Strih perfektný,\nnepúta sa pri pohybe. Potlač vydržala 3 mesiace.","Racing Edition · L"),
    ("PH","Petra H.","Verifikovaná zákazníčka · Košice",BLUE,
     "Kúpila som mikinu Enduro Beast pre priateľa. Bol nadšený —\nkvalita látky je iná liga. Doručenie prišlo za 1 deň.","Enduro Beast Mikina · XL"),
    ("TO","Tomáš O.","Verifikovaný zákazník · Žilina",(168,85,247),
     "Objednal som V8 Classic — dizajn presne taký ako na fotkách,\nfarby sýte. Gramáž tričká je fakt cítiť. Vrelo odporúčam.","V8 Classic · M"),
    ("JN","Jakub N.","Verifikovaný zákazník · Praha",GREEN,
     "3. objednávka a stále top. Zákaznícky servis riešil výmenu\nveľkosti bez problémov. Go-to shop na auto oblečenie.","JDM Legend · S"),
    ("LF","Lucia F.","Verifikovaná zákazníčka · Banská Bystrica",(245,158,35),
     "Kúpila som ako darček. Kamarát jazdí na Endurom a bol\ntotálne prekvapený kvalitou. Lepší strih ako drahé značky.","Enduro Beast · M"),
    ("RS","Radovan S.","Verifikovaný zákazník · Trenčín",RED,
     "Drifter od srdca — Drift King dizajn je presne to čo som hľadal.\nStrih slim fit ale nie tesný. Beriem mikinu na zimu.","Drift King · L"),
]
r_card_w = (W - 144 - 2*20) // 3
for i,(init,name,meta,avcol,text_body,prod) in enumerate(reviews):
    col = i % 3; row = i // 3
    rx = 72 + col*(r_card_w+20)
    ry = rev_y + 210 + row*230
    d.rounded_rectangle([rx,ry,rx+r_card_w,ry+210], radius=14, fill=BLACK, outline=G800, width=1)
    # avatar
    d.ellipse([rx+18,ry+18,rx+60,ry+60], fill=avcol)
    iw = d.textlength(init, font=F16B)
    d.text((rx+38-iw//2, ry+32), init, fill=WHITE, font=F16B)
    d.text((rx+72,ry+22), name, fill=WHITE, font=F14B)
    d.text((rx+72,ry+42), meta, fill=G400, font=F11)
    d.text((rx+18,ry+74), "★★★★★", fill=GOLD, font=F14)
    for j,line in enumerate(text_body.split("\n")):
        d.text((rx+18,ry+100+j*20), line, fill=G400, font=F13)
    d.line([rx+18,ry+155,rx+r_card_w-18,ry+155], fill=G800, width=1)
    d.text((rx+18,ry+164), f"📦 {prod}", fill=G600, font=F12)
    d.text((rx+r_card_w-170,ry+164), "✓ Overená kúpa", fill=GREEN, font=F12)

# ─────────────────────────────────────────────
# 8. SECOND CTA BLOCK
# ─────────────────────────────────────────────
cta2_y = rev_y + 770
d.rounded_rectangle([320,cta2_y,W-320,cta2_y+240], radius=20, fill=(26,8,8), outline=(80,20,20), width=1)
center_text(320, cta2_y+28, "🏁", F40B, WHITE, W-640)
center_text(320, cta2_y+80, "Objednaj Dnes. Jazdi Štýlovo Zajtra.", F32B, WHITE, W-640)
center_text(320, cta2_y+128, "Doprava zadarmo od 49 €  ·  Doručenie do 2 dní  ·  Vrátenie 30 dní", F14, G400, W-640)
btn_w = 360
btn_x = W//2 - btn_w//2
d.rounded_rectangle([btn_x,cta2_y+160,btn_x+btn_w,cta2_y+206], radius=10, fill=RED)
lbl2 = "Vybrať Produkt — od 29,90 €"
tw2b = d.textlength(lbl2, font=F16B)
d.text((btn_x+(btn_w-tw2b)//2, cta2_y+175), lbl2, fill=WHITE, font=F16B)
center_text(0, cta2_y+216, "Visa · MasterCard · PayPal · Dobierka", F12, G600)

# ─────────────────────────────────────────────
# 9. FOOTER
# ─────────────────────────────────────────────
foot_y = cta2_y + 280
rect([0,foot_y,W,H], G900)
d.rectangle([0,foot_y,W,foot_y+1], fill=G800)
ft = ["🔒 SSL Šifrovaná platba","🚚 Doprava od 49€ zadarmo","↩️ 30-dňové vrátenie","🏭 Made in EU","💳 Visa · MasterCard · PayPal"]
total_w = sum(d.textlength(t,font=F13)+48 for t in ft) - 20
sx = (W - total_w) // 2
for t in ft:
    tw3 = d.textlength(t,font=F13)
    d.rounded_rectangle([sx-10,foot_y+26,sx+tw3+16,foot_y+52], radius=14, fill=G800, outline=G700, width=1)
    d.text((sx,foot_y+32), t, fill=G400, font=F13)
    sx += tw3+48

center_text(0, foot_y+72, "© 2025 MOTOWEAR s.r.o. · Všetky práva vyhradené", F12, G600)
links = ["Obchodné podmienky","Ochrana osobných údajov","Reklamácia","Kontakt"]
lx = W//2 - 300
for lnk in links:
    lw3 = d.textlength(lnk, font=F12)
    d.text((lx,foot_y+96), lnk, fill=G600, font=F12)
    lx += lw3 + 32

# ─────────────────────────────────────────────
# CROP to actual content height and save
# ─────────────────────────────────────────────
actual_h = foot_y + 130
img_cropped = img.crop((0, 0, W, actual_h))
out_path = "/home/user/claude-ads/product-page/preview.png"
img_cropped.save(out_path, "PNG", optimize=True)
print(f"Saved: {out_path} ({W}x{actual_h}px)")
