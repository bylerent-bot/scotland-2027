"""Builds index.html from the DAYS list below. Edit the words here, then run: python3 build.py"""
import json, html
C = json.load(open("credits.json"))
E = html.escape
URL = "https://bylerent-bot.github.io/scotland-2027/"
THIRL = "https://www.celticcastles.com/castles/thirlestane-castle/"
HOUSE = "https://www.airbnb.com/rooms/50745622?check_in=2027-02-26&check_out=2027-02-28&adults=8&children=2"
FLY = "https://www.google.com/travel/flights?q=Flights%20from%20{}%20to%20EDI%20on%202027-02-19%20through%202027-02-28&curr=USD"
HES = "https://www.historicenvironment.scot/visit-a-place/places/"
# day, date, title, one line, [(photo, label, link)]
DAYS = [
 ("Fri", "Feb 19", "Fly overnight", "Everyone connects in Newark and lands together.", []),
 ("Sat", "Feb 20", "Arrive at the castle", "Land 7:55 AM. Groceries, then a 50-minute drive.", [("th_drive", "Thirlestane Castle", THIRL)]),
 ("Sun", "Feb 21", "Castle grounds and Lauder", "Sleep in. Town is a 15-minute walk.", [("lauder", "Lauder", "https://en.wikipedia.org/wiki/Lauder")]),
 ("Mon", "Feb 22", "Falconry and archery", "Arranged through the castle, if running in February.", [("hawk2", "Castle activities", THIRL)]),
 ("Tue", "Feb 23", "Melrose Abbey", "20 minutes away, with lunch in town.", [("melrose", "Melrose Abbey", HES + "melrose-abbey/")]),
 ("Wed", "Feb 24", "North Berwick", "The coast, 50 minutes away.", [("beach", "North Berwick", "https://en.wikipedia.org/wiki/North_Berwick"), ("seabird", "Scottish Seabird Centre", "https://www.seabird.org/plan-your-visit"), ("tantallon", "Tantallon Castle", HES + "tantallon-castle/")]),
 ("Thu", "Feb 25", "Free day", "Highland games if available. Dinner cooked at the castle.", [("th_b", "Thirlestane Castle", THIRL)]),
 ("Fri", "Feb 26", "Rosslyn Chapel, then Edinburgh", "Check in at the house and return the vehicles.", [("rosslyn", "Rosslyn Chapel", "https://www.rosslynchapel.com/"), ("arthur", "Holyrood Park, near the house", "https://en.wikipedia.org/wiki/Holyrood_Park")]),
 ("Sat", "Feb 27", "Edinburgh", "Castle at 9:30, the Royal Mile, then the museum or Camera Obscura.", [("edcastle", "Edinburgh Castle", "https://www.edinburghcastle.scot/"), ("mile", "Royal Mile", "https://en.wikipedia.org/wiki/Royal_Mile"), ("museum", "National Museum of Scotland", "https://www.nms.ac.uk/national-museum-of-scotland"), ("camera", "Camera Obscura", "https://www.camera-obscura.co.uk/")]),
 ("Sun", "Feb 28", "Fly home", "Leave Edinburgh 9:25 AM.", []),
]
def shot(p, label, link):
    return f'<a class="shot" href="{E(link)}" target="_blank" rel="noopener"><img src="img/{p}.jpg" alt="{E(label)}" width="960" height="640" loading="lazy"><span>{E(label)}</span></a>'
days = "".join(
 f'<section class="day"><p class="date"><b>{d}</b> {dt}</p><div><h2>{E(t)}</h2><p>{E(l)}</p>'
 + (f'<div class="shots n{len(ph)}">' + "".join(shot(*x) for x in ph) + "</div>" if ph else "") + "</div></section>"
 for d, dt, t, l, ph in DAYS)
