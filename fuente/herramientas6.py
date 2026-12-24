# 21. Hoja para la nevera (21/12/2026): los cuatro ejercicios de casa del vídeo del 20/12/2026 («Más de 60: 4 ejercicios de fuerza para
# hacer en casa»), con la variante, los días y el momento que elija cada uno, y casillas para marcar. Se imprime o se guarda como PDF desde el
# propio navegador (mismo mecanismo que el informe para el médico: #inf-print). Ejercicios, variantes, dosis y avisos: los de Pelayo en el vídeo.
I.update({'hoja': '<path d="M6 3h9l4 4v14H6z"/><path d="M15 3v4h4"/><path d="M9 12l1.5 1.5L13 11M9 17l1.5 1.5L13 16M15 12.5h1.5M15 17.5h1.5"/>'})
HN_EJ = [('silla', 'Sentarse y levantarse', ['Sin usar las manos', 'Bajando despacio, en dos o tres segundos', 'Con una silla más baja', 'Con peso: una mochila o una garrafa abrazada al pecho']),
         ('empuje', 'Empujar', ['Flexiones inclinadas en la encimera', 'En una mesa más baja', 'En una silla', 'Desde el suelo']),
         ('remo', 'Tirar', ['Remo con una goma, una mochila o una botella, con la otra mano en la mesa', 'Lo mismo, con más resistencia: más goma, más libros o más agua']),
         ('equilibrio', 'Equilibrio, junto a la encimera', ['De puntillas con los dos pies', 'Un pie delante del otro, en línea', 'Sobre un solo pie, con la mano cerca del borde'])]
HN_SVG = {
 'silla': '<path class="s" d="M14 78V44M14 62h26M40 62v16M14 78v0"/><circle cx="34" cy="17" r="7"/><path d="M34 24l-3 22M31 46l22 3v28M53 77h7M33 31l13 6-7 6"/><path class="f" d="M72 60V26M66 33l6-7 6 7"/>',
 'empuje': '<path class="s" d="M66 40h24M72 40v38"/><circle cx="52" cy="22" r="7"/><path d="M48 28L20 74M20 74h-7M46 33l22 6"/><path class="f" d="M30 34l10-8M30 34l1-8M30 34l8 1"/>',
 'remo': '<path class="s" d="M8 44h20M12 44v34"/><circle cx="60" cy="24" r="7"/><path d="M55 29L38 40M38 40l6 18-4 20M38 40l16 16 2 22M54 31L26 43M52 33l4 14"/><path class="b" d="M51 47h11v12H51z"/><path class="f" d="M74 58V38M69 44l5-6 5 6"/>',
 'equilibrio': '<path class="s" d="M70 40h22M76 40v38"/><circle cx="42" cy="16" r="7"/><path d="M42 23v26M42 49l-4 22M42 49l5 22M38 71l-6 5M47 71l-6 5M42 30l26 9M42 30l-10 14"/><path class="f" d="M20 74V54M15 60l5-6 5 6"/>'}
