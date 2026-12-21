# Silueta: media figura en puntos, suavizada (Catmull-Rom -> Bezier) y reflejada. Escribe cuerpo-svg.py (cadenas) para la web.
def cr(P, cerr=False, t=.5):
    n=len(P); d=f'M{P[0][0]:.1f} {P[0][1]:.1f}'
    for i in range(n if cerr else n-1):
        g=lambda k:P[k%n] if cerr else P[max(0,min(n-1,k))]
        a,b,c,e=g(i-1),g(i),g(i+1),g(i+2); k=t/3*2
        d+=f'C{b[0]+(c[0]-a[0])*k/2:.1f} {b[1]+(c[1]-a[1])*k/2:.1f} {c[0]-(e[0]-b[0])*k/2:.1f} {c[1]-(e[1]-b[1])*k/2:.1f} {c[0]:.1f} {c[1]:.1f}'
    return d+('Z' if cerr else '')
CX=200
H=[(0,20),(22,24),(37,45),(40,72),(36,98),(24,120),(18,130),(18,150),(30,164),(62,174),(90,186),(107,210),(113,248),(119,292),(128,330),(137,372),(143,418),(147,446),(156,470),(158,496),(150,516),(140,520),(131,508),(128,480),(127,450),(119,412),(109,372),(101,338),(93,300),(87,262),(82,244),(79,262),(74,300),(66,338),(65,362),(73,394),(84,428),(90,470),(87,520),(78,570),(68,612),(66,640),(71,676),(69,712),(56,760),(48,796),(50,812),(64,826),(66,836),(48,840),(26,838),(20,826),(22,800),(20,760),(16,712),(17,672),(20,640),(18,606),(13,560),(8,510),(4,470),(0,456)]
R=[(CX+x,y) for x,y in H]; L=[(CX-x,y) for x,y in reversed(H[1:-1])]
SIL=cr(R+L,True)
ell=lambda x,y,rx,ry:f'M{x-rx:.1f} {y}a{rx} {ry} 0 1 0 {2*rx} 0a{rx} {ry} 0 1 0 {-2*rx} 0Z'
def esp(P): return [(2*CX-x,y) for x,y in P]
Z={}
Z['cerebro']=cr([(172,56),(180,38),(200,31),(220,38),(229,56),(226,74),(212,82),(200,80),(188,82),(174,74)],True)
Z['pulmones']=cr([(192,196),(178,192),(162,210),(152,246),(152,278),(170,284),(190,272),(194,236)],True)+cr([(208,196),(222,192),(238,210),(248,246),(248,278),(236,284),(222,276),(212,250),(206,232)],True)
Z['corazon']=cr([(204,238),(214,228),(230,230),(238,244),(232,262),(214,280),(200,268),(196,250)],True)
Z['higado']=cr([(150,296),(172,290),(200,294),(222,300),(210,312),(188,320),(168,332),(152,322)],True)
Z['rinones']=cr([(170,326),(181,330),(183,347),(175,360),(164,352),(163,335)],True)+cr([(230,326),(219,330),(217,347),(225,360),(236,352),(237,335)],True)
Z['barriga']=cr([(200,370),(226,374),(240,394),(236,420),(200,434),(164,420),(160,394),(174,374)],True)
q=[(132,462),(146,456),(168,462),(184,480),(184,530),(176,578),(158,598),(142,584),(128,540),(122,496)]
Z['muslos']=cr(q,True)+cr(esp(q),True)
k=ell(157,628,17,19); Z['rodillas']=k+ell(243,628,17,19)
m=[(70,452),(74,470),(72,500),(62,516),(50,514),(44,494),(46,470),(56,450)]
Z['manos']=cr(m,True)+cr(esp(m),True)
s=[(112,190),(134,182),(160,186),(150,204),(128,222),(110,244),(94,240),(96,212)]
Z['hombros']=cr(s,True)+cr(esp(s),True)
f=[(134,826),(150,812),(172,814),(180,826),(176,838),(152,840),(134,838)]
Z['pies']=cr(f,True)+cr(esp(f),True)
Z['sangre']='M200 286V430M200 300C168 330 160 380 162 440C164 520 160 600 156 700C154 750 152 780 152 810M200 300C232 330 240 380 238 440C236 520 240 600 244 700C246 750 248 780 248 810M200 230C160 200 124 206 106 250C92 300 80 360 66 440M200 230C240 200 276 206 294 250C308 300 320 360 334 440M200 230V120'
import json
json.dump({'sil':SIL,'z':Z},open('../cuerpo.json','w'))
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 860" width="560" height="1204"><rect width="400" height="860" fill="#140B3A"/>
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6d55f0"/><stop offset="1" stop-color="#2b1a74"/></linearGradient><radialGradient id="r"><stop offset="0" stop-color="#7C5CFF" stop-opacity=".55"/><stop offset="1" stop-color="#7C5CFF" stop-opacity="0"/></radialGradient></defs>
<ellipse cx="200" cy="420" rx="210" ry="420" fill="url(#r)"/><ellipse cx="200" cy="836" rx="120" ry="14" fill="none" stroke="#A49CFF" stroke-opacity=".6"/>
<path d="{SIL}" fill="url(#g)" fill-opacity=".55" stroke="#A49CFF" stroke-width="1.6"/><path d="{Z['sangre']}" fill="none" stroke="#D4D0F5" stroke-opacity=".28" stroke-width="2"/>'''
for n,p in Z.items():
    if n!='sangre': svg+=f'<path d="{p}" fill="#A49CFF" fill-opacity=".35" stroke="#D4D0F5" stroke-width="1.2"/>'
open('/tmp/cuerpo.svg','w').write(svg+'</svg>')
