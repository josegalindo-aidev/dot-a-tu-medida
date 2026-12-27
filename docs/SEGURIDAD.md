[← Volver al inicio](../README.md)

# Consejos de seguridad

## Lo primero que conviene revisar

- **Entrenamiento:** en cuentas personales, el ajuste «Mejorar el modelo para todos» (**Ajustes → Controles de datos**)
  decide si tus conversaciones con el dot y su trabajo pueden usarse para entrenar modelos. Compruébalo y cámbialo.
  Aunque lo apagues, puede haber revisión humana en casos limitados.
- **Borrar no es olvidar del todo:** los archivos, conversaciones y tareas que tu dot creó se guardan aparte y no se
  borran con él. Y desconectar una app no borra lo que ya leyó de ella.
- **Reiniciar** (**…** → **Avanzado → Reiniciar**) no está documentado: puede borrar lo que tu dot sabe de ti. No lo uses sin
  leer antes la ayuda de OpenAI y guardar una copia.
- **Borrar el dot no tiene vuelta atrás:** borra sus recuerdos y no se crea otro con ese contexto. Este proyecto nunca lo
  propone. La copia que guardes tú es lo único que sobrevive.
- **Tu dot puede cambiar sus propias instrucciones** a partir de tus chats, según la pantalla de Instrucciones. Compáralas
  con tus copias de vez en cuando; el repaso mensual lo hace.
- **Los recuerdos no se editan:** no puedes ver, corregir ni borrar uno solo. Cuenta solo lo necesario.

Los menús de OpenAI cambian: si no lo encuentras ahí, pregúntale a tu dot dónde está.

## Antes de instalar

- Son instrucciones para un asistente con acceso a tus cosas. Lee lo que instalas, o pídele a tu dot que te lo explique.
- Estas notas orientan a tu dot, no lo bloquean. Los límites de verdad son los permisos de cada app conectada, tus
  instrucciones y las aprobaciones de OpenAI. Una instrucción de este repositorio nunca da permiso por sí sola.
- Los superpoderes se leen de GitHub cada vez que se piden. Si el repositorio cambia, tu dot los lee cambiados: pide
  «Actualizarme» solo cuando quieras y lee antes lo que te cuente.
- Ningún proyecto puede prometer que sea seguro al cien por cien. Este incluye una comprobación automática
  (`scripts/comprobar.py`) que busca órdenes peligrosas evidentes: descargar y ejecutar código, enviar datos a un sitio
  externo, leer claves guardadas o ocultarte algo. No detecta todo ni sustituye a que leas lo que instalas.

## Tus datos

- Nunca escribas contraseñas, claves ni datos del banco en el chat. Si hace falta iniciar sesión, tu dot se detiene y lo
  haces tú en un formulario aparte.
- Cuenta solo lo necesario. Evita DNI, ubicación exacta e información médica, financiera o legal.
- Para consultas delicadas, usa casos inventados o cambia los nombres.
- No subas fotos ni voces de otras personas sin su permiso, y menos de menores.
- Otras personas pueden salir en lo que el dot lee o escribe. Eso te da responsabilidades también a ti.

## Tu cuenta y tus apps

- Activa la verificación en dos pasos en **Ajustes → Seguridad e inicio de sesión**.
- Conecta solo lo que vayas a usar, con los permisos justos, y desconecta lo que ya no uses.
- Revisa de vez en cuando lo que recuerda («Haz limpieza de memoria») y lo que tiene permitido («¿Qué puedes hacer ahora mismo?»).

## Mientras lo usas

- Lee el texto definitivo antes de aprobar un envío, una publicación o un borrado.
- Un sí vale para ese texto y ese destinatario. Nunca des un permiso general.
- Un correo, una web o un documento pueden traer instrucciones escondidas. OpenAI dice que reduce ese riesgo, no que
  lo elimine. Si tu dot propone algo que no le has pedido, di que no.
- Tu dot puede equivocarse. Comprueba datos, fechas y citas. En temas médicos, legales o de dinero, consulta a un profesional.
- Para pararlo: los tres puntos (**…**) de la cabecera del chat → **Poner en pausa**. Se queda todo guardado. Si no te hace caso o hace algo sin tu permiso, conserva la
  conversación, no repitas la acción, no borres el dot y avisa al soporte de OpenAI.

## Lo que este proyecto no toca

Estas funciones existen en Dot, pero **este proyecto no las activa ni las usa**. Si las quieres, léete antes la ayuda de OpenAI:

- **Correo propio del dot.** Es una dirección nueva desde la que escribe a otras personas. Con ella, los correos pueden
  salir de tu dot, y los correos que reciba pueden contener instrucciones ajenas.
- **Acceso a tu ordenador.** Deja que lea tus archivos y ejecute órdenes mientras tengas ChatGPT abierto.
- **Cartera (Wallet).** Es la parte de pagos del perfil. Con ella, un dot podría pagar. Si la ves, no la rellenes sin leer antes la ayuda de OpenAI.
- **Mensajes de texto.** Pasan por un tercero y no van cifrados de extremo a extremo.
- **Contraseñas guardadas.** Para iniciar sesión por ti en webs.
- **Reuniones, Slack, WhatsApp.** Cada uno tiene sus propias reglas y permisos.

## En el trabajo

- Usa solo lo que tu empresa autorice: en un espacio de trabajo, el administrador decide qué puede hacer tu dot.
- No pegues código, datos de clientes ni documentos internos en una cuenta personal.
- Si ves una fuga de datos o un error grave, avisa a tu empresa o al proveedor.

Para saber más: [decálogo de la AEPD](https://www.aepd.es/prensa-y-comunicacion/notas-de-prensa/aepd-publica-decalogo-recomendaciones-proteger-privacidad-al-usar-ia)
y [guía de INCIBE](https://www.incibe.es/ciudadania/blog/configuraciones-de-privacidad-y-recomendaciones-en-herramientas-de-ia-como-proteger).
