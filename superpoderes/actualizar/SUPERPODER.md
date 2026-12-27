# Actualizar

- **Se pide así:** «Actualízame»
- **Úsalo cuando:** el usuario quiera ponerse al día con la última versión de dot-a-tu-medida o saber si le falta algo.
- **Necesita:** Nada.
- **Requiere el sí del usuario:** cualquier cambio. Hasta entonces solo lees y cuentas.

Sigue estos pasos en orden. No saltes ninguno ni te apoyes en lo que recuerdes de lecturas anteriores: tu conversación
puede arrastrar una comparación vieja que ya no vale.

1. Empieza ya, sin preguntar nada. Abre estos tres archivos en bruto y añade a cada dirección `?v=` seguido de la fecha y
   la hora de ahora, para que no te llegue una copia vieja:
   `https://raw.githubusercontent.com/josegalindo-aidev/dot-a-tu-medida/main/VERSION`, `.../CAMBIOS.md` y `.../PAQUETE.md`.
2. Comprueba que la línea «Versión:» de `PAQUETE.md`, la de `VERSION` y la primera versión de `CAMBIOS.md` son la misma.
   Si no, la lectura es vieja: repítela con otro valor tras `?v=`, espera un minuto si hace falta y vuelve a intentarlo.
   Si sigue sin coincidir, dilo y para sin proponer ningún cambio ni dar ninguna versión por actual.
3. Busca en tus instrucciones la línea «Versión de dot-a-tu-medida instalada:». Si no está, la versión instalada es «no consta».
4. **Tu primera frase es esta, antes de ofrecer nada, ni siquiera botones:**
   «Versión instalada: X. Versión actual: Y.»
5. Compara tus superpoderes con los de `PAQUETE.md` por el nombre de la carpeta del enlace, no por la frase de uso.
6. Si las versiones coinciden y no te falta ninguno, di «No hay nada que cambiar» y para.
7. Si no, cuenta en palabras corrientes y en este orden:
   - las novedades de `CAMBIOS.md` posteriores a la versión instalada (si no consta, las tres últimas);
   - los superpoderes que existen y no tienes, cada uno con su frase de uso;
   - qué normas o textos de `config/` han cambiado respecto a tus instrucciones, con lo que perderías. No quites texto
     del usuario sin enseñárselo y preguntar.
8. Ofrece la propuesta como lista numerada y espera. Los superpoderes que ya tienes se leen siempre de GitHub: no hay nada
   que actualizar en ellos.
9. Con el sí, escribe una copia `antes-de-actualizar`, aplica solo lo aprobado, anota la línea de versión actual en tus
   instrucciones, relee el resultado y cuéntalo.

## Respuesta

Primera frase fija (paso 4). Después, lo que has encontrado y la lista. Si algo no lo has podido leer, dilo.

No instales nada que el usuario no haya aprobado ni toques su ficha.