def _hn_svg(k): return f'<svg class="hn-svg" viewBox="0 0 100 84" aria-hidden="true">{HN_SVG[k]}</svg>'
HN_D = [('L', 'Lunes'), ('M', 'Martes'), ('X', 'Miércoles'), ('J', 'Jueves'), ('V', 'Viernes'), ('S', 'Sábado'), ('D', 'Domingo')]
HN_FORM = (f'''<div class="tool-campo"><label for="hn-nom">¿Para quién es?</label><input type="text" id="hn-nom" maxlength="30" autocomplete="off" placeholder="Mamá, papá, yo…"></div>
<fieldset class="hn-dias"><legend>Tres días, con uno de descanso entre medias</legend><div>{"".join(f'<label><input type="checkbox" value="{i}"{" checked" if i in (0, 2, 4) else ""}><span><abbr title="{n}">{l}</abbr></span></label>' for i, (l, n) in enumerate(HN_D))}</div><p class="hn-av" id="hn-av" role="status"></p></fieldset>
<div class="tool-campo"><label for="hn-mom">¿Junto a qué?</label><input type="text" id="hn-mom" maxlength="50" list="hn-moms" value="Después del desayuno" autocomplete="off"><datalist id="hn-moms"><option value="Después del desayuno"><option value="Antes del telediario"><option value="Antes de comer"><option value="Después de la siesta"></datalist><p class="ayuda-t">Algo que ya hace a una hora fija.</p></div>'''
    + ''.join(f'<div class="tool-campo"><label for="hn-{k}">{t}</label><select id="hn-{k}" data-ej="{k}">{"".join(f"<option value=\"{i}\">{i + 1}. {v}</option>" for i, v in enumerate(vs))}</select></div>' for k, t, vs in HN_EJ)
    + seg('hn-sem', 'Semanas', [('4', '4'), ('8', '8'), ('12', '12')], '12')
    + campo_num('hn-t', 'Prueba de la silla, hoy (opcional)', '', 1, 120, 0.1, 'Cinco levantadas. Al acabar la hoja se repite y se compara.', ud='s'))
