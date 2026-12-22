# Animaciones (22/12/2026): el motor y las escenas de animaciones/ se juntan en fbe-anima.js, que solo se carga al acercarse a una.
# En un artículo se escribe {{anim nombre}} y sale la figura (ANIM[nombre]). La página animaciones.html las reúne todas.
# Lo ejecuta interior.py antes de articulos.py (como graficas.py); la página se monta en animaciones_pag.py, cuando ya existen las demás.
# Los vídeos para redes salen del mismo dibujo: node animaciones/grabar.mjs <carpeta>. Estilos .an-* en dic.css. Prueba: animaciones.mjs.
import subprocess as _asp
_AN_LOBO = re.search(r"LOBO_D = '([^']+)'", open('ext/lobo-trazo.js', encoding='utf-8').read()).group(1)
open(f'{SAL}/fbe-anima.js', 'w', encoding='utf-8').write('window.FBElobo={d:"' + _AN_LOBO + '"};\n' + '\n'.join(re.sub(r'/\*.*?\*/', '', open(f'animaciones/{f}.js', encoding='utf-8').read(), flags=re.S) for f in ('motor', 'escenas')))
_AN = json.loads(_asp.run(['node', '-e', "require('./animaciones/motor.js');require('./animaciones/escenas.js');console.log(JSON.stringify(Object.fromEntries(Object.entries(FBEanim.E).map(([k,e])=>[k,{d:e.d,n:e.n,w:e.w,doi:e.doi,fu:e.fu,tx:e.tx}]))))"], capture_output=True, text=True, check=True).stdout)
def _an_fig(k, h='h3', enlace=True):
    e = _AN[k]; ve = f'<a href="{e["w"]}">Seguir leyendo</a>' if enlace else ''
    fo = f'animaciones/fondos/anim-{k}-v.webp'; dfo = ''  # fondo ilustrado, si ya existe
    if os.path.exists(fo):
        from PIL import Image as _AI
        _AI.open(fo).convert('RGB').resize((540, 960)).save(f'{SAL}/img/anim-{k}.webp', quality=72, method=6); dfo = f' data-fo="img/anim-{k}.webp"'
    return (f'<figure class="anim" id="anim-{k}" data-a="{k}"{dfo} data-d="{e["d"]}"><div class="an-m"><canvas width="540" height="960" aria-hidden="true"></canvas><button type="button" class="an-b"><span class="oculto">Ver la animación: {e["n"]}</span></button><span class="an-p" aria-hidden="true"><i></i></span></div>'
            f'<figcaption><{h}>{e["n"]}</{h}><details><summary>Lo mismo, en texto</summary><p>{e["tx"]}</p></details><p class="an-f">{ve}<a href="https://doi.org/{e["doi"]}" rel="noopener">El estudio</a></p></figcaption></figure>')
ANIM = {k: _an_fig(k, 'b', False) for k in _AN}
ANIM_JS = r"""<script>(function(){var D=document,F=[].slice.call(D.querySelectorAll('.anim')),P=null;if(!F.length)return;
function carga(){return P||(P=new Promise(function(si,no){var s=D.createElement('script');s.src='fbe-anima.js?v=@V@';s.onload=function(){(D.fonts?Promise.all([D.fonts.load('800 80px Archivo'),D.fonts.load('600 30px Archivo')]):Promise.resolve()).then(si,si)};s.onerror=no;D.head.appendChild(s)}))}
var viva=null;F.forEach(function(f){var c=f.querySelector('canvas'),x=c.getContext('2d'),b=f.querySelector('.an-b'),n=f.querySelector('.an-p i'),t=0,d=+f.dataset.d,u=0,r=0,on=false,id=f.dataset.a,L=b.querySelector('span'),nom=L.textContent.replace('Ver la animación: ','');
function pinta(){FBEanim.dibuja(x,id,t,c.width,c.height);n.style.transform='scaleX('+t/d+')'}
function para(){on=false;cancelAnimationFrame(r);f.classList.remove('va');L.textContent=(t>=d?'Repetir':'Seguir')+' la animación: '+nom;if(viva===para)viva=null}
function paso(h){if(!on)return;t=Math.min(d,t+Math.min(.1,(h-u)/1000));u=h;pinta();if(t>=d){para();f.classList.add('fin');return}r=requestAnimationFrame(paso)}
b.addEventListener('click',function(){if(on){para();return}carga().then(function(){if(viva)viva();viva=para;if(t>=d)t=0;f.classList.remove('fin');f.classList.add('va');on=true;L.textContent='Parar la animación: '+nom;u=performance.now();r=requestAnimationFrame(paso)})});
D.addEventListener('visibilitychange',function(){if(D.hidden&&on)para()});
f.poster=function(){carga().then(function(){var g=f.dataset.fo;if(g&&!FBEanim.F[id+'v']&&!f._g){f._g=1;var i=new Image();i.onload=function(){FBEanim.F[id+'v']=i;if(t===0&&!on)FBEanim.dibuja(x,id,1.9,c.width,c.height)};i.src=g}if(t===0&&!on){FBEanim.dibuja(x,id,1.9,c.width,c.height);f.classList.add('lista')}})};f.sale=function(){if(on)para()}});
if('IntersectionObserver' in window){var o=new IntersectionObserver(function(l){l.forEach(function(e){if(e.isIntersecting)e.target.poster()})},{rootMargin:'500px'}),q=new IntersectionObserver(function(l){l.forEach(function(e){if(!e.isIntersecting)e.target.sale()})});F.forEach(function(f){o.observe(f);q.observe(f)})}else F.forEach(function(f){f.poster()})})();</script>"""
import hashlib as _ahl
ANIM_JS = ANIM_JS.replace('@V@', _ahl.sha1(open(f'{SAL}/fbe-anima.js', 'rb').read()).hexdigest()[:8])
print('animaciones:', len(_AN))
