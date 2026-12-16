# Política de privacidad de ShopBoard — BORRADOR (español)

*Traducción del texto en inglés aprobado por Ben el 16 de dic. de 2026 (spec 25). No revisado por un abogado. Si el inglés y el español no coinciden, manda el inglés.*

**Versión 2027-01 · Vigente desde [fecha de publicación]**

Esta política cubre **shopboardhq.com**, la **lista de espera de ShopBoard** y la **app de ShopBoard** en app.shopboardhq.com. ShopBoard es operado por **Inspire Construction Services and Development, LLC, que hace negocios como ShopBoard** ("**nosotros**"), PO Box 331, Hereford, AZ 85615, hello@shopboardhq.com.

## 1. Dos tipos de información, dos papeles
- **La información sobre las empresas que usan ShopBoard** (el nombre y correo del Dueño, el plan, los cobros): **nosotros estamos a cargo de ella**, y esta política explica cómo la manejamos.
- **La información que una empresa pone en ShopBoard** sobre sus trabajadores y sus clientes (horarios, tarjetas de tiempo, fotos, mensajes, cotizaciones, etc.): **esa empresa está a cargo de ella.** Nosotros la guardamos y procesamos por ella, solo para operar ShopBoard, según nuestros [Términos de servicio](terms.html).
  - **Si usted trabaja para una empresa que usa ShopBoard**, su empleador decide qué se recopila y quién lo puede ver. Pregúntele primero; también puede escribirnos y le pasaremos su solicitud a su empleador.

## 2. Qué recopilamos
**En el sitio web y la lista de espera**
- Lo que escribe en el formulario de la lista de espera: nombre, correo, empresa, tamaño de cuadrilla y oficio.
- Su idioma, guardado solo en su navegador.
- Registros básicos del servidor de nuestro proveedor de hospedaje (dirección IP, tipo de navegador, páginas visitadas), para mantener el sitio funcionando y seguro.

**Cuando una empresa se registra**
- El nombre, correo y (si lo da) celular del Dueño; el nombre de la empresa, tamaño de cuadrilla, oficios, zona horaria e idioma.
- Para detener bots: una revisión de **Cloudflare**, y una forma revuelta (hash) de la dirección IP, guardada 30 días.
- Cobros: **Stripe** recibe la tarjeta. Nosotros guardamos el plan, su estado y fechas, y los números de referencia de Stripe; **nunca vemos ni guardamos el número completo de la tarjeta.**
- Cuándo aceptó el Dueño los Términos, y qué versión.

**Dentro de la app (lo que ponen la empresa y su gente)**
- **Personas:** nombres, correos, teléfonos, roles, cuadrillas, idioma y ajustes de notificaciones.
- **Trabajo:** trabajos, direcciones, el horario, reportes diarios, listas de revisión, listas de pendientes, equipo y reparaciones.
- **Tarjetas de tiempo:** horas de entrada y salida y la actividad o el trabajo. **La ubicación del teléfono se registra solo en el momento de marcar entrada y salida**; ShopBoard no sigue la ubicación de nadie entre una y otra. Si el teléfono no comparte la ubicación, marcar entrada sigue funcionando.
- **Mensajes:** mensajes del chat, sugerencias, y las fotos y archivos compartidos en ellos.
- **Fotos y archivos:** fotos y documentos de los trabajos, guardados por nosotros o en el propio Dropbox de la empresa.
- **Firmas y aprobaciones** en charlas de seguridad, análisis de riesgos del trabajo, reportes diarios, capacitación de seguridad y revisiones de calidad, con la hora en que se firmaron.
- **Informes de accidentes e incidentes**, que pueden incluir **detalles de lesiones y atención médica** de un trabajador.
- Solicitudes de **tiempo libre** y sus fechas.
- **Cotizaciones y cobros a los propios clientes de la empresa:** nombres, direcciones, teléfonos y correos de los clientes, precios, firmas, pagos registrados y órdenes de cambio.

**Del dispositivo**
- Si la persona permitió las notificaciones, y la dirección que su teléfono o navegador nos dio para enviarlas.
- El inicio de sesión, el idioma y los colores guardados en el navegador para que la app abra más rápido. No usamos cookies de publicidad ni rastreadores, y la app y el sitio web **no tienen herramientas de análisis**.
- Registros básicos del servidor, como en el sitio web.

## 3. Cómo la usamos
- Para operar ShopBoard: mostrarle a cada empresa su propia información, enviar las alertas, recordatorios y correos que configure, hacer PDF, traducir cuando la empresa active la traducción, y guardar respaldos.
- Para cobrar ShopBoard e informarle al Dueño sobre la cuenta (fin de la prueba, pagos fallidos, cambios a estos documentos).
- Para mantener ShopBoard seguro y arreglar problemas, incluso cuando una empresa nos pide ayuda.
- Para entender cómo se usa ShopBoard, con cifras que no identifican a nadie.
- Cuando la ley lo exija.

**No vendemos la información de nadie, no la usamos para publicidad y no la usamos para entrenar inteligencia artificial.**

## 4. Quién la maneja por nosotros
Estos servicios manejan información solo para darnos su servicio:

