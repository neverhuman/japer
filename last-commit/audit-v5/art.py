"""Editable monochrome editorial prototypes for the audit. Dimensions in points."""
from html import escape
from pathlib import Path
def start(height,title,desc):
    global nodes
    nodes=[f'<svg xmlns="http://www.w3.org/2000/svg" width="367.2pt" height="{height}pt" viewBox="0 0 367.2 {height}" role="img"><title>{title}</title><desc>{desc}</desc>']
def rect(x,y,w,h,fill='white'):
    nodes.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" stroke="black" stroke-width="1" fill="{fill}"/>')
def line(x,y,u,v,dash=False):
    pattern='stroke-dasharray="4 3"' if dash else ''
    nodes.append(f'<path d="M{x} {y}L{u} {v}" fill="none" stroke="black" stroke-width="1" {pattern}/>')
def label(x,y,text,bold=False,anchor='middle',white=False,size=9):
    nodes.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="DejaVu Sans" font-weight="{700 if bold else 400}" font-size="{size}" fill="{"white" if white else "black"}">{escape(text)}</text>')
def save(name):
    Path(__file__).with_name(name+'.svg').write_text('\n'.join(nodes+['</svg>']))
start(150,'The last useful minute','New York local time. A 05:40 alert misses the 05:30 limit. A 05:20 alert passes. Delivery is measured separately.')
for t in [20,30,40,50,60,70]:
    x=56+(t-20)*5.7
    label(x,12,f'{5+t//60:02}:{t%60:02}',t in (30,60))
    if t in (30,60):line(x,18,x,119,True)
for y,year,warning,arrive in [(51,'2026',40,67),(97,'2027',20,52)]:
    label(1,y+3,year,True,'start')
    a,b=56+(warning-20)*5.7,56+(arrive-20)*5.7
    line(a,y,b,y)
    rect(a-3.5,y-3.5,7,7,'black')
    nodes.append(f'<circle cx="{b}" cy="{y}" r="4" stroke="black" fill="white" stroke-width="1.4"/>')
    label(a,y-10,'Alert '+str(warning).rjust(2,'0').join(['05:','']),True)
    label(b,y+17,'File '+('06:07' if year=='2026' else '05:52'),True)
label(113,137,'Lead limit',True)
label(284,137,'File due',True)
save('clocks')
start(144,'When the popular keys change','Mean reads saved relative to LRU on 500 paired synthetic windows per row. Reassigning hot keys reverses the result.')
label(2,13,'Hot keys',True,'start')
label(355,13,'Reads saved',True,'end')
zero=256
line(zero,20,zero,98)
for y,title,value in [(40,'0–7',9.484),(75,'64–71',-66.584)]:
    label(3,y+3,title,True,'start')
    end=zero+2.83*value
    rect(min(end,zero),y-7,abs(end-zero),14,'black' if value>0 else 'white')
    label(357,y+3,f'{value:+.3f}'.replace('-','−'),True,'end')
for t in [-60,-40,-20,0,10]:
    x=zero+2.83*t
    line(x,95,x,100)
    label(x,112,str(t).replace('-','−'))
label(165,135,'More reads',True)
label(294,135,'Fewer reads',True)
save('reversal')
start(190,'The revision that lost its permission','Proposal version 7 is cancelled. Version 8 has no authorization. Only the newly authorized status read executes.')
for x,t in [(4,'Conversation'),(135,'Decision'),(268,'Effect')]:
    label(x,13,t,True,'start')
for k,(a,b,c) in enumerate([('Read status · v7','Await approval','None'),('Interrupt · v8','Cancel v7','None'),('Late yes · v7','Reject stale reply','None'),('Pause queue · v8','Outside grant','None'),('Read status · v9','Fresh approval','One read')]):
    y=24+32*k
    for x,w,t in [(3,107,a),(130,111,b),(261,101,c)]:
        dark=c=='One read' and x==261
        rect(x,y,w,23,'black' if dark else 'white')
        label(x+w/2,y+15,t,dark,'middle',dark)
    for x in (110,241):
        line(x+2,y+11,x+17,y+11)
        line(x+13,y+8,x+17,y+11)
        line(x+13,y+14,x+17,y+11)
save('turns')
