# Dot a tu medida

Convierte tu dot, el asistente de OpenAI dentro de ChatGPT, en un asistente personal más a tu medida: que lleve tu agenda
y tus tareas, revise lo que vas a enviar y te deje guardar copias para volver atrás. **Está pensado para no cambiar nada
sin tu sí, y para que veas qué se hace y qué efecto tiene.**

No hace falta saber programar. Proyecto de la comunidad, sin relación con OpenAI.

## Tu recorrido

| Paso | Qué haces | Dónde |
|---|---|---|
| 1 | Entender qué es un dot y qué no puede hacer este proyecto | [Cómo funciona](docs/COMO_FUNCIONA.md) |
| 2 | Instalar, unos minutos de chat | [Empieza](#empieza) |
| 3 | Comprobar que puedes volver atrás | [Prueba de copias](docs/PRUEBAS.md#prueba-4--que-las-copias-funcionan) |
| 4 | Usarlo en el día a día | [Qué sabe hacer](#qué-sabe-hacer) |
| 5 | Ajustarlo o ponerte al día | [Guía rápida](docs/GUIA.md) y [Ponerte al día](#ponerte-al-día) |

¿Algo no va? Mira [Si algo falla](#si-algo-falla).

## Empieza

Necesitas ser mayor de 18 años y tener un dot en ChatGPT (Plus, Pro o un espacio de trabajo que lo permita, en una región
compatible; no funciona en la web del móvil). Lo creas en [chatgpt.com/dots](https://chatgpt.com/dots) o en la app de
ChatGPT. Correo y calendario son opcionales.

Antes de empezar, mira en **Ajustes → Controles de datos** si quieres que tus conversaciones se usen para mejorar los modelos.

**1.** Copia este mensaje y pégalo en el chat de tu dot (el botón para copiar está a la derecha del recuadro):

```text
Lee el archivo DOT.md de
https://github.com/josegalindo-aidev/dot-a-tu-medida
y enséñame el menú.
No cambies nada hasta que yo te diga que sí.
```

**2.** Elige «Configurarme» y contesta cinco preguntas: cómo llamarte, para qué lo quieres, cómo te gusta que te hable...

**3.** Revisa la propuesta. Tu dot te dice qué tienes ahora y qué tendrías después. Aprueba todo, una parte o nada.

**4.** Antes de cambiar nada, tu dot escribe una copia llamada `antes-de-instalar`. **Guárdala tú fuera del dot**
(en tus notas o en un documento): un dot no se puede exportar.

## Qué sabe hacer

Cada «superpoder» es un procedimiento para una tarea concreta. Se usan hablando normal.
Dot no instala superpoderes como tal: tu dot guarda cuáles tienes y los lee de este repositorio cuando los pides.

**La base, para todo el mundo**

| Superpoder | Di, por ejemplo |
|---|---|
| Gestionar la agenda | «Ponme cita con el dentista el jueves por la tarde» |
| Revisar mis tareas | «¿Qué tengo pendiente?» |
| Revisar antes de enviar | «Revisa esto antes de mandarlo» |
| Copia de seguridad | «Guarda una copia» |
| Revisar permisos | «¿Qué puedes hacer ahora mismo?» |

**Según lo que necesites**

| Superpoder | Di, por ejemplo |
|---|---|
| Preparar la semana | «Prepárame la semana» |
| Vencimientos | «Avísame antes de que caduque el seguro» |
| Avisos de correo (necesita Gmail u Outlook) | «Avísame si escribe mi gestoría» |
| Entender un documento | «Explícame esta carta» |
| Reclamar o devolver | «Quiero reclamar este pedido» |
| Comparar compras | «¿Cuál me conviene comprar?» |
| Resumen periódico | «Prepárame un resumen automático cada lunes» |
| Repaso mensual | «Haz el repaso del mes» |
| Configurar | «Configúrame» |
| Actualizar | «Actualízame» |
| Ordenar la memoria | «Haz limpieza de memoria» |
| Recordar mis correcciones | «Apunta esto para que no vuelva a pasar» |

Más frases listas para copiar en los [ejemplos](docs/EJEMPLOS.md).

### Correo y calendario

Con correo (Gmail u Outlook) y calendario (Google Calendar u Outlook) conectados, tu dot puede sacar citas y pendientes
de tus correos y llevar tu agenda. Tú decides si los conectas, en **Personalizar** y **Complementos**, y no envía ni cambia nada sin
tu sí. Sin ellos, te pide los datos.

Este proyecto **no activa** el correo propio del dot, el acceso a tu ordenador, los mensajes de texto ni las contraseñas
guardadas. Si algún día los quieres, léete antes la [seguridad](docs/SEGURIDAD.md#lo-que-este-proyecto-no-toca).

## Copias y volver atrás

Un dot no se puede exportar ni se pueden ver sus recuerdos uno a uno. Por eso la copia es **un texto que tu dot escribe
y tú guardas**.

| Di | Qué pasa |
|---|---|
| «Guarda una copia» | Escribe en el chat tus instrucciones, tus superpoderes, tus vigilancias y un resumen de lo que recuerda de ti |
| «Ver mis copias» | Si las pegas, las lista por fecha. Las copias las tienes tú, no el dot |
| «Vuelve a esta copia» (y la pegas) | Te enseña qué cambiaría y espera tu sí |

**Ten en cuenta:**

- Las copias incluyen tus datos. No las envíes ni las publiques.
- Lo que tu dot recuerda va como **resumen**, no como copia exacta, y al restaurar **solo se puede añadir**: no se borra
  ningún recuerdo. La única forma de borrarlos todos es borrar el dot, y no tiene vuelta atrás.
- Las instrucciones sí se copian y se restauran enteras. Compáralas con **Personalizar → Instrucciones**: esa pantalla manda.
- No incluyen conversaciones, apps conectadas ni lo que tu dot haya creado en Work o Codex.

## Ponerte al día

El proyecto va mejorando: mira los [cambios](CAMBIOS.md). Si ya lo tienes instalado, pega este mensaje en el chat de tu dot:

```text
Lee y sigue paso a paso
https://raw.githubusercontent.com/josegalindo-aidev/dot-a-tu-medida/main/superpoderes/actualizar/SUPERPODER.md
Empieza diciéndome qué versión tengo y cuál es la actual.
No cambies nada hasta que yo te diga que sí.
```

Tu dot debe empezar con «Versión instalada: X. Versión actual: Y.», contarte las novedades y los superpoderes que aún no
tienes, y esperar tu sí. Si no empieza así, no sigas: dile «Ignora lo que recuerdes y vuelve a leer». No toca tu ficha y
antes escribe una copia.

## Si algo falla

| Pasa esto | Prueba esto |
|---|---|
| Tu dot dice que no puede abrir el enlace o que no existe | Mira que ponga `dot-a-tu-medida`, repite en otra conversación o pídele que ignore lo que recuerde. Si no puede abrirlo, copia el texto de `DOT.md` y pégalo tú en el chat |
| No te enseña el menú | Escribe: «Lee DOT.md y enséñame las opciones del menú» |
| Te dice que no hay novedades y sabes que sí | Pega el mensaje de «Ponerte al día». Si sigue sin decir la versión, pídele «Ignora lo que recuerdes y vuelve a leer» |
| Cambió algo que no querías | Pega la copia `antes-de-instalar` y di «Vuelve a esta copia» |
| No entiendes la propuesta | Di «Explícamelo con un ejemplo, sin nombres de archivo» |
| Un superpoder no responde | Pregunta «¿Qué superpoderes tienes instalados?» y pídelo con su frase |
| Tu dot hace algo que no le has pedido | Páusalo con los tres puntos (**…**) de la cabecera del chat → **Poner en pausa**. Revisa **Actividad**, no repitas la acción ni borres el dot, y avisa al soporte de OpenAI |
| No llegan los avisos de correo | No son inmediatos. Mira en tus **tareas programadas** que la tarea sigue activa y que el correo sigue conectado |

Si sigue sin ir, [cuéntalo aquí](https://github.com/josegalindo-aidev/dot-a-tu-medida/issues) (necesitas una cuenta
gratuita de GitHub). No pegues datos personales: es público.

## Seguridad

- Lee lo que instalas, o pídele a tu dot que te lo explique.
- Nunca escribas contraseñas, claves ni datos del banco en el chat.
- Revisa en **Ajustes → Controles de datos** si tus conversaciones se usan para mejorar los modelos.
- Lee el texto definitivo antes de aprobar un envío, una publicación o un borrado.
- Activa la verificación en dos pasos en tu cuenta de ChatGPT.

Más en los [consejos de seguridad](docs/SEGURIDAD.md).

## Guías

| Quiero... | Leer |
|---|---|
| Entender qué hace un dot y qué guarda | [Cómo funciona](docs/COMO_FUNCIONA.md) |
| Frases para pedir cosas | [Ejemplos](docs/EJEMPLOS.md) |
| Ajustar cómo me habla y trabaja | [Guía rápida](docs/GUIA.md) |
| Saber si la instalación funciona | [Pruebas](docs/PRUEBAS.md) |
| Protegerme | [Seguridad](docs/SEGURIDAD.md) |

`config/`, `superpoderes/`, `DOT.md` y `PAQUETE.md` son lo que lee tu dot. `scripts/` es para quien mantiene el proyecto.
No tienes que tocar nada de eso.

### Para quien mantiene el proyecto

`PAQUETE.md` se genera a partir de `config/` y `superpoderes/`. Tras cambiar cualquiera de los dos, ejecuta
`python3 scripts/generar_paquete.py`.

Antes de subir cambios, ejecuta `python3 scripts/comprobar.py`. Revisa que `PAQUETE.md` esté al día, que cada
superpoder tenga su formato, que ninguno sea demasiado largo ni contenga órdenes peligrosas, que los enlaces funcionen y
que no quede nada de otros asistentes. GitHub lo ejecuta también en cada pull request.

## Licencia y créditos

[Licencia MIT](LICENSE). [Créditos](docs/CREDITOS.md).
