#!/usr/bin/env python3
"""Genera ca/index.html a partir de index.html.

Uso: python3 traducir.py
Edita siempre index.html y, si cambias un texto, su traducción aquí.
Si un texto de la lista ya no existe en index.html, el script falla y dice cuál.
"""
from pathlib import Path
from urllib.parse import quote

BASE = Path(__file__).parent
WEB = 'https://arnauinfante.github.io/allsetflow/'
q = lambda t: quote(t, safe="()")

TEXTOS = {
    # Cabecera del documento
    '<html lang="es">': '<html lang="ca">',
    f'<link rel="canonical" href="{WEB}">': f'<link rel="canonical" href="{WEB}ca/">',
    f'<meta property="og:url" content="{WEB}">': f'<meta property="og:url" content="{WEB}ca/">',
    'content="es_ES"': 'content="ca_ES"',
    'assets/og.jpg': 'assets/og-ca.jpg',
    'href="assets/': 'href="../assets/',
    'url(assets/': 'url(../assets/',
    'Allsetflow, automatizaciones para negocios': 'Allsetflow, automatitzacions per a negocis',
    'Automatizo tareas repetitivas y conecto los programas que ya usa tu negocio, con precio cerrado.': 'Automatitzo tasques repetitives i connecto els programes que ja fa servir el teu negoci, amb preu tancat.',
    'Allsetflow. Deja de copiar datos a mano. Automatizaciones para negocios.': 'Allsetflow. Deixa de copiar dades a mà. Automatitzacions per a negocis.',
    # Menú
    'Allsetflow, ir al inicio': 'Allsetflow, anar a l’inici',
    'aria-label="Menú"': 'aria-label="Menú"',
    '>Servicios</a>': '>Serveis</a>',
    '>Cómo trabajo</a>': '>Com treballo</a>',
    '>Dudas</a>': '>Dubtes</a>',
    '>Contacto</a>': '>Contacte</a>',
    '<a href="./" lang="es" hreflang="es" aria-label="Español" aria-current="page">': '<a href="../" lang="es" hreflang="es" aria-label="Español">',
    '<a href="ca/" lang="ca" hreflang="ca" aria-label="Català">': '<a href="./" lang="ca" hreflang="ca" aria-label="Català" aria-current="page">',
    # Portada
    'Deja de copiar datos a mano<': 'Deixa de copiar dades a mà<',
    'content="Deja de copiar datos a mano"': 'content="Deixa de copiar dades a mà"',
    'Automatizo tareas repetitivas y conecto los programas que ya usa tu negocio, como Excel, el correo o el calendario. Con precio cerrado y sin tecnicismos.': 'Automatitzo tasques repetitives i connecto els programes que ja fa servir el teu negoci, com ara Excel, el correu o el calendari. Amb preu tancat i sense tecnicismes.',
    'Cuéntame tu caso': 'Explica’m el teu cas',
    'Ver precios': 'Veure preus',
    'Elige un ejemplo': 'Tria un exemple',
    'Ejemplos ilustrativos con datos ficticios.': 'Exemples il·lustratius amb dades fictícies.',
    # Ejemplos
    '>Pedidos<': '>Comandes<', "'Pedidos'": "'Comandes'",
    '>Informes<': '>Informes<', "'Informes'": "'Informes'",
    '>Reservas<': '>Reserves<', "'Reservas'": "'Reserves'",
    '>Clientes<': '>Clients<', "'Clientes'": "'Clients'",
    'Llega un pedido por correo': 'Arriba una comanda per correu',
    '24 unidades, entrega el jueves': '24 unitats, lliurament dijous',
    'Anotado en tu hoja': 'Anotada al teu full',
    'Cliente, cantidad y fecha': 'Client, quantitat i data',
    'Albarán preparado': 'Albarà preparat',
    'Listo para revisar': 'A punt per revisar',
    'Equipo avisado': 'Equip avisat',
    'Mensaje al almacén': 'Missatge al magatzem',
    'Es lunes, 8:00': 'És dilluns, 8:00',
    'Toca el informe semanal': 'Toca l’informe setmanal',
    'Tres Excel reunidos': 'Tres Excel reunits',
    'Ventas, compras y stock': 'Vendes, compres i estoc',
    'Informe terminado': 'Informe acabat',
    'Con los totales calculados': 'Amb els totals calculats',
    'Enviado por correo': 'Enviat per correu',
    'A quien tú decidas': 'A qui tu decideixis',
    'Un cliente reserva en la web': 'Un client reserva al web',
    'Martes a las 17:30': 'Dimarts a les 17:30',
    'Hueco ocupado': 'Hora ocupada',
    'En el calendario del equipo': 'Al calendari de l’equip',
    'Confirmación enviada': 'Confirmació enviada',
    'Con hora y dirección': 'Amb hora i adreça',
    'Recordatorio programado': 'Recordatori programat',
    'Un día antes de la cita': 'Un dia abans de la cita',
    'Das de alta a un cliente': 'Dones d’alta un client',
    'Lo escribes una sola vez': 'L’escrius una sola vegada',
    'Copiado al otro programa': 'Copiat a l’altre programa',
    'Con los mismos datos': 'Amb les mateixes dades',
    'Ficha creada': 'Fitxa creada',
    'En la carpeta del cliente': 'A la carpeta del client',
    'Aviso si falta algo': 'Avís si falta alguna cosa',
    'Por ejemplo, el teléfono': 'Per exemple, el telèfon',
    # Calculadora
    '¿Cuánto te cuesta hacerlo a mano?': 'Quant et costa fer-ho a mà?',
    'Piensa en una tarea que repites cada semana y mueve los controles.': 'Pensa en una tasca que repeteixes cada setmana i mou els controls.',
    'Veces por semana': 'Vegades per setmana',
    'Minutos cada vez': 'Minuts cada vegada',
    'Coste de una hora de trabajo': 'Cost d’una hora de feina',
    '</b> horas al año': '</b> hores l’any',
    'Son unos <b id="euros">2.760 €</b> al año': 'Són uns <b id="euros">2.760 €</b> l’any',
    'Automatizar una tarea cuesta desde 600 € sin IVA.': 'Automatitzar una tasca costa des de 600 € sense IVA.',
    'Con estas cifras quizá no compense automatizarlo. Si es así, te lo diré.': 'Amb aquestes xifres potser no surt a compte automatitzar-ho. Si és així, t’ho diré.',
    'Quiero recuperar estas horas': 'Vull recuperar aquestes hores',
    q('Quiero recuperar estas horas'): q('Vull recuperar aquestes hores'),
    'Calculado con 46 semanas de trabajo al año.': 'Calculat amb 46 setmanes de feina l’any.',
    'Tengo una tarea que repito ${v} veces por semana y me lleva ${m} minutos cada vez. Son unas ${h} horas al año.': 'Tinc una tasca que repeteixo ${v} vegades per setmana i em porta ${m} minuts cada vegada. Són unes ${h} hores l’any.',
    'La tarea es:': 'La tasca és:',
    'Uso estos programas:': 'Faig servir aquests programes:',
    "'es-ES'": "'ca-ES'",
    # Demo
    'Pruébalo con un pedido': 'Prova-ho amb una comanda',
    'Esta demo lee un correo y saca los datos para tu hoja de cálculo. Cambia el texto y mira el resultado.': 'Aquesta demo llegeix un correu i n’extreu les dades per al teu full de càlcul. Canvia el text i mira’n el resultat.',
    'Correo recibido': 'Correu rebut',
    'Hola, buenos días:': 'Hola, bon dia:',
    'Necesitamos este pedido para el jueves 14 de enero:': 'Necessitem aquesta comanda per al dijous 14 de gener:',
    '- 24 cajas de vasos': '- 24 caixes de gots',
    '- 10 paquetes de servilletas': '- 10 paquets de tovallons',
    'Si hay algún problema, llamadnos al 600 000 000.': 'Si hi ha cap problema, truqueu-nos al 600 000 000.',
    '\nGracias,\n': '\nGràcies,\n',
    'Cafetería Ejemplo': 'Cafeteria Exemple',
    r'\n\nSi hay[^\n]*': r'\n\nSi hi ha[^\n]*',
    'Datos extraídos': 'Dades extretes',
    '>Cliente</th>': '>Client</th>', '>Entrega</th>': '>Lliurament</th>', '>Teléfono</th>': '>Telèfon</th>',
    '>Línea 1</th>': '>Línia 1</th>', '>Línea 2</th>': '>Línia 2</th>',
    '<td>jueves 14 de enero</td>': '<td>dijous 14 de gener</td>',
    '24 × cajas de vasos': '24 × caixes de gots',
    '10 × paquetes de servilletas': '10 × paquets de tovallons',
    'Cliente:fin': 'Client:fin', 'Entrega:txt': 'Lliurament:txt', "'Teléfono':txt": "'Telèfon':txt",
    "'Línea '": "'Línia '", "'Líneas'": "'Línies'",
    'Falta este dato': 'Falta aquesta dada',
    "['Cliente','Entrega','Teléfono','Cantidad','Producto']": "['Client','Lliurament','Telèfon','Quantitat','Producte']",
    'Descargar para Excel': 'Descarregar per a Excel',
    'Probar sin teléfono': 'Provar sense telèfon',
    'Restaurar ejemplo': 'Restaurar l’exemple',
    "'pedido.csv'": "'comanda.csv'",
    'Es una demo sencilla con datos ficticios. El texto se procesa en tu navegador y no se envía a ningún sitio.': 'És una demo senzilla amb dades fictícies. El text es processa al teu navegador i no s’envia enlloc.',
    # Servicios
    'Servicios y precios': 'Serveis i preus',
    'Automatizar una tarea</h3>': 'Automatitzar una tasca</h3>',
    'Un proceso manual concreto, de principio a fin: informes, correos, hojas de cálculo o documentos.': 'Un procés manual concret, de principi a fi: informes, correus, fulls de càlcul o documents.',
    'Conectar programas': 'Connectar programes',
    'Tus datos pasan de una herramienta a otra sin volver a escribirlos, con aviso si algo falla.': 'Les teves dades passen d’una eina a una altra sense tornar-les a escriure, amb avís si alguna cosa falla.',
    'Web para tu negocio': 'Web per al teu negoci',
    'Hasta cinco secciones, adaptada al móvil, con contacto y textos revisados contigo.': 'Fins a cinc seccions, adaptat al mòbil, amb contacte i textos revisats amb tu.',
    'Mantenimiento': 'Manteniment',
    'Supervisión, copias de seguridad y pequeños cambios para lo que hayamos puesto en marcha.': 'Supervisió, còpies de seguretat i petits canvis per al que hàgim posat en marxa.',
    '<i>desde</i>': '<i>des de</i>',
    '<i>al mes, desde</i>': '<i>al mes, des de</i>',
    'Precios sin IVA. Antes de empezar recibes un presupuesto cerrado según tu caso.': 'Preus sense IVA. Abans de començar reps un pressupost tancat segons el teu cas.',
    # Proceso
    'Sabes el precio antes de empezar': 'Saps el preu abans de començar',
    '>Hablamos<': '>Parlem<',
    'Una llamada gratuita de 20 minutos para entender la tarea y ver si compensa.': 'Una trucada gratuïta de 20 minuts per entendre la tasca i veure si surt a compte.',
    '>Presupuesto<': '>Pressupost<',
    'Te envío qué incluye, cuánto cuesta y cuándo estará listo.': 'T’envio què inclou, quant costa i quan estarà a punt.',
    '>Prueba<': '>Prova<',
    'Lo ves funcionar con ejemplos tuyos y pides ajustes antes de usarlo.': 'Ho veus funcionar amb exemples teus i demanes ajustos abans de fer-ho servir.',
    '>Entrega</h3>': '>Lliurament</h3>',
    'Lo dejo en marcha, te explico cómo usarlo y corrijo fallos durante 30 días.': 'Ho deixo en marxa, t’explico com fer-ho servir i corregeixo errors durant 30 dies.',
    # Sobre mí y dudas
    'Hablas con quien lo construye': 'Parles amb qui ho construeix',
    'Soy Arnau, la persona detrás de Allsetflow. Soy ingeniero de software cerca de Barcelona, con 7 años de experiencia profesional. He desarrollado aplicaciones web, integraciones y sistemas de datos con Java, Python y Angular.': 'Soc l’Arnau, la persona que hi ha darrere d’Allsetflow. Soc enginyer de programari a prop de Barcelona, amb 7 anys d’experiència professional. He desenvolupat aplicacions web, integracions i sistemes de dades amb Java, Python i Angular.',
    'Compagino estos proyectos con mi trabajo como ingeniero. Por eso acepto pocos a la vez y acordamos plazos realistas.': 'Compagino aquests projectes amb la meva feina d’enginyer. Per això n’accepto pocs alhora i acordem terminis realistes.',
    'Trabajo en remoto, en catalán, castellano o inglés.': 'Treballo en remot, en català, castellà o anglès.',
    '¿Tengo que cambiar de programas?': 'He de canviar de programes?',
    'Normalmente no. Primero miro si los que ya usas permiten conectarse o exportar datos. Si alguno no lo permite, te lo digo antes de presupuestar.': 'Normalment no. Primer miro si els que ja fas servir permeten connectar-se o exportar dades. Si algun no ho permet, t’ho dic abans de fer el pressupost.',
    '¿Y si no compensa automatizarlo?': 'I si no surt a compte automatitzar-ho?',
    'Te lo diré en la primera llamada. Si la tarea ocupa pocas horas al año, a veces basta con una buena plantilla.': 'T’ho diré a la primera trucada. Si la tasca ocupa poques hores l’any, de vegades n’hi ha prou amb una bona plantilla.',
    '¿De quién es lo que construyes?': 'De qui és el que construeixes?',
    'Tuyo, una vez pagado el proyecto. Te entrego el código y los accesos.': 'Teu, un cop pagat el projecte. Et lliuro el codi i els accessos.',
    '¿Qué pasa con los datos de mis clientes?': 'Què passa amb les dades dels meus clients?',
    'Uso solo los necesarios y acordamos por escrito cómo se tratan. Siempre que se pueda, las pruebas se hacen con datos ficticios.': 'Només faig servir les necessàries i acordem per escrit com es tracten. Sempre que es pugui, les proves es fan amb dades fictícies.',
    # Contacto
    '¿Qué tarea te quitarías de encima?': 'Quina tasca et trauries de sobre?',
    'Escríbeme qué haces a mano, cada cuánto y con qué programas.': 'Escriu-me què fas a mà, cada quan i amb quins programes.',
    q('Quiero automatizar una tarea'): q('Vull automatitzar una tasca'),
    q('Quiero una llamada de 20 minutos'): q('Vull una trucada de 20 minuts'),
    q('Me gustaría hablar contigo sobre esta tarea:'): q('M’agradaria parlar amb tu sobre aquesta tasca:'),
    q('Me va bien (día y hora):'): q('Em va bé (dia i hora):'),
    q('Mi teléfono:'): q('El meu telèfon:'),
    'Escribir correo': 'Escriure correu',
    'Pedir llamada gratuita': 'Demanar trucada gratuïta',
    'Copiar dirección': 'Copiar adreça',
    'Dirección copiada': 'Adreça copiada',
    'Seleccionada: cópiala': 'Seleccionada: copia-la',
    'Allsetflow, de Arnau Infante Pinós. Automatizaciones, integraciones y webs para pequeños negocios.': 'Allsetflow, d’Arnau Infante Pinós. Automatitzacions, integracions i webs per a petits negocis.',
}


def main():
    html = (BASE / 'index.html').read_text(encoding='utf-8')
    faltan = [t for t in TEXTOS if t not in html]
    if faltan:
        raise SystemExit('No están en index.html:\n- ' + '\n- '.join(faltan))
    # Primero los textos largos, para no romperlos al traducir los cortos que contienen.
    for es in sorted(TEXTOS, key=len, reverse=True):
        html = html.replace(es, TEXTOS[es])
    (BASE / 'ca').mkdir(exist_ok=True)
    (BASE / 'ca/index.html').write_text(html, encoding='utf-8')
    print('Generado ca/index.html')


if __name__ == '__main__':
    main()