| Servicio | Qué hace | Dónde |
|---|---|---|
| **Supabase** | Guarda la base de datos, los archivos y los accesos de la app | Estados Unidos |
| **Hostinger** | Hospeda el sitio web y las páginas de la app, y pasa las solicitudes de la conexión con IA a Supabase (no guarda los registros de la app) | — |
| **Stripe** | Pagos con tarjeta y suscripciones | Estados Unidos |
| **Resend** | Envía los correos de la app (enlaces de acceso, alertas, cotizaciones, facturas) | Estados Unidos |
| **Cloudflare** | La revisión contra bots en la página de registro | Estados Unidos |
| **DeepL** o **Google Cloud Translation** | Traduce mensajes y notas de trabajo, **solo cuando la empresa activa la Traducción automática** | DeepL: Unión Europea; Google: Estados Unidos |
| Servicios de notificaciones de **Apple, Google y Mozilla** | Entregan las notificaciones a teléfonos y navegadores | Sus propios servicios |
| **Dropbox** (la cuenta propia de la empresa) | Guarda las fotos y archivos de los trabajos que la empresa decide guardar ahí | El Dropbox de la empresa, según los términos de Dropbox |

También compartimos información:
- **dentro de una empresa**, según lo permitan sus roles (por ejemplo, un capataz ve las tarjetas de tiempo de su cuadrilla);
- **con los propios clientes de una empresa**, cuando la empresa les envía una cotización, orden de cambio o factura;
- **con un asistente de IA que alguien de la empresa conecta a ShopBoard por su cuenta** (donde la empresa tiene esa función), que solo puede ver lo que esa persona tiene permitido ver, según los términos del proveedor de IA;
- **cuando la ley lo exija**, o para proteger la seguridad de las personas o nuestros derechos;
- **si ShopBoard pasa a otra empresa** (por ejemplo, una ShopBoard LLC que creemos), que mantendrá esta política.

## 5. Cómo la protegemos
- La información viaja cifrada entre su dispositivo y ShopBoard.
- **La información de cada empresa se mantiene separada por reglas dentro de la propia base de datos**, así que una empresa nunca puede ver la de otra; no solo se oculta en la pantalla.
- Dentro de una empresa, los roles deciden quién puede ver y cambiar qué (por ejemplo, solo las personas con permiso de ver pagos pueden ver los pagos).
- Solo las personas que operan ShopBoard pueden entrar a los servidores, y solo para mantenerlo funcionando o cuando una empresa pide ayuda.

Ningún sistema es perfecto. Si una filtración afecta su información, se lo avisaremos sin demora al Dueño de la empresa afectada, como lo exija la ley.

## 6. Cuánto tiempo la guardamos
- **Mientras una empresa usa ShopBoard:** mientras la empresa la conserve. Algunos registros se guardan a propósito y nadie de la empresa los puede borrar (formularios firmados, marcas de entrada, historial de cambios), porque son el historial de la empresa.
- **Cuando termina la cuenta de una empresa:** solo lectura por 90 días con Descargar todo, y luego **se borran todos sus registros, archivos y accesos**. Las copias de respaldo pueden durar hasta **30 días más** antes de desaparecer también.
- **Registros sin terminar:** se borran después de 7 días.
- **Registros de la revisión contra bots:** 30 días.
- **Registros de cobro:** se guardan el tiempo que exijan las leyes de impuestos y contabilidad, aun después de que termine una cuenta (por nosotros y por Stripe).
- **Lista de espera:** hasta que nos pida borrarla, o hasta que ya no la necesitemos para contactarle.
- Se guarda una línea corta de que una empresa existió y se borró, sin ninguna otra información, para saber que el borrado se hizo.

## 7. Sus opciones
- **Los Dueños** pueden ver, corregir y descargar toda la información de su empresa (**⬇ Descargar todo**) y pueden terminar la cuenta en cualquier momento.
- **Los trabajadores** pueden ver y corregir buena parte de su propia información en la app (perfil, idioma, notificaciones) y pedirle el resto a su empleador.
- **Cualquier persona** puede escribir a hello@shopboardhq.com para preguntar qué información tenemos sobre ella, corregirla o borrarla, o dejar de recibir mensajes. Respondemos en 30 días. Si la información pertenece a la cuenta de una empresa, podemos pasarle la solicitud a esa empresa.
- Las notificaciones se pueden apagar en la app o en el teléfono en cualquier momento.

## 8. Menores
ShopBoard es para negocios. Nadie menor de 16 años lo puede usar, y no recopilamos a sabiendas información de menores de 16 años.

## 9. Dónde se guarda la información
La información de ShopBoard se guarda en **Estados Unidos**. Si usa ShopBoard desde otro país, su información va a Estados Unidos.

## 10. Cambios
Si cambiamos esta política, actualizaremos esta página con una nueva versión y fecha. Para un cambio importante, le enviaremos un correo a cada Dueño con al menos 30 días de anticipación, y se le pedirá aceptarla en la app. Las versiones anteriores siguen disponibles en shopboardhq.com.

## 11. Idioma
Esta política está en inglés y en español. Si no coinciden, manda la versión en inglés.

## Contacto
Inspire Construction Services and Development, LLC, que hace negocios como ShopBoard · PO Box 331, Hereford, AZ 85615 · hello@shopboardhq.com
