[← Volver al inicio](../README.md)

# Cómo funciona un dot

No necesitas saber esto para usar el proyecto. Es para quien quiera entender qué se hace y qué efecto tiene.

Revisado el 2026-12-27 en la ayuda de OpenAI (fuentes al final). Dot cambia a menudo: fíate de lo que veas en tu
pantalla antes que de esta tabla.

## Qué es

Un dot es un asistente de OpenAI dentro de ChatGPT que sigue trabajando entre conversaciones. Tiene su propio ordenador y
navegador en la nube, usa las apps que le conectas y puede escribirte cuando necesita algo. Tú decides qué hace solo y
revisas su trabajo.

Las instrucciones admiten hasta **35.000 caracteres** (lo muestra la propia pantalla) y, según esa pantalla, tu dot puede
actualizarlas a partir de tus chats. Por eso conviene compararlas con las copias.

## Qué hay y cómo lo tocas

| Pieza | En cristiano | Dónde la ves o la cambias | Lo que este proyecto hace con ella |
|---|---|---|---|
| Nombre y avatar | Su DNI | Perfil, icono del lápiz | Nada, salvo que lo pidas |
| Instrucciones | Qué hace solo y cuándo te pregunta | **Personalizar → Instrucciones** (hasta 35.000 caracteres), o díselo en el chat | Las rellena con tu tono y tus normas, con tu sí |
| Memoria | Lo que recuerda de ti | **No se puede ver, editar ni borrar uno a uno.** Solo preguntándole | Guarda lo mínimo, avisando |
| Apps (plugins) | Tu correo, calendario, Slack... | **Personalizar** y **Complementos** | Te ofrece correo y calendario, sin conectar nada solo |
| Tareas programadas | Lo que vigila o repite | **Actividad** y **Scheduled** | Solo las que pidas, enseñándotelas antes |
| Ordenador en la nube | Su espacio de trabajo | Perfil, **Computers** y **Dispositivos** | Nada |
| Permisos y aprobaciones | Qué necesita tu sí | Instrucciones y la propia app | Las usa, no las toca |
| Pausa | Pararlo | Menú del perfil → **Pause** | Te dice dónde está |
| Borrar | Eliminar el dot y sus recuerdos | Menú del perfil → **Delete** | **Nunca lo propone.** No se puede deshacer |

## Lo que no existe en Dot y cómo se suple

| En otros asistentes | En Dot | Aquí |
|---|---|---|
| Archivos de personalidad que puedes editar | No hay: solo las instrucciones | `config/` son plantillas que se vuelcan en las instrucciones |
| Skills instalables | No están documentadas para uso general (la ayuda solo cita «local skills» si conectas tu ordenador) | `superpoderes/`: tu dot anota cuáles tienes en sus instrucciones y los lee de GitHub al pedirlos |
| Carpeta de copias | No hay exportación | Tu dot escribe la copia; **tú la guardas fuera** |
| Lista de rondas editable | Las tareas programadas, en **Scheduled** | `VIGILANCIAS.md` como plantilla |
| Borrar un recuerdo | Solo borrando todo el dot | «Ordenar la memoria» corrige hablando y avisa de lo que no se puede quitar. Los superpoderes no van en la memoria, así que sí se pueden quitar |

## Lo que no se ha podido confirmar

OpenAI no lo explica o las fuentes se contradicen. El proyecto no da por hecho nada de esta lista, y se comprueba en las
[pruebas](PRUEBAS.md). Que un dot abre el enlace de GitHub sí se ha comprobado en un dot real.

Sigue sin confirmarse:

- Si puede leer sus propias instrucciones palabra por palabra (las copias piden compararlas con la pantalla). En la
  prueba real, guardar y restaurar una copia funcionó.
- Si guarda archivos propios entre sesiones y dónde los ves.
- Qué planes tienen dot en tu región. La prensa y la ayuda de OpenAI no coinciden; manda la ayuda de OpenAI.

## Fuentes

- [Empezar con tu dot](https://help.openai.com/en/articles/20001530-getting-started-with-your-dot)
- [Privacidad, seguridad y protección de los dots](https://help.openai.com/en/articles/20001529-dots-privacy-security-and-safety-faqs)
- [Centro de privacidad de los dots](https://openai.com/security-and-privacy/dots-privacy/)
- [Correo del dot](https://help.openai.com/en/articles/20001732)
- [Navegador en la nube de ChatGPT](https://help.openai.com/en/articles/20001280)
- [Dots en espacios de trabajo](https://help.openai.com/en/articles/20001554)
