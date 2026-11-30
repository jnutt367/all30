import json, pathlib
outdir = pathlib.Path(__file__).parent

# Row format: [Season, Team, GP, MPG, PPG, RPG, APG, SPG, BPG, FG%, 3P%, FT%]  percentages as numbers (45.0) or None
def r(season, team, gp, mpg, ppg, rpg, apg, spg, bpg, fg, tp, ft):
    return {"season":season,"team":team,"gp":gp,"mpg":mpg,"ppg":ppg,"rpg":rpg,"apg":apg,"spg":spg,"bpg":bpg,"fg":fg,"tp":tp,"ft":ft}

MAGIC = [
 {"name":"Paolo Banchero","pos":"F • #5","meta":"6-10 • Duke • Starter — Out: ankle","group":"starter","rows":[r("Career","ORL",272,34.5,22.4,7.4,4.8,0.8,0.6,45.0,31.8,74.2), r("2025-26","ORL",72,34.7,22.2,8.4,5.2,0.7,0.6,45.9,30.5,77.5), r("2026-27","ORL",2,33.8,24.5,6.5,7.5,1.0,0.0,69.6,50.0,70.0)]},
 {"name":"Franz Wagner","pos":"F • #22","meta":"6-10 • Michigan • Starter, team-leading scorer in 2026-27","group":"starter","rows":[r("Career","ORL",344,32.3,19.5,5.0,3.9,1.0,0.3,47.5,32.0,85.0), r("2025-26","ORL",34,30.0,20.6,5.2,3.3,0.9,0.3,48.1,34.5,82.3), r("2026-27","ORL",19,36.2,24.5,6.8,7.9,1.2,0.3,47.0,24.4,83.9)]},
 {"name":"Desmond Bane","pos":"G • #3","meta":"6-6 • TCU • Starter SG","group":"starter","rows":[r("Career","MEM / ORL",413,30.6,18.3,4.5,3.8,1.0,0.4,47.3,40.8,88.9), r("2025-26","ORL",82,33.6,20.1,4.1,4.1,1.0,0.5,48.4,39.1,90.8), r("2026-27","ORL",18,34.3,18.5,3.8,3.1,1.1,0.4,43.6,42.1,84.1)]},
 {"name":"Jalen Suggs","pos":"G • #4","meta":"6-5 • Gonzaga • Starter PG","group":"starter","rows":[r("Career","ORL",279,26.8,12.5,3.5,3.8,1.4,0.6,42.0,33.1,79.0), r("2025-26","ORL",57,27.6,13.8,3.9,5.5,1.8,0.7,43.5,33.9,85.5), r("2026-27","ORL",11,29.3,9.1,5.5,4.9,1.5,0.4,35.0,31.4,70.6)]},
 {"name":"Wendell Carter Jr.","pos":"F/C • #34","meta":"6-10 • Duke • Starter C","group":"starter","rows":[r("Career","CHI / ORL",480,27.8,11.9,8.2,2.0,0.7,0.7,51.2,31.9,74.0), r("2025-26","ORL",78,29.3,11.8,7.4,2.0,0.8,0.6,51.2,31.9,79.2), r("2026-27","ORL",19,32.4,12.7,8.8,1.6,1.0,0.8,56.6,38.8,73.5)]},
 {"name":"Anthony Black","pos":"G • #0","meta":"6-7 • Arkansas • Starter / expanded role","group":"starter","rows":[r("Career","ORL",226,24.1,9.9,3.0,2.8,1.0,0.6,44.0,34.3,72.2), r("2025-26","ORL",64,29.8,15.0,3.8,3.7,1.4,0.7,44.7,33.3,73.2), r("2026-27","ORL",15,31.8,14.7,4.8,5.1,1.7,0.8,43.9,39.1,69.8)]},
 {"name":"Tristan da Silva","pos":"F • #23","meta":"6-8 • Colorado • Rotation forward","group":"rotation","rows":[r("Career","ORL",168,24.0,9.2,3.5,1.6,0.6,0.3,43.9,36.9,86.6), r("2025-26","ORL",77,24.7,9.9,3.7,1.6,0.9,0.3,45.0,37.4,88.4), r("2026-27","ORL",17,29.7,14.4,3.6,1.6,0.4,0.2,47.3,41.7,71.4)]},
 {"name":"Kevin Porter Jr.","pos":"G/F • #7","meta":"6-5 • USC • Newest signing — Out: conditioning","group":"injured","rows":[r("Career","CLE / HOU / LAC / MIL",309,28.1,14.4,4.3,4.9,1.2,0.3,43.9,34.8,75.7), r("2025-26","MIL",38,33.2,17.4,5.2,7.4,2.2,0.5,46.5,32.2,87.8)]},
 {"name":"Goga Bitadze","pos":"C • #35","meta":"6-11 • Georgia • Rotation backup C","group":"rotation","rows":[r("Career","IND / ORL",400,14.6,5.5,4.3,1.2,0.4,1.0,56.4,22.9,66.8), r("2025-26","ORL",64,15.2,5.9,5.0,1.3,0.6,1.0,67.6,18.2,71.1), r("2026-27","ORL",17,15.0,4.5,4.8,0.8,0.3,0.9,66.0,None,60.0)]},
 {"name":"Nikola Vučević","pos":"C • #9","meta":"6-11 • USC • Veteran rotation C, 15th season","group":"rotation","rows":[r("Career","PHI / ORL / CHI / BOS",1052,30.9,16.9,10.2,2.9,0.8,0.8,49.7,35.0,77.3), r("2025-26","CHI / BOS",64,28.4,15.1,8.4,3.3,0.6,0.6,49.3,36.9,82.8), r("2026-27","ORL",16,12.8,4.4,3.7,1.3,0.2,0.3,42.6,30.3,88.9)]},
 {"name":"Jevon Carter","pos":"G • #2","meta":"6-1 • West Virginia • Rotation backup PG","group":"rotation","rows":[r("Career","MEM / PHX / BKN / MIL / CHI / ORL",480,15.4,5.3,1.7,1.6,0.6,0.2,39.6,37.8,79.7), r("2025-26","ORL",30,20.4,7.2,2.1,2.3,0.9,0.3,40.2,33.6,55.6), r("2026-27","ORL",15,14.9,5.5,1.3,1.7,0.6,0.1,40.8,40.7,None)]},
 {"name":"Jamal Cain","pos":"F • #8","meta":"6-7 • Oakland • Limited-PT wing","group":"rotation","rows":[r("Career","MIA / NOP / ORL",137,12.6,5.0,2.2,0.6,0.4,0.1,45.9,34.0,77.1), r("2025-26","ORL",40,12.1,5.4,2.0,0.7,0.3,0.1,48.7,38.4,84.8), r("2026-27","ORL",16,14.7,4.6,2.7,0.3,0.3,0.1,39.1,27.5,81.3)]},
 {"name":"Jase Richardson","pos":"G • #11","meta":"6-2 • Michigan State • 2nd-year rotation guard","group":"rotation","rows":[r("Career","ORL",68,12.3,4.5,1.3,1.3,0.4,0.1,42.8,31.3,74.1), r("2025-26","ORL",54,10.9,4.4,1.2,1.1,0.4,0.0,47.3,35.4,71.7), r("2026-27","ORL",14,17.9,4.8,1.6,2.0,0.6,0.5,32.1,22.2,87.5)]},
 {"name":"Jonathan Isaac","pos":"F • #1","meta":"6-10 • Florida State — Out: knee","group":"injured","rows":[r("Career","ORL",328,18.8,6.8,4.5,0.7,0.9,1.2,44.1,31.6,73.2), r("2025-26","ORL",52,10.0,2.6,2.5,0.4,0.4,0.6,42.2,18.4,60.3)]},
 {"name":"Noah Penda","pos":"G/F • #93","meta":"6-7 • France — Injured: hamstring (2026-27 reports)","group":"injured","rows":[r("Career","ORL",59,12.8,3.8,3.2,1.2,0.5,0.3,40.4,32.3,68.8), r("2025-26","ORL",59,12.8,3.8,3.2,1.2,0.5,0.3,40.4,32.3,68.8)]},
 {"name":"Colin Castleton","pos":"C • #14","meta":"6-11 • Florida • Two-way","group":"twoway","rows":[r("Career","LAL / MEM / PHI / TOR / ORL",50,10.5,3.2,2.9,0.7,0.2,0.2,48.8,12.5,78.7), r("2025-26","ORL",4,5.3,1.3,2.0,0.3,0.3,0.0,40.0,0.0,100.0), r("2026-27","ORL",4,3.3,2.3,1.0,0.5,0.0,0.3,66.7,None,50.0)]},
 {"name":"Alex Morales","pos":"G • #30","meta":"6-6 • Wagner • Two-way","group":"twoway","rows":[r("Career","ORL",15,8.9,1.7,1.5,0.7,0.2,0.0,40.0,20.0,75.0), r("2025-26","ORL",4,5.9,2.0,0.8,1.0,0.0,0.0,42.9,0.0,100.0), r("2026-27","ORL",11,10.0,1.5,1.8,0.6,0.3,0.0,38.9,22.2,50.0)]},
 {"name":"Izaiyah Nelson","pos":"F • #25","meta":"6-10 • South Florida • Rookie, two-way — Injured: ankle. 2025-26 = NCAA, not NBA","group":"rookie","rows":[r("2025-26","South Florida (NCAA)",34,27.2,15.9,9.6,1.2,1.6,1.4,56.1,14.3,72.5)]},
]

