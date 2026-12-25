# «Recomienda FBE Esencial»: cómo funciona por dentro

Todo esto está APAGADO. La página (`recomienda.html`) se genera oculta y la reserva sale igual que sin esto. No se enciende sin el OK de Pelayo.

## Qué hay
- `codigo.mjs`: crea los códigos (nombre, dos signos al azar y uno de control) y dice si uno vale. El de control descubre las erratas sin consultar nada.
- `campo.py`: el campo «Código de quien te la recomendó» de `esencial-reserva.html` y el enlace `?de=CÓDIGO` en `esencial.html`. Solo con `FBE_RECOMIENDA=1`.
- `funcion.patch`: el cambio de la función de reservas (guarda el código en la suscripción de Stripe, dato `de`). SIN APLICAR: tocar `fuente/formularios/` publica la función y gasta créditos de Netlify.
- `cuentas.mjs`: a quién le toca un mes gratis y cuánto se le debe a cada entrenador. Solo calcula: no cambia nada en Stripe.
- Prueba: `node fuente/pruebas/recomienda.mjs`.

## Las reglas (Pelayo, 25/12/2026)
20 % de cada cuota sin IVA durante un año (doce cuotas mensuales o una anual). Un mes gratis por persona, 12 al año como mucho. Nada extra para quien llega. Pago cada trimestre desde 30 €; si no se llega, se suma al siguiente. Lo que lleva `_rec_pp()` en `recomienda.py` es propuesta y le falta su OK.

## Para encenderlo, en este orden
1. Tiene que haber plazas a la venta en la web. Las de fundador se cierran el 10/1/2027, y quien compra en el iPhone paga a Apple, donde no cabe ni código ni mes gratis.
2. OK de Pelayo a lo «por confirmar» → `REC_CONFIRMADO = True` en `recomienda.py`. Las reglas, a las condiciones de contratación.
3. `git apply fuente/recomienda/funcion.patch` y publicar la función (con su OK, nunca del 3 al 10/1). Hacer una reserva de prueba con un código y anularla.
4. Dar los códigos: `crea(nombre, usados)`. En Stripe, en la ficha de cada cliente, los datos `codigo` y `codigo_tipo` (`suscriptor` o `entrenador`). Cambiar datos en Stripe, solo con su OK.
5. `FBE_RECOMIENDA=1` fijo en `generar.sh`. La página entra sola en el mapa, en el buscador y con un enlace en `esencial.html`.
6. Mandar los dos correos (están en el documento del proyecto `claude/recomienda-esencial-estado.md`).

## Cada mes
Leer de Stripe suscripciones, facturas pagadas y clientes (solo lectura), pasarlos por `cuentas()` y enseñarle a Pelayo la lista. Con su OK, el mes gratis es un descuento del 100 % en la siguiente cuota de esa persona, y en la suscripción que lo dio se apunta `mes_dado` con la fecha para no darlo dos veces. A los entrenadores les paga él por transferencia, con factura; después se apunta `pagado_hasta` (por ejemplo `2027-T2`) en su ficha.

Los datos de clientes no se guardan nunca en este repositorio: es público.
