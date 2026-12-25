import base64,json,segno,barcode
def runs(s):
    d='';i=0
    while i<len(s):
        j=i
        while j<len(s) and s[j]==s[i]: j+=1
        if s[i]=='1': d+=f'M{i} 0h{j-i}v1h-{j-i}z'
        i=j
    return [len(s),d]
B={k:runs(''.join(barcode.get('code128','walkerw.xyz'+('' if k=='home' else '/'+k)).build())) for k in('home','about','travel','photos','projects','store')}
m=[list(r) for r in segno.make('https://walkerw.xyz',error='m',micro=False).matrix];n=len(m)
qr=f'<svg viewBox="0 0 {n} {n}" shape-rendering="crispEdges" role="img" aria-label="QR code for walkerw.xyz"><path fill="#121212" d="'+''.join(f'M{x} {y}h1v1h-1z' for y,r in enumerate(m) for x,v in enumerate(r) if v)+'"/></svg>'
s=open('src.html').read()
for a,v in(('__QR__',qr),('__BARS__',json.dumps(B,separators=(',',':'))),('__AR__',base64.b64encode(open('ar.woff2','rb').read()).decode())):
    assert a in s; s=s.replace(a,v)
open('../index.html','w').write(s)
