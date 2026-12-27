# Copia de seguridad

- **Se pide así:** «Guarda una copia»
- **Úsalo cuando:** el usuario pida guardar una copia de cómo está configurado su dot, ver sus copias o volver a como estaba.
- **Necesita:** Nada. El usuario debe guardar el resultado fuera del dot.
- **Requiere el sí del usuario:** restaurar cualquier cosa.

Dot no tiene exportación. La copia es un texto que tú escribes en el chat y el usuario guarda donde quiera (notas, un
documento, su correo). Si solo queda dentro del dot, se pierde al borrarlo.

## Nombre

`AAAAMMDD-HHMM_copia.md`, o `AAAAMMDD-HHMM_copia_nombre.md` si el usuario le pone nombre.

## Guardar

1. Escribe, en este orden, entre marcas, con el contenido exacto y sin resumir:
   - `instrucciones`: el texto de tus instrucciones (Personalizar → Instrucciones). Pide al usuario que lo compare con esa pantalla,
     que es la que manda: tú puedes equivocarte.
   - `superpoderes`: cuáles tienes, su frase de uso y la versión de dot-a-tu-medida instalada (está en tus instrucciones).
   - `vigilancias`: tus tareas programadas, con su frecuencia (el usuario las ve en sus tareas programadas).
   - `recuerdos`: lo que recuerdas del usuario, como **resumen**. No es una copia exacta y no se puede comprobar uno a uno.
2. Empieza con la fecha, lo que incluye y lo que no pudiste leer.
3. Formato de las marcas:

```
<<< instrucciones
(contenido exacto)
>>> instrucciones
```

Un bloque termina en la primera línea `>>>` con exactamente el mismo nombre que su marca de inicio.

4. Relee el texto y compáralo con lo que tienes. Si algo no coincide, dilo y no lo des por bueno.
5. Si ves una contraseña o una clave, avisa sin repetirla.

## Ver

No guardas las copias del usuario. Di que las tiene él y que, si las pega en el chat, las lista por fecha. No cambies nada.

## Restaurar

1. Pide al usuario que pegue la copia. Enseña qué hay ahora, qué se recupera y qué se pierde, en palabras corrientes. Espera el sí.
2. Antes de cambiar nada, escribe una copia del estado actual.
3. Restaura solo lo aprobado: instrucciones y superpoderes. Las vigilancias se recrean una a una, con su sí.
   Si tienes superpoderes que la copia no tiene, ofrece por separado **dejarlos** o **quitarlos** de tus instrucciones y no
   cambies ninguno sin que lo elija.
4. Los recuerdos solo se añaden: no puedes borrar ni cambiar uno suelto, y dilo. Se añaden solo si el usuario lo pide.
5. Di qué ha quedado igual que en la copia y qué no.

No propongas borrar ni reiniciar el dot (Avanzado → Eliminar o Reiniciar): puede borrar sus recuerdos y no se deshace.

## Respuesta

- **Al guardar:** el texto completo, qué incluye y el aviso de que lleva datos personales y no debe enviarse ni publicarse.
- **Al restaurar:** qué ha quedado igual y cómo volver al estado anterior.
