# Cambios

Lo que ha cambiado en cada versión, en palabras corrientes. La versión actual está en `VERSION` y al principio de `PAQUETE.md`.

## 1.3.0 · 2026-12-27

- Configurar es ahora un superpoder propio, con su cabecera y su comprobación, como actualizar y las copias. `DOT.md` queda
  como índice corto: aviso de seguridad, lo que el dot debe saber de sí mismo y el menú.
- La configuración usa los nombres de pantalla correctos y ya no dice «abre un chat nuevo», que en un dot con una sola
  conversación no sirve.
- Versión estable: instalar, copiar, restaurar, actualizar, tareas programadas y correo con instrucciones falsas están
  probados en un dot real.

## 1.2.3 · 2026-12-27

- Los textos usan los nombres de pantalla vistos en español: tareas programadas (en vez de «Scheduled»), Poner en pausa y
  Avanzado → Eliminar, en lugar de etiquetas en inglés.
- Nueva tabla de nombres en pantalla en `docs/COMO_FUNCIONA.md`, con lo verificado y lo que no.
- Se recoge la opción Avanzado → Reiniciar, de efecto no documentado: el proyecto no la propone.

## 1.2.2 · 2026-12-27

- Actualizar se detiene si `VERSION`, `PAQUETE.md` y `CAMBIOS.md` no dicen la misma versión, en vez de proponer cambios con una lectura a medias.

## 1.2.1 · 2026-12-27

- Actualizar es ahora un superpoder propio, con su mensaje en el README. Empieza siempre diciendo la versión instalada y la
  actual, lee los archivos con una marca para evitar copias viejas y no se apoya en comparaciones anteriores.

## 1.2.0 · 2026-12-27

- Las actualizaciones se comprueban por versión: tu dot anota la versión que tiene en sus instrucciones y te dice qué hay
  nuevo y qué superpoderes aún no tienes.
- Los superpoderes se anotan en una sección de las instrucciones, no en la memoria, con un aviso de que no conceden permisos ni cambian nada del repositorio. Así se ven, se copian y se pueden quitar de verdad.
- El dot puede cambiar sus propias instrucciones según tus chats. Ahora debe proponerlo y esperar tu sí, y el repaso
  mensual revisa si han cambiado sin que lo pidieras.
- Los textos usan los nombres de la pantalla en español (Personalizar, Instrucciones, Actividad). Las instrucciones admiten hasta 35.000 caracteres.
- La cartera (Wallet) de la pantalla queda como función que el proyecto no toca.

## 1.1.0 · 2026-12-27

- Superpoderes nuevos: resumen periódico y repaso mensual.
- Máximo de tres tareas programadas activas, con fecha de fin y solo lectura al ejecutarse.
- Pruebas de tareas programadas y de un correo con instrucciones falsas.

## 1.0.1 · 2026-12-27

- Cómo quitar un superpoder y cómo restaurar una copia con superpoderes de más.
- La prueba del enlace pide el título y la primera frase de `DOT.md`.

## 1.0.0 · 2026-12-27

- Primera versión: configuración, trece superpoderes, copias y restauración, y documentación para Dot.
