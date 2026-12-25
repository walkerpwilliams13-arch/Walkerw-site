import base64,segno,io
b=lambda f:base64.b64encode(open(f,'rb').read()).decode()
# ---- block alphabet, 90 x 108 tile. f = solid shape, c = cuts (tile colour), s = spot (accent)
L={
'W':('<path d="M0 0H90V72A36 36 0 0 1 54 108H36A36 36 0 0 1 0 72Z"/>','<path d="M30 -6V70M60 -6V70"/>',''),
'O':('<rect width="90" height="108" rx="45"/>','','<rect class="h" x="25" y="25" width="40" height="58" rx="20"/><circle cx="45" cy="54" r="10"/>'),
'R':('<path d="M0 0H52A38 38 0 0 1 90 36C90 48 84 55 74 59C84 63 90 70 90 82V108H0Z"/>','<path d="M33 34H56M45 114V80"/>',''),
'K':('<path d="M0 0H90V20C90 38 78 48 62 54C78 60 90 70 90 88V108H0Z"/>','<path d="M42 -6V34M42 114V74"/>',''),
'I':('<path d="M0 0H90V27H64V81H90V108H0V81H26V27H0Z"/>','','<path class="l" d="M0 35H18M0 45H18M0 54H18M0 63H18M0 73H18M72 35H90M72 45H90M72 54H90M72 63H90M72 73H90"/>'),
'N':('<path d="M0 26A26 26 0 0 1 26 0H90V82A26 26 0 0 1 64 108H0Z"/>','<path d="M30 114V36M60 -6V72"/>',''),
'P':('<path d="M0 0H54A36 36 0 0 1 54 72H40V108H0Z"/>','','<circle class="h" cx="50" cy="36" r="13"/><circle cx="50" cy="36" r="5"/><path class="l" d="M49 108A41 41 0 0 1 90 79M60 108A30 30 0 0 1 90 90M71 108A19 19 0 0 1 90 100"/>'),
'G':('<path d="M45 0H90V108H45A45 45 0 0 1 0 63V45A45 45 0 0 1 45 0Z"/>','<path d="M96 33H46A12 12 0 0 0 34 45V64A12 12 0 0 0 46 76H60V56"/>',''),
'E':('<path d="M22 0H90V108H22A22 22 0 0 1 0 86V22A22 22 0 0 1 22 0Z"/>','<path d="M96 36H35M96 72H35"/>',''),
'S':('<path d="M38 0H90V70A38 38 0 0 1 52 108H0V38A38 38 0 0 1 38 0Z"/>','<path d="M96 36H36M-6 72H54"/>',''),
'sun':('','','<path class="f" d="M0 0H22L46 54L22 108H0L24 54Z"/><path d="M34 0H56L80 54L56 108H34L58 54Z"/>'),
'arc':('','','<path class="l w" d="'+' '.join(f'M{r} 108A{90-r} {108-r} 0 0 1 90 {r}' for r in range(4,84,10))+'"/>'),
}
# rows on a phone: WORK / IN+marks / PROG / RESS. Same sixteen tiles make two rows on a wide screen
T=[('W','a'),('O','a'),('R','a'),('K','b'),('I','c'),('N','a'),('sun','d'),('arc','c'),
   ('P','d'),('R','a'),('O','b'),('G','a'),('R','a'),('E','c'),('S','a'),('S','d')]
import random
random.seed(11)
def tile(i,k,c):
    f,cut,sp=L[k]
    x,y,r=random.randint(-190,190),random.randint(-260,260),random.choice([-1,1])*random.randint(35,120)
    return (f'<div class="t {c}" style="--x:{x}px;--y:{y}px;--r:{r}deg;--i:{i}"><svg viewBox="0 0 90 108" aria-hidden="true">'
      f'<g class="f">{f}</g><g class="u">{cut}</g><g class="s">{sp}</g></svg></div>')
tiles='\n'.join(tile(i,k,c) for i,(k,c) in enumerate(T))
# ---- working codes
import barcode
bits=barcode.get('code128','walkerw.xyz').build()[0]
if not isinstance(bits,str): bits=''.join(bits)
def runs(s):
    d='';i=0
    while i<len(s):
        j=i
        while j<len(s) and s[j]==s[i]: j+=1
        if s[i]=='1': d+=f'M{i} 0h{j-i}v1h-{j-i}z'
        i=j
    return d
bar=f'<svg class="bar" viewBox="0 0 {len(bits)} 1" preserveAspectRatio="none" shape-rendering="crispEdges" role="img" aria-label="Barcode for walkerw.xyz"><path d="{runs(bits)}"/></svg>'
m=[list(r) for r in segno.make('https://walkerw.xyz',error='m',micro=False).matrix]
qd=''.join(f'M{x} {y}h1v1h-1z' for y,r in enumerate(m) for x,v in enumerate(r) if v)
n=len(m); qr=f'<svg class="qr" viewBox="-2 -2 {n+4} {n+4}" shape-rendering="crispEdges" role="img" aria-label="QR code for walkerw.xyz"><path d="{qd}"/></svg>'
s=open('src.html').read()
for a,v in (('__TILES__',tiles),('__BAR__',bar),('__QR__',qr),('__AR__',b('ar.woff2')),('__DO__',b('do.woff2'))): 
    assert a in s,a; s=s.replace(a,v)
open('../index.html','w').write(s)
D4='<path d="M0 0H90V108H52V82H0Z"/>'
four=lambda c:f'<div class="t {c}"><svg viewBox="0 0 90 108"><g class="f">{D4}</g><g class="u"><path d="M45 -6V46"/></g></svg></div>'
f0,c0,s0=L['O']
css=s[s.index('<style>'):s.index('</style>')]
open('../404.html','w').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Page not found | Walker Williams</title><meta name="robots" content="noindex">'+css+'''
body{max-width:760px;margin:auto;justify-content:center}.board{grid-template-columns:repeat(3,1fr)!important}.t{order:0!important;cursor:default;animation:none}
h1{background:var(--orange);padding:16px;font-size:clamp(24px,6vw,44px);line-height:1.05;font-stretch:118%}
.home{display:block;padding:18px 16px;background:var(--ink);color:var(--ice);font-size:20px;font-weight:800;text-decoration:none}</style></head><body>
<div class="board" aria-hidden="true">'''+four('a')+f'<div class="t c"><svg viewBox="0 0 90 108"><g class="f">{f0}</g><g class="s">{s0}</g></svg></div>'+four('d')+'''</div>
<h1>This page doesn’t exist</h1><a class="home" href="/">Go to the home page</a></body></html>''')
wt=L['W']; open('/tmp/w.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-39 -30 168 168"><path fill="#2331ff" d="M-39-30h168v168h-168z"/><g fill="#e9f2ea">{wt[0]}</g><g fill="none" stroke="#2331ff" stroke-width="10" stroke-linecap="butt">{wt[1]}</g></svg>')