KINGS = [
 {"name":"Darius Acuff Jr.","pos":"G • #5","meta":"6-2 • Arkansas • Rookie starter, No. 7 pick in 2026. 2025-26 = NCAA","group":"starter","rows":[r("Career","SAC",19,36.7,24.8,3.6,7.2,0.7,0.2,40.4,31.6,83.7), r("2025-26","Arkansas (NCAA)",36,35.1,23.5,3.1,6.4,0.8,0.3,48.4,44.0,80.9), r("2026-27","SAC",19,36.7,24.8,3.6,7.2,0.7,0.2,40.4,31.6,83.7)]},
 {"name":"Domantas Sabonis","pos":"F/C • #11","meta":"6-10 • Gonzaga • Starter, franchise center","group":"starter","rows":[r("Career","OKC / IND / SAC",682,30.8,16.1,10.7,4.9,0.8,0.4,56.1,34.3,73.0), r("2025-26","SAC",19,29.7,15.8,11.4,4.1,0.9,0.2,54.3,18.5,72.7), r("2026-27","SAC",18,33.4,15.2,13.6,5.4,0.6,0.1,61.9,35.7,77.9)]},
 {"name":"Zach LaVine","pos":"G • #8","meta":"6-5 • UCLA • Starter — Out: knee","group":"injured","rows":[r("Career","MIN / CHI / SAC",709,32.7,20.7,4.0,3.8,0.9,0.3,47.1,39.1,83.5), r("2025-26","SAC",39,31.4,19.2,2.8,2.3,0.7,0.3,47.9,39.0,88.0), r("2026-27","SAC",16,33.0,20.3,3.8,2.6,1.0,0.5,49.6,39.3,84.3)]},
 {"name":"De'Andre Hunter","pos":"F • #15","meta":"6-7 • Virginia • Starter forward","group":"starter","rows":[r("Career","ATL / CLE / SAC",388,29.8,14.7,4.1,1.6,0.7,0.3,44.8,36.6,82.2), r("2025-26","CLE / SAC",45,26.1,13.7,4.1,2.0,0.7,0.1,41.5,30.5,86.7), r("2026-27","SAC",17,33.9,14.6,4.7,2.1,0.4,0.2,44.3,39.3,75.4)]},
 {"name":"Keegan Murray","pos":"F • #13","meta":"6-8 • Iowa • Starter PF","group":"starter","rows":[r("Career","SAC",268,32.6,13.2,5.5,1.5,0.9,0.8,44.6,36.1,80.2), r("2025-26","SAC",23,34.5,14.0,5.7,1.7,1.0,1.6,42.0,27.7,77.6), r("2026-27","SAC",12,30.9,10.9,4.3,1.5,0.8,0.6,41.7,24.5,72.2)]},
 {"name":"Precious Achiuwa","pos":"F • #9","meta":"6-8 • Memphis • Rotation / spot starter","group":"rotation","rows":[r("Career","MIA / TOR / NYK / SAC",408,20.8,8.1,5.9,1.1,0.6,0.7,49.7,30.1,59.2), r("2025-26","SAC",73,23.9,10.1,6.7,1.4,0.9,0.7,52.8,27.8,55.4), r("2026-27","SAC",16,22.9,9.8,5.5,1.0,1.1,0.8,55.0,40.0,55.9)]},
 {"name":"Malik Monk","pos":"G • #0","meta":"6-3 • Kentucky • Sixth-man guard","group":"rotation","rows":[r("Career","CHA / LAL / SAC",602,22.6,12.2,2.5,3.2,0.6,0.3,43.3,35.4,85.2), r("2025-26","SAC",62,22.0,12.5,1.9,3.0,0.6,0.4,43.8,39.5,87.9), r("2026-27","SAC",18,16.7,8.2,1.3,3.4,0.6,0.2,38.3,31.8,90.3)]},
 {"name":"Maxime Raynaud","pos":"C • #42","meta":"7-1 • Stanford — Out: knee. Career = his 2025-26 rookie year (0 GP in 2026-27)","group":"injured","rows":[r("Career","SAC",74,26.5,12.5,7.5,1.4,0.5,0.5,57.1,32.4,78.6), r("2025-26","SAC",74,26.5,12.5,7.5,1.4,0.5,0.5,57.1,32.4,78.6)]},
 {"name":"Dylan Cardwell","pos":"C • #32","meta":"6-10 • Auburn • Rotation center","group":"rotation","rows":[r("Career","SAC",56,19.3,5.0,7.0,1.3,0.6,1.4,57.8,40.0,50.0), r("2025-26","SAC",44,20.6,5.4,7.5,1.4,0.7,1.5,58.7,50.0,51.0), r("2026-27","SAC",12,14.3,3.5,5.0,1.0,0.3,0.9,53.1,0.0,47.1)]},
 {"name":"Daeqwon Plowden","pos":"G/F • #29","meta":"6-4 • Bowling Green • Rotation wing","group":"rotation","rows":[r("Career","ATL / SAC",50,20.7,8.5,2.4,0.9,0.5,0.2,44.9,35.4,81.4), r("2025-26","SAC",32,26.4,10.8,3.0,1.3,0.7,0.2,43.0,33.3,85.7), r("2026-27","SAC",12,9.9,3.2,0.8,0.3,0.3,0.1,46.4,40.0,50.0)]},
 {"name":"Emanuel Sharp","pos":"G • #34","meta":"6-3 • Houston • Rookie rotation guard. 2025-26 = NCAA","group":"rookie","rows":[r("Career","SAC",19,17.5,4.9,1.2,0.9,0.8,0.2,35.1,32.8,85.7), r("2025-26","Houston (NCAA)",37,29.4,15.5,3.0,1.7,1.2,0.1,41.3,37.2,89.1), r("2026-27","SAC",19,17.5,4.9,1.2,0.9,0.8,0.2,35.1,32.8,85.7)]},
 {"name":"Leaky Black","pos":"F • #19","meta":"6-7 • North Carolina • Two-way wing","group":"twoway","rows":[r("Career","CHA / WAS / SAC",56,17.6,4.2,3.0,1.2,0.8,0.5,40.9,38.1,72.0), r("2025-26","WAS",15,28.9,7.1,5.0,1.5,1.2,0.5,38.8,34.5,87.5), r("2026-27","SAC",15,17.7,3.9,3.0,1.5,1.3,0.5,37.7,39.5,50.0)]},
 {"name":"Jonathan Mogbo","pos":"F • #22","meta":"6-7 • San Francisco • Two-way forward","group":"twoway","rows":[r("Career","TOR / SAC",108,14.9,4.3,3.6,1.6,0.6,0.4,45.1,23.4,72.4), r("2025-26","TOR",40,6.2,1.5,1.7,0.6,0.3,0.2,59.1,0.0,64.3), r("2026-27","SAC",5,14.3,3.0,2.2,0.8,0.8,0.4,35.3,16.7,100.0)]},
 {"name":"Gabe Vincent","pos":"G • #10","meta":"6-2 • UC Santa Barbara • New arrival Nov 23, 2026","group":"rotation","rows":[r("Career","MIA / LAL / ATL / SAC",333,20.2,6.7,1.5,1.9,0.7,0.1,39.1,33.7,83.6), r("2025-26","LAL / ATL",53,16.6,4.4,1.0,1.4,0.5,0.1,35.2,34.1,87.0), r("2026-27","SAC",2,8.0,1.5,0.5,0.0,1.0,0.0,14.3,20.0,None)]},
 {"name":"Mason Plumlee","pos":"C • #45","meta":"7-0 • Duke • Veteran deep-bench center, 882 career GP","group":"rotation","rows":[r("Career","BKN / POR / DEN / DET / CHA / LAC / PHX / SAS / SAC",882,21.5,7.9,6.6,2.3,0.7,0.8,59.6,3.9,57.7), r("2025-26","CHA / SAS",20,8.6,1.6,2.7,1.0,0.5,0.0,78.6,None,64.3), r("2026-27","SAC",2,4.6,1.0,1.0,0.5,0.5,0.5,None,None,100.0)]},
 {"name":"Alex Karaban","pos":"F • #33","meta":"6-7 • UConn • Rookie deep bench. 2025-26 = NCAA","group":"rookie","rows":[r("Career","SAC",9,9.5,0.8,1.2,0.3,0.2,0.0,18.2,20.0,50.0), r("2025-26","UConn (NCAA)",40,34.3,13.2,5.3,2.4,0.8,0.8,46.4,37.4,85.1), r("2026-27","SAC",9,9.5,0.8,1.2,0.3,0.2,0.0,18.2,20.0,50.0)]},
 {"name":"Sean Pedulla","pos":"G • #3","meta":"6-1 • Ole Miss • Two-way. Career = 2025-26 with LAC (7 GP)","group":"twoway","rows":[r("Career","LAC",7,4.4,1.9,0.4,0.7,0.0,0.0,33.3,30.0,None), r("2025-26","LAC",7,4.4,1.9,0.4,0.7,0.0,0.0,33.3,30.0,None)]},
 {"name":"Ben Simmons","pos":"G/F • #25","meta":"6-9 • LSU — Out for season: Achilles. Did not play in 2025-26","group":"injured","rows":[r("Career","PHI / BKN / LAC",383,31.1,13.1,7.4,7.2,1.5,0.7,55.8,13.9,59.2)]},
]

TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box} body{margin:0;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;background:__BG__;color:#f4f4f8}
header{padding:28px 20px 18px;background:linear-gradient(135deg,__C1__,__C2__);border-bottom:4px solid __ACCENT__}
.wrap{max-width:1180px;margin:0 auto;padding:0 16px}
h1{margin:0;font-size:34px;letter-spacing:.5px} .sub{opacity:.92;margin-top:6px;font-size:15px;line-height:1.5}
.badge{display:inline-block;background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.35);padding:4px 10px;border-radius:999px;font-size:12px;margin-right:6px;margin-top:8px}
.controls{position:sticky;top:0;z-index:5;background:rgba(10,10,18,.92);backdrop-filter:blur(8px);padding:12px 0;border-bottom:1px solid rgba(255,255,255,.12)}
.controls .wrap{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
input,select,button{font:inherit;border-radius:10px;border:1px solid rgba(255,255,255,.25);background:#1b1b28;color:#fff;padding:9px 12px}
button{cursor:pointer;background:__ACCENT__;color:#111;font-weight:700;border:none} button.ghost{background:#262636;color:#fff;border:1px solid rgba(255,255,255,.25)}
.card{background:#171724;border:1px solid rgba(255,255,255,.10);border-radius:16px;padding:16px;margin:14px 0;box-shadow:0 8px 24px rgba(0,0,0,.25)}
.card h2{margin:0 0 2px;font-size:21px} .meta{color:#c9c9d6;font-size:13px;margin-bottom:10px}
table{width:100%;border-collapse:collapse;font-size:13.5px;overflow-x:auto;display:block} th,td{padding:8px 7px;text-align:right;white-space:nowrap;border-bottom:1px solid rgba(255,255,255,.08)} th:first-child,td:first-child,th:nth-child(2),td:nth-child(2){text-align:left} th{color:__ACCENT__;font-size:12px;text-transform:uppercase;letter-spacing:.4px}
tr.hl td{background:rgba(255,255,255,.06);font-weight:700}
.pick{font-size:12px;color:#ddd} .compare{background:#10101a;border:1px dashed rgba(255,255,255,.3);border-radius:14px;padding:14px;margin:16px 0}
.bar-row{display:grid;grid-template-columns:110px 1fr 52px;gap:8px;align-items:center;margin:6px 0;font-size:13px}.bar{height:10px;background:#2a2a3a;border-radius:99px;overflow:hidden}.bar i{display:block;height:100%;background:__ACCENT__}
footer{color:#aaa;font-size:12.5px;line-height:1.6;padding:10px 0 36px}
@media(max-width:640px){h1{font-size:27px} table{font-size:12px}}
</style></head><body>
<header><div class="wrap"><h1>__TITLE__</h1><div class="sub">__SUB__</div><div>__BADGES__</div></div></header>
<div class="controls"><div class="wrap">
<input id="q" type="search" placeholder="Search a player…" style="flex:1;min-width:170px">
<select id="grp"><option value="all">All players</option><option value="starter">Starters</option><option value="rotation">Rotation</option><option value="injured">Injured / Out</option><option value="rookie">Rookies</option><option value="twoway">Two-way</option></select>
<select id="season"><option value="all">Show: Career + 2025-26 + 2026-27</option><option value="Career">Career only</option><option value="2025-26">2025-26 only</option><option value="2026-27">2026-27 only</option></select>
<select id="sort"><option value="name">Sort roster: Name</option><option value="ppg">Sort by PPG (selected season)</option><option value="rpg">Sort by RPG</option><option value="apg">Sort by APG</option><option value="mpg">Sort by MPG</option></select>
<button class="ghost" onclick="resetAll()">Reset</button>
</div></div>
<main class="wrap">
<div class="compare"><strong>Fan Compare — pick any 2 players</strong><div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:10px"><select id="c1"></select><select id="c2"></select><button onclick="compare()">Compare</button></div><div id="cout" style="margin-top:12px"></div></div>
<div id="list"></div>
<footer>Stats format for every row: Season | Team | GP | MPG | PPG | RPG | APG | SPG | BPG | FG% | 3P% | FT%. Career and 2025-26 compiled Nov 30, 2026 from RealGM / StatMuse / Basketball-Reference cross-checks; 2026-27 is the in-progress season through Nov 30, 2026 from RealGM. “—” / blank = no attempts. Rookie college rows are labeled (NCAA) and are not NBA stats. Small-sample players (two-way, deep bench) will swing quickly.</footer>
</main>
<script>
const PLAYERS = __DATA__;
const list=document.getElementById('list'), q=document.getElementById('q'), grp=document.getElementById('grp'), seasonSel=document.getElementById('season'), sortSel=document.getElementById('sort');
const c1=document.getElementById('c1'), c2=document.getElementById('c2');
PLAYERS.forEach((p,i)=>{c1.add(new Option(p.name,i)); c2.add(new Option(p.name,i));}); if(PLAYERS.length>1)c2.selectedIndex=1;
function fmt(v){return v===null||v===undefined?'—':v}
function pct(v){return v===null||v===undefined?'—':Number(v).toFixed(1)+'%'}
function rowHtml(r,hl){return `<tr class="${hl?'hl':''}"><td>${r.season}</td><td>${r.team}</td><td>${fmt(r.gp)}</td><td>${fmt(r.mpg)}</td><td>${fmt(r.ppg)}</td><td>${fmt(r.rpg)}</td><td>${fmt(r.apg)}</td><td>${fmt(r.spg)}</td><td>${fmt(r.bpg)}</td><td>${pct(r.fg)}</td><td>${pct(r.tp)}</td><td>${pct(r.ft)}</td></tr>`}
function render(){
 let arr=[...PLAYERS];
 const term=q.value.trim().toLowerCase(); if(term) arr=arr.filter(p=>p.name.toLowerCase().includes(term));
 if(grp.value!=='all') arr=arr.filter(p=>p.group===grp.value);
 const key=sortSel.value;
 if(key!=='name'){ const s = seasonSel.value==='all'?'Career':seasonSel.value; arr.sort((a,b)=>{const ra=a.rows.find(r=>r.season===s)||a.rows[0], rb=b.rows.find(r=>r.season===s)||b.rows[0]; return (rb[key]||0)-(ra[key]||0)}); } else arr.sort((a,b)=>a.name.localeCompare(b.name));
 list.innerHTML = arr.map(p=>{
   let rows=p.rows.filter(r=>seasonSel.value==='all'||r.season===seasonSel.value);
   if(!rows.length) rows=p.rows;
   return `<section class="card"><h2>${p.name} <span style="color:__ACCENT__;font-size:15px">${p.pos}</span></h2><div class="meta">${p.meta}</div><table><thead><tr><th>Season</th><th>Team</th><th>GP</th><th>MPG</th><th>PPG</th><th>RPG</th><th>APG</th><th>SPG</th><th>BPG</th><th>FG%</th><th>3P%</th><th>FT%</th></tr></thead><tbody>${rows.map(r=>rowHtml(r,r.season==='Career')).join('')}</tbody></table></section>`;
 }).join('') || '<div class="card">No player matches that search.</div>';
}
function compare(){
 const a=PLAYERS[+c1.value], b=PLAYERS[+c2.value]; const s=seasonSel.value==='all'?'Career':seasonSel.value;
 const ra=a.rows.find(r=>r.season===s)||a.rows[0], rb=b.rows.find(r=>r.season===s)||b.rows[0];
 const metrics=[['PPG','ppg',30],['RPG','rpg',15],['APG','apg',12],['MPG','mpg',40],['FG%','fg',60]];
 document.getElementById('cout').innerHTML = `<strong>${a.name}</strong> vs <strong>${b.name}</strong> — ${s}<br>`+metrics.map(([label,k,max])=>{
   const va=ra[k]||0, vb=rb[k]||0;
   return `<div class="bar-row"><span>${label}</span><span><span class="bar"><i style="width:${Math.min(100,va/max*100)}%"></i></span><small>${a.name.split(' ').pop()}: ${va} &nbsp;|&nbsp; ${b.name.split(' ').pop()}: ${vb}</small></span><span>${va>=vb?a.name.split(' ').pop():b.name.split(' ').pop()} ▲</span></div>`;
 }).join('');
}
function resetAll(){q.value='';grp.value='all';seasonSel.value='all';sortSel.value='name';render();}
[q,grp,seasonSel,sortSel].forEach(el=>el.addEventListener('input',render)); render();
</script></body></html>
"""

def build(fname, title, sub, badges, c1, c2, accent, bg, data):
    html = TEMPLATE.replace("__TITLE__", title).replace("__SUB__", sub).replace("__BADGES__", badges).replace("__C1__", c1).replace("__C2__", c2).replace("__ACCENT__", accent).replace("__BG__", bg).replace("__DATA__", json.dumps(data))
    (outdir/fname).write_text(html, encoding="utf-8")
    print(fname, len(html))

build("orlando-magic-roster-breakdown.html","Orlando Magic — Player-by-Player Breakdown","Career + 2025-26 + current 2026-27 for all 18 players on the roster. Head coach: Sean Sweeney. Record check Nov 30, 2026: 8-11 range in the East race, Franz Wagner carrying the scoring load while Paolo Banchero is out with an ankle injury.","<span class='badge'>18 players</span><span class='badge'>Career</span><span class='badge'>2025-26</span><span class='badge'>2026-27 current</span><span class='badge'>Search • Sort • Compare</span>","#0077c8","#0b1633","#7ec8ff","#0a0f1e",MAGIC)
build("sacramento-kings-roster-breakdown.html","Sacramento Kings — Player-by-Player Breakdown","Career + 2025-26 + current 2026-27 for all 18 players on the roster. Head coach: Doug Christie. A rebuild year in Sacramento: rookie Darius Acuff Jr. is the leading scorer, Domantas Sabonis anchors the glass, and Ben Simmons (Achilles), Zach LaVine (knee) and Maxime Raynaud (knee) are out.","<span class='badge'>18 players</span><span class='badge'>Career</span><span class='badge'>2025-26</span><span class='badge'>2026-27 current</span><span class='badge'>Search • Sort • Compare</span>","#5a2d81","#17102a","#c9a6ff","#120d1e",KINGS)