used = ["th_a"] + [x[0] for d in DAYS for x in d[4]]
cred = "".join(f'<li><a href="{E(C[k]["page"])}">{E(C[k]["by"])}</a>, {E(C[k]["lic"])}</li>' for k in used)
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Scotland, February 2027</title>
<meta property="og:title" content="Scotland, February 19 to 28"><meta property="og:description" content="Six nights in a castle, two in Edinburgh"><meta property="og:image" content="{URL}img/share.jpg"><meta property="og:url" content="{URL}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">
<style>
:root{{--ink:#1d2a30;--soft:#586870;--line:#d5dcdf;--red:#94402f;--bg:#f5f7f7}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.45 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;-webkit-text-size-adjust:100%}}
a{{color:var(--red)}}img{{display:block;width:100%;height:auto}}p{{margin:0}}
main,.head{{max-width:760px;margin:0 auto;padding:0 20px}}
.hero{{height:min(42vh,440px);object-fit:cover;object-position:50% 40%}}
.head{{padding-top:22px;padding-bottom:6px}}h1{{font-size:clamp(30px,8vw,44px);line-height:1.08;letter-spacing:-.02em;margin:0 0 6px}}
.head p,.day p{{color:var(--soft)}}
dl{{margin:20px 0 8px;border-top:1px solid var(--line)}}dl div{{display:grid;grid-template-columns:92px 1fr;padding:12px 0;border-bottom:1px solid var(--line)}}
dt{{color:var(--soft)}}dd{{margin:0}}dd a{{font-weight:600}}
.day{{display:grid;grid-template-columns:64px 1fr;gap:12px;padding:24px 0;border-bottom:1px solid var(--line)}}
.day .date{{font-size:15px;line-height:1.3;padding-top:3px}}.date b{{display:block;color:var(--red);font-size:17px}}
h2{{font-size:21px;line-height:1.2;margin:0 0 3px}}
.shots{{display:grid;gap:10px;margin-top:12px}}.n2,.n4{{grid-template-columns:1fr 1fr}}.n3{{grid-template-columns:1fr 1fr}}.n3 .shot:first-child{{grid-column:1/-1}}
.shot{{display:block;text-decoration:none;font-weight:600;font-size:15px;line-height:1.25}}.shot img{{border-radius:8px;aspect-ratio:3/2;object-fit:cover}}.shot span{{display:block;padding:7px 0 2px;text-decoration:underline;text-underline-offset:3px}}
a:focus-visible{{outline:3px solid var(--red);outline-offset:3px}}
details{{padding:22px 0 40px;color:var(--soft);font-size:14px}}summary{{cursor:pointer;padding:6px 0}}ul{{padding-left:18px}}
</style></head><body>
<img class="hero" src="img/th_a.jpg" alt="Thirlestane Castle" width="1024" height="768">
<div class="head"><h1>Scotland</h1><p>February 19 to 28, 2027. Nothing is booked yet.</p>
<dl><div><dt>6 nights</dt><dd><a href="{THIRL}" target="_blank" rel="noopener">Thirlestane Castle</a><br>8 bedrooms, about $8,800</dd></div>
<div><dt>2 nights</dt><dd><a href="{E(HOUSE)}" target="_blank" rel="noopener">Edinburgh townhouse</a><br>6 bedrooms, $3,631 (photos at the link)</dd></div>
<div><dt>Flights</dt><dd><a href="{E(FLY.format("AUS"))}" target="_blank" rel="noopener">Austin</a> $1,075 each<br><a href="{E(FLY.format("ORF"))}" target="_blank" rel="noopener">Norfolk</a> or <a href="{E(FLY.format("RIC"))}" target="_blank" rel="noopener">Richmond</a> $1,025 each</dd></div>
<div><dt>Driving</dt><dd>One van and one car</dd></div></dl></div>
<main>{days}<details><summary>Photo credits</summary><p>Photos are from Wikimedia Commons, cropped to fit.</p><ul>{cred}</ul></details></main></body></html>'''
open("index.html", "w").write(page)
