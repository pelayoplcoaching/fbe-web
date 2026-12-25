# El codigo de «Recomienda FBE Esencial» en la reserva. Lo ejecuta esencial.py solo con FBE_RECOMIENDA=1; apagado, esencial.html y esencial-reserva.html
# salen exactamente como sin esto. Para que el codigo llegue a Stripe hace falta tambien el cambio de la funcion (funcion.patch).
# Como funciona: ?de=ANA7K2 en la direccion (o escrito en el campo) -> sessionStorage, para que aguante el paso de esencial.html a la reserva -> la reserva
# lo manda a la funcion al abrir el pago. Al ponerlo o quitarlo se recarga la pagina, porque Stripe guarda los datos de la suscripcion al abrir la sesion.
_de_c = open('recomienda/codigo.mjs', encoding='utf-8').read(); _de_c = _de_c[_de_c.index('const S ='):_de_c.index('export function crea')].replace('export ', '').replace('\n', '')
_DE_GUARDA = '<script>(function(){' + _de_c + "var m=location.search.match(/[?&]de=([^&]+)/),c=m&&vale(decodeURIComponent(m[1]));if(c)try{sessionStorage.setItem('fbe-de',c)}catch(e){}})();</script>"
_DE_CAMPO = ('<div class="res-campo" id="r-cod"><label for="r-de">Código de quien te la recomendó <small>(si tienes)</small></label><div class="rcm-cf"><input id="r-de" name="de" type="text" autocomplete="off" '
    'autocapitalize="characters" spellcheck="false" maxlength="14" aria-describedby="r-de-a"><button type="button" class="btn peq" id="r-de-b">Usar</button></div>'
    '<p class="res-ayuda" id="r-de-a" aria-live="polite">Sin código también puedes reservar. Cuesta lo mismo.</p></div>\n    ')
_DE_JS = '<script>(function(){' + _de_c + """var D=document,q=new URLSearchParams(location.search),f=D.getElementById('r-form'),i=D.getElementById('r-de'),b=D.getElementById('r-de-b'),a=D.getElementById('r-de-a');if(!i)return;
function g(v){try{if(v===undefined)return sessionStorage.getItem('fbe-de')||'';if(v)sessionStorage.setItem('fbe-de',v);else sessionStorage.removeItem('fbe-de')}catch(e){}return ''}
var c=vale(q.get('de')||g());window.fbeDe=c;
function va(n){g(n);if(n)q.set('de',n);else q["delete"]('de');location.search=q.toString()}
if(c){i.value=c;i.readOnly=true;b.textContent='Quitar';a.textContent='Código puesto. Quien te lo dio se lleva un mes gratis o una comisión. A ti te cuesta lo mismo.'}
b.addEventListener('click',function(){if(c)return va('');var n=vale(i.value);if(n)return va(n);i.setAttribute('aria-invalid','true');a.textContent='Ese código no existe. Revísalo, o bórralo y sigue sin él.';i.focus()});
i.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();b.click()}});
f.addEventListener('submit',function(e){if(!c&&i.value.trim()){e.preventDefault();e.stopImmediatePropagation();b.click()}})})();</script>"""
def _de_fn(js):
    a = "+(prueba?'&prueba=1':'')"; assert js.count(a) == 1, 'campo.py: ha cambiado la llamada a la funcion en esencial-reserva.html'
    return js.replace(a, a + "+(window.fbeDe?'&de='+window.fbeDe:'')")