HN_RES = f'''<p class="tool-et">Tu hoja</p><p class="res-veredicto" id="hn-tit">Así queda. Imprímela y a la nevera.</p>
<div class="hn-marco"><div id="hn-doc" class="hn-doc"></div></div>
<button type="button" class="btn claro hn-imp" id="hn-imp">Imprimir o guardar en PDF</button>'''
HN_JS = r'''(function(){
var $=function(i){return document.getElementById(i)},EJ=__EJ__,D=__D__;
function esc(t){return String(t==null?'':t).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
function dias(){return [].map.call(document.querySelectorAll('.hn-dias input:checked'),function(x){return +x.value})}
function hoja(){var ds=dias(),nom=$('hn-nom').value.replace(/\s+/g,' ').trim(),mom=$('hn-mom').value.replace(/\s+/g,' ').trim(),sem=+(document.querySelector('input[name="hn-sem"]:checked')||{value:12}).value,t=parseFloat(String($('hn-t').value).replace(',','.'));
  var av='';if(ds.length!==3)av='El plan son tres días: '+(ds.length<3?'te falta'+(3-ds.length>1?'n '+(3-ds.length):' uno'):'te sobra'+(ds.length>4?'n '+(ds.length-3):' uno'))+'.';else if(ds.some(function(d,i){return i&&d-ds[i-1]===1})||(ds[0]===0&&ds[2]===6))av='Mejor con un día de descanso entre medias.';$('hn-av').textContent=av;
  var ej=EJ.map(function(e){return '<li>'+e.s+'<div><h3>'+esc(e.t)+'</h3><p>'+esc(e.v[+$('hn-'+e.k).value])+'</p></div></li>'}).join('');
  var fil='';for(var i=1;i<=sem;i++)fil+='<tr><th scope="row">'+i+'</th>'+(ds.length?ds:[0,2,4]).map(function(){return '<td><i></i></td>'}).join('')+'</tr>';
  function tab(a,b){var f='';for(var i=a;i<=b;i++)f+='<tr><th scope="row">'+i+'</th>'+(ds.length?ds:[0,2,4]).map(function(){return '<td><i></i></td>'}).join('')+'</tr>';return '<table><thead><tr><th scope="col">Semana</th>'+(ds.length?ds:[0,2,4]).map(function(d){return '<th scope="col">'+D[d][0]+'</th>'}).join('')+'</tr></thead><tbody>'+f+'</tbody></table>'}
  var tabs=sem>4?tab(1,sem/2)+tab(sem/2+1,sem):tab(1,4);
  return '<header><p class="hn-m">Fuerza Basada en Evidencia</p><h2>'+(nom?'Los ejercicios de '+esc(nom):'Mis cuatro ejercicios')+'</h2><p class="hn-c"><b>'+(ds.length?ds.map(function(d,i){return i?D[d][1].toLowerCase():D[d][1]}).join(', ').replace(/, ([^,]*)$/,' y $1'):'Tres días por semana')+'</b>'+(mom?'<span>'+esc(mom)+'</span>':'')+'</p></header>'
  +'<ol class="hn-ej">'+ej+'</ol><p class="hn-d"><b>2 series de 8 a 12 repeticiones</b> de cada uno. Las dos o tres últimas tienen que costar. Si salen 15 con facilidad, toca la variante siguiente o más peso.</p>'
  +'<div class="hn-t">'+tabs+'</div><p class="hn-s"><span>Prueba de la silla, hoy <b>'+(t>0?fmt(t,1)+' s':'')+'</b></span><span>Al acabar <b></b></span></p>'
  +'<p class="hn-a"><b>Antes, habla con tu médico</b> si has tenido caídas o mareos, dolor en el pecho, falta de aire con esfuerzos pequeños, una operación o un ingreso reciente, o dolor en una articulación que empeora al moverte.</p><p class="hn-pie">fuerzabasadaenevidencia.com · Pelayo Fernández Cidón, médico internista</p>'}
function pinta(){$('hn-doc').innerHTML=hoja()}
$('hn-imp').addEventListener('click',function(){pinta();var c=$('inf-print');if(c)c.remove();c=document.createElement('div');c.id='inf-print';c.className='hn-doc hn-hoja';c.innerHTML=hoja();document.body.appendChild(c);document.documentElement.classList.add('imprime-inf');
  var fin=function(){document.documentElement.classList.remove('imprime-inf');var x=$('inf-print');if(x)x.remove();removeEventListener('afterprint',fin)};addEventListener('afterprint',fin);print()});
try{var g=(JSON.parse(localStorage.getItem('fbe-resultados')||'{}')||{})['silla-camara.html'];if(g&&g.h&&g.h[0]&&g.h[0].v)$('hn-t').value=g.h[0].v}catch(e){}
var F=document.querySelector('.tool-form');F.addEventListener('input',pinta);F.addEventListener('change',pinta);pinta();
})();'''.replace('__EJ__', json.dumps([{'k': k, 't': t, 'v': vs, 's': _hn_svg(k)} for k, t, vs in HN_EJ], ensure_ascii=False)).replace('__D__', json.dumps([list(d) for d in HN_D], ensure_ascii=False))
tool_pagina('hoja-nevera.html', 'Hoja para la nevera',
    'Los cuatro ejercicios de fuerza para hacer en casa a partir de los 60, en una hoja con tus días y casillas para marcar. Para imprimir o guardar en PDF.',
    'Cuatro ejercicios, tres días, una nevera',
    'Elige la variante de cada ejercicio, los días y el momento. Sale una hoja con casillas para marcar, lista para imprimir. Lo que está a la vista se hace.',
    HN_FORM, HN_RES,
    '''<p>Son los cuatro ejercicios de mi vídeo <a href="videos.html#v-EmNY6KhbAUg">«Más de 60: 4 ejercicios de fuerza para hacer en casa»</a>: todos caben en la cocina y ocupan un cuarto de hora.</p>
<p>Empieza por la primera variante de cada uno. Cuando salgan quince repeticiones con facilidad, vuelve aquí, sube una y saca otra hoja.</p>
<p>Esto es <b>el arranque</b>. El objetivo es que dentro de unos meses entrenéis con cargas de verdad y con alguien que os enseñe.</p>
<p>Lo difícil no son los ejercicios, es seguir haciéndolos. Hazlo con ellos la primera vez. Si luego te vas lejos, <a href="entrena-con-tus-padres.html">mándales los ejercicios al móvil</a>, con dibujos y una voz que cuenta. Y mídeles antes con <a href="silla-camara.html">la prueba de la silla</a>: ver que el tiempo baja es lo que engancha.</p>''',
    [], HN_JS, slug='hoja')
HERR_MAS.append(('hoja-nevera.html', 'hoja', 'hoja', 'Hoja para la nevera', 'Cuatro ejercicios en casa, con tus días y casillas para marcar. Para imprimir.'))
