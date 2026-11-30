# Genera la web bilingüe de MDI Latam: site/index.html (ES) y site/en/index.html (EN).
# Editar los textos en el diccionario T y volver a correr: python3 build.py
import pathlib, re

import os
PREVIEW = os.environ.get("PREVIEW") == "1"
VARIANT = os.environ.get("VARIANT","a")   # a = Técnica · b = Editorial clara · c = Sala de operaciones
VARIANTS = {
  "a": {"order": ["HERO","PROOF","BANNERS","ABOUT","LAB","ECO","PHOTO","METHOD","PROCESS","MAP","BAND","CONTACT"]},
  "b": {"order": ["HERO_B","PROOF","ABOUT","ECO","METHOD","PROCESS","MAP","BAND","CONTACT"]},
  "c": {"order": ["HERO_C","PROOF","ECO","PROCESS","ABOUT","METHOD","BAND","CONTACT"]},
}
COVERAGE = ["Chile"]   # países con operación a destacar en el mapa, p.ej. ["Uruguay","Chile"] (nombres en inglés de Natural Earth)   # vista previa sin mails (para compartir)
ROOT = pathlib.Path(os.environ.get("OUT", pathlib.Path(__file__).parent))
SITE_URL = "https://www.mdilatam.com"   # cambiar si el dominio final es otro
FORM_TO = "administracion@mdilatam.com"
FORM_CC = "m.bazarian@mdilatam.com"
NOINDEX = False   # True = Google no la muestra (modo presentación). Poner False cuando se apruebe.
# Marcas con las que trabajamos: (archivo, nombre, sitio, grupo, color de marca para el texto provisorio)
# grupo: "fab" = fabricante de celulares · "op" = operadora · "seg" = aseguradora
# Logos oficiales EN COLOR: guardar assets/marcas/<archivo>.svg (o .png) y volver a correr build.py.
# Mientras no estén, se muestra el nombre con el color de la marca (provisorio).
# Si existe assets/marcas/<archivo>-simbolo.svg, se muestra el símbolo oficial junto al nombre.
# Ya están: samsung.svg y honor.svg (logotipos) y los símbolos de Motorola, Huawei y Xiaomi.
# Faltan: claro, personal y assurant (pedir los archivos oficiales).
# Chile: las 4 operadoras grandes son Entel, Movistar, WOM y Claro (Subtel). Confirmar con cuáles se trabaja
# y sumarlas acá (ya está movistar-simbolo.svg) y en COUNTRIES → cl → partners.
BRANDS = [
  ("motorola","Motorola","https://www.motorola.com","fab","#E1140A"),
  ("samsung","Samsung","https://www.samsung.com","fab","#1428A0"),
  ("huawei","Huawei","https://consumer.huawei.com","fab","#C7000B"),
  ("honor","Honor","https://www.honor.com","fab","#0B0B0F"),
  ("xiaomi","Xiaomi","https://www.mi.com","fab","#FF6900"),
  ("claro","Claro","https://www.claro.com.ar","op","#DA291C"),
  ("personal","Personal","https://www.personal.com.ar","op","#0097CE"),
  ("assurant","Assurant","https://www.assurant.com","seg","#00395D"),
]
# Países: al hacer clic en el mapa o en la pestaña se ve con quién trabajamos y el laboratorio de cada país.
# Completar lo que falta de Chile (dirección, partners y fotos) y volver a correr build.py.
COUNTRIES = [
  {"code":"ar","geo":"Argentina","addr":"Balboa 220, Buenos Aires, Argentina","maps_q":"Balboa 220, Buenos Aires, Argentina",
   "partners":["motorola","samsung","huawei","honor","xiaomi","claro","personal","assurant"],
   "photos":["lab/lab-1-puestos.jpg","lab/lab-2-linea.jpg","lab/lab-7-pasillo.jpg"]},
  {"code":"cl","geo":"Chile","addr":"","maps_q":"",            # PENDIENTE: dirección del laboratorio en Chile
   "partners":[],                                               # PENDIENTE: operadoras y marcas en Chile
   "photos":[]},                                                # PENDIENTE: fotos (pedir a Dani)
]
# Ajuste óptico fino por marca (1 = sin ajuste). Assurant tiene letra fina y gris: se agranda un poco.
LOGO_OPTICO = {"assurant": 1.22, "personal": 1.05, "samsung": 1.08}
# Ilustraciones 3D granuladas (assets/ilus/, se generan con ilus/gen.py)
FLOW_ILUS = ["caja","lupa","chip","escudo","celular"]               # una por paso del proceso
METHOD_ILUS = {"precision":"engranaje","traza":"celular","talento":"escudo","circular":"bateria"}
MARQUEE = {
  "es": ["Diagnóstico","Reparación","Logística","Técnicos certificados","Repuestos originales","Argentina","Chile"],
  "en": ["Diagnostics","Repair","Logistics","Certified technicians","Original parts","Argentina","Chile"],
  "zh": ["诊断","维修","物流","认证技术人员","原厂零件","阿根廷","智利"],
}

# La cadena de confianza: quién nos confía los equipos, qué hacemos y a dónde vuelven
ECO = {
 "es": {"state":"Recibimos cada equipo, lo diagnosticamos, lo reparamos y lo devolvemos con su historial.","to_proc":"Ver el proceso completo","hint":"Tocá cada bloque para ver más","hint_flow":"Tocá cada paso para ver el detalle","lead":"Así llega un celular a nuestro laboratorio y así vuelve a manos de su dueño.",
   "st":["Origen","Operación","Destino"],
   "fab":("Fabricantes","Nos certifican como su centro de servicio posventa oficial."),
   "op":("Operadoras y aseguradora","Nos derivan los equipos de sus clientes y de sus planes de protección."),
   "w1":"Confían sus equipos","w2":"Devolvemos",
   "core":"Centro de servicio posventa oficial",
   "caps":[("lupa","Diagnóstico","Con el protocolo de cada marca, antes de intervenir."),("chip","Reparación","Hasta nivel de placa, con repuestos originales."),("escudo","Control de calidad","Cada equipo se verifica antes de cerrar la orden."),("caja","Logística y trazabilidad","Del ingreso a la entrega, con historial auditable.")],
   "where":"Argentina · Chile",
   "user":("Usuario final","Recibe su celular funcionando, con historial de reparación y garantía de la marca."),
   "brand":("Marcas y aseguradora","Reciben el cierre de cada orden con su historial completo, disponible para auditoría."),
 },
 "en": {"state":"We receive each device, diagnose it, repair it and return it with its record.","to_proc":"See the full process","hint":"Tap each block to learn more","hint_flow":"Tap each step to see the details","lead":"How a phone reaches our lab, and how it gets back to its owner.",
   "st":["Origin","Operation","Destination"],
   "fab":("Manufacturers","Certify us as their official after-sales service center."),
   "op":("Carriers and insurer","Send us their customers' and protection plans' devices."),
   "w1":"Entrust their devices","w2":"We return",
   "core":"Official after-sales service center",
   "caps":[("lupa","Diagnostics","Following each brand's protocol, before any intervention."),("chip","Repair","Down to board level, with original parts."),("escudo","Quality control","Every device is verified before the order is closed."),("caja","Logistics and traceability","From intake to delivery, with an auditable record.")],
   "where":"Argentina · Chile",
   "user":("End user","Gets their phone back working, with a repair record and the brand's warranty."),
   "brand":("Brands and insurer","Receive each closed order with its full record, available for audit."),
 },
 "zh": {"state":"我们接收每台设备，进行诊断、维修，并连同记录一并交还。","to_proc":"查看完整流程","hint":"点击每个模块了解更多","hint_flow":"点击每个步骤查看详情","lead":"手机如何送达我们的实验室，又如何回到用户手中。",
   "st":["来源","运营","去向"],
   "fab":("制造商","认证我们为其官方售后服务中心。"),
   "op":("运营商与保险公司","将客户及保障计划的设备交由我们处理。"),
   "w1":"托付设备","w2":"交还",
   "core":"官方售后服务中心",
   "caps":[("lupa","诊断","按照各品牌规程，先诊断后维修。"),("chip","维修","可至主板级，使用原厂零件。"),("escudo","质量检验","每台设备在工单关闭前均经检验。"),("caja","物流与追溯","从接收到交付，记录可审计。")],
   "where":"阿根廷 · 智利",
   "user":("终端用户","取回正常运行的手机，附维修记录与品牌保修。"),
   "brand":("品牌与保险公司","收到每张已关闭工单及其完整记录，可供审计。"),
 },
}
# Fotos reales del laboratorio (galería "Laboratorios exclusivos")
# Sin fotos con carteles o señalética.
LAB_PHOTOS = ["lab/lab-1-puestos.jpg","lab/lab-2-linea.jpg","lab/lab-7-pasillo.jpg"]
# Fotos del kit de marca (genéricas, sin carteles) para banners y cápsulas
# (sin reparacion.jpg ni recepcion.jpg: muestran un iPhone y no corresponde junto a otras marcas)
KIT_PHOTOS = ["equipo.jpg","precision.jpg","diagnostico.jpg","laboratorio.jpg"]
LANGS = [("es","ES",""),("en","EN","en/"),("zh","中文","zh/")]

LOGO = """<svg class="logo" viewBox="0 0 341.05 55.16" role="img" aria-label="MDI Latam"><g fill="var(--logo-mdi)"><path d="M138.78,16.04h-12.4c-.15,0-.27.11-.27.26v37.54c0,.14.13.26.27.26h12.4c.15,0,.27-.11.27-.26V16.29c0-.14-.13-.26-.27-.26Z"/><path d="M126.37,12.15h0c7,0,12.68-5.32,12.68-11.89h0c0-.14-.13-.26-.27-.26h-12.4c-.15,0-.27.11-.27.26v11.63c0,.14.13.26.27.26Z"/><path d="M70.3,53.56V.57c0-.27.22-.49.49-.49h19.73c18.070,0,28.74,11.14,28.74,26.59s-10.67,27.38-28.42,27.38h-20.05c-.27,0-.49-.22-.49-.49h0ZM90.52,43.62c10.43,0,15.76-7.48,15.76-16.96s-5.49-16.56-16.08-16.56h-6.910c-.27,0-.49.22-.49.49v32.53c0,.27.22.49.49.49h7.23,0Z"/><path d="M49.83,53.56V16.17c0-.56-.78-.68-.95-.15l-12.15,37.69c-.07.2-.25.34-.47.34h-10.19c-.21,0-.4-.14-.47-.34L13.69,16.08c-.17-.53-.96-.41-.96.15v37.34c0,.27-.22.49-.49.49H.49c-.27,0-.49-.22-.49-.49V.57C0,.3.22.08.49.08h18.17c.22,0,.4.14.47.34l11.76,37.950c.14.46.79.46.94,0L43.59.42c.06-.21.25-.34.47-.34h18.09c.27,0,.49.22.49.49v52.99c0,.27-.22.49-.49.49h-11.84c-.27,0-.49-.22-.49-.49h0Z"/></g><g fill="var(--logo-latam)"><path d="M153.07,53.37c1.76.79,4.11,1.19,6.99,1.19h3.6v-7.59h-3.08c-1.1,0-1.97-.32-2.58-.94-.61-.62-.92-1.5-.92-2.61V0h-8.92v43.27c0,2.72.4,4.93,1.2,6.57.78,1.6,1.99,2.76,3.71,3.53h0Z"/><path d="M167.67,42.58c0,2.64.58,4.92,1.72,6.77,1.14,1.850,2.76,3.3,4.82,4.29,2.08,1.01,4.56,1.52,7.38,1.52s5.01-.5,6.87-1.48c1.83-.97,3.15-2.48,4.34-4.24,2.21-3.28,2.99-8.050,2.61-7.53v12.18h6.82v-24.84c0-3.71-.68-6.74-2.03-9.03-1.33-2.26-3.32-3.93-5.92-4.98-2.67-1.08-6.08-1.62-10.15-1.62-1.33,0-2.78.01-4.33.04-1.53.02-3.01.09-4.41.19-1.14.08-2.2.16-3.17.24v7.52c1.21-.08,2.54-.15,3.98-.21,1.75-.08,3.53-.14,5.28-.19,1.82-.05,3.29-.08,4.51-.08,2.54,0,4.48.68,5.76,2.02,1.28,1.33,1.92,3.28,1.92,5.8v1.12h-8.96c-3.48,0-6.57.47-9.17,1.4-2.54.91-4.51,2.29-5.86,4.09-1.34,1.79-2.02,4.15-2.02,7.02h0ZM178.58,36.94c1.41-1.29,3.42-1.95,5.99-1.95h9.11v4.54c-.1,2.38-.6,4.28-1.45,5.68-.87,1.42-2,2.44-3.36,3.03-1.31.57-2.75.86-4.29.86-2.57,0-4.59-.65-5.99-1.95-1.42-1.31-2.14-3.03-2.14-5.11s.72-3.8,2.14-5.11h0Z"/><path d="M239.99,42.58c0,2.64.58,4.92,1.72,6.77,1.14,1.85,2.76,3.3,4.82,4.29,2.08,1.01,4.56,1.52,7.38,1.52s5.01-.5,6.87-1.48c1.83-.97,3.15-2.48,4.34-4.24,2.21-3.28,2.99-8.05,2.61-7.53v12.18h6.82v-24.84c0-3.71-.68-6.74-2.03-9.03-1.33-2.26-3.32-3.93-5.92-4.98-2.67-1.08-6.08-1.62-10.15-1.62-1.33,0-2.78.01-4.33.04-1.53.02-3.01.09-4.41.19-1.14.08-2.2.16-3.17.24v7.52c1.21-.08,2.54-.15,3.98-.21,1.75-.08,3.53-.14,5.28-.19,1.82-.05,3.29-.08,4.51-.08,2.54,0,4.48.68,5.76,2.02,1.28,1.33,1.92,3.28,1.92,5.8v1.12h-8.96c-3.48,0-6.57.47-9.17,1.4-2.54.91-4.51,2.29-5.86,4.090-1.34,1.79-2.02,4.15-2.02,7.02h0ZM250.91,36.94c1.41-1.29,3.42-1.95,5.99-1.95h9.11v4.54c-.1,2.38-.6,4.28-1.45,5.68-.87,1.42-2,2.44-3.36,3.03-1.31.57-2.75.86-4.29.86-2.57,0-4.59-.65-5.99-1.95-1.42-1.31-2.14-3.03-2.14-5.11s.72-3.8,2.14-5.11h0Z"/><path d="M215.15,51.8c2.24,2.23,5.36,3.36,9.27,3.36s7.01-1.14,8.98-3.4c1.86-2.14,2.86-5.03,2.99-8.6h-6.24c-.11,1.51-.57,2.7-1.37,3.54-.94.98-2.17,1.48-3.67,1.48s-2.67-.5-3.63-1.48c-.96-.98-1.44-2.42-1.44-4.28v-21.9h14.88v-6.29h-14.880V2.28h-8.24v11.95h-6.35v6.29h6.35v21.59c0,4.19,1.13,7.45,3.37,9.68h0Z"/><path d="M323.92,20.99c2.55,0,4.59.87,6.06,2.58,1.43,1.68,2.16,3.96,2.16,6.76v23.78h8.92v-22.86c0-4.05-.53-7.49-1.56-10.2-1.02-2.67-2.52-4.7-4.48-6.05-1.96-1.35-4.46-2.04-7.43-2.04h-.45c-2.92,0-5.38.69-7.32,2.04-1.93,1.35-3.43,3.39-4.44,6.05-.06.15-.1.3-.15.46-.03.12-.07.25-.11.37l-.72,2.18-.69-2.19c-.04-.12-.07-.24-.1-.37-.05-.16-.09-.31-.14-.46-.96-2.66-2.43-4.69-4.36-6.04-1.93-1.35-4.42-2.04-7.39-2.04h-.45c-2.92,0-5.38.69-7.32,2.04-1.93,1.35-3.31,3.43-4.4,6.05-1.71,4.11-2.25,7.69-2.25,7.69v-14.48h-6.75v39.86h8.92v-23.47c0-2.57,1.23-5.77,2.36-7,1.6-1.74,3.71-2.64,6.3-2.64s4.59.87,6.06,2.58c1.43,1.68,2.16,3.95,2.16,6.76v23.78h8.92v-23.47c0-2.92.79-5.28,2.36-7,1.58-1.75,3.7-2.64,6.3-2.64h0Z"/></g></svg>"""

# Íconos de línea (un solo grosor, terminales rectas: hermanados con la mono)
ICONS = {
  "precision": '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="20" cy="20" r="12"/><circle cx="20" cy="20" r="4"/><path d="M20 2v9M20 29v9M2 20h9M29 20h9"/></svg>',
  "traza": '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="8" y="4" width="24" height="32" rx="2"/><path d="M14 13h12M14 19h12M14 25h6"/><path d="M22 28l3 3 6-7"/></svg>',
  "talento": '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.5"><rect x="5" y="10" width="30" height="22" rx="2"/><path d="M16 6h8v6h-8z"/><circle cx="14" cy="19" r="3.5"/><path d="M8.5 28c1-3 3-4.5 5.5-4.5S18.5 25 19.5 28M23 18h8M23 23h6"/></svg>',
  "circular": '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M33 17A13.5 13.5 0 0 0 9 11"/><path d="M7 23a13.5 13.5 0 0 0 24 6"/><path d="M9 4v7h7M31 36v-7h-7"/><rect x="16" y="13" width="8" height="14" rx="1.5"/></svg>',
}

# Ilustraciones propias de cada paso del proceso (viewBox 160x110, trazo lavanda)
S = 'fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round"'
STEP_ART = [
 # 1 Recepción: caja con etiqueta y código de barras
 f'<svg viewBox="0 0 160 110" {S}><path d="M40 40l40-16 40 16v44l-40 16-40-16z"/><path d="M40 40l40 16 40-16M80 56v44"/><path d="M60 32l40 16" opacity=".5"/><rect x="92" y="62" width="22" height="16" rx="1.5" transform="rotate(-8 103 70)"/><path d="M96 66v8M99 66v8M102 66v8M106 66v8M109 66v8" transform="rotate(-8 103 70)"/><circle cx="128" cy="24" r="9" class="acc"/><path d="M124 24l3 3 5-6" class="acc"/></svg>',
 # 2 Diagnóstico: equipo con onda de medición y lupa
 f'<svg viewBox="0 0 160 110" {S}><rect x="34" y="14" width="46" height="84" rx="7"/><path d="M50 20h14"/><path d="M40 58h8l4-12 6 24 5-16 4 4h9" class="acc"/><circle cx="108" cy="50" r="18"/><path d="M121 63l16 16"/><path d="M100 50h16M108 42v16" opacity=".6"/></svg>',
 # 3 Reparación: placa con chip y destornillador
 f'<svg viewBox="0 0 160 110" {S}><rect x="22" y="40" width="96" height="56" rx="3"/><rect x="52" y="54" width="26" height="26" rx="2"/><path d="M52 60h-6M52 67h-6M52 74h-6M78 60h6M78 67h6M78 74h6M58 54v-6M65 54v-6M72 54v-6"/><circle cx="34" cy="52" r="3"/><circle cx="106" cy="84" r="3"/><path d="M96 54h12M96 62h8"/><path d="M118 10l22 22-8 8-22-22z" class="acc"/><path d="M110 18l-18 26" class="acc"/></svg>',
 # 4 Control de calidad: equipo con escudo y tilde
 f'<svg viewBox="0 0 160 110" {S}><rect x="30" y="14" width="46" height="84" rx="7"/><path d="M46 20h14"/><path d="M40 40h26M40 50h26M40 60h16" opacity=".6"/><path d="M112 22l26 10v20c0 18-12 30-26 36-14-6-26-18-26-36V32z" class="acc"/><path d="M101 54l8 8 15-17" class="acc"/></svg>',
 # 5 Entrega e historial: equipo y registro con línea de tiempo
 f'<svg viewBox="0 0 160 110" {S}><rect x="24" y="18" width="42" height="78" rx="7"/><path d="M38 24h14"/><rect x="82" y="14" width="56" height="84" rx="3"/><path d="M96 30v56" opacity=".5"/><circle cx="96" cy="32" r="3.5" class="acc"/><circle cx="96" cy="50" r="3.5" class="acc"/><circle cx="96" cy="68" r="3.5" class="acc"/><circle cx="96" cy="86" r="3.5" class="acc"/><path d="M106 32h22M106 50h18M106 68h22M106 86h14"/><path d="M66 58h12m-5-5l5 5-5 5"/></svg>',
]

STEP_ART=[re.sub(r'<(path|rect|circle)\b', r'<\1 class="d" pathLength="1"', a) for a in STEP_ART]
STEP_ART=[re.sub(r'class="d"([^>]*?) class="acc"', r'class="d acc"\1', a) for a in STEP_ART]

PHOTOS = {"precision":"precision.jpg","traza":"recepcion.jpg","talento":"diagnostico.jpg","circular":"reparacion.jpg"}

T = {
 "es": {
  "lang": "es", "locale": "es_AR", "path": "", "other_path": "en/index.html", "other_label": "EN", "this_label": "ES", "root": "",
  "title": "MDI Latam — Partner oficial de servicio posventa de celulares",
  "desc": "Partner oficial y centro de servicio posventa de los fabricantes de celulares en Argentina y Chile: diagnóstico, reparación y logística con trazabilidad de punta a punta.",
  "nav": [("#nosotros","Nosotros"),("#laboratorio","Laboratorios"),("#proceso","Proceso"),("#cobertura","Argentina y Chile")],
  "nav_cta": "Contacto", "skip": "Saltar al contenido",
  "hero_kicker": "Partner oficial · Centro de servicio posventa",
  "hero_h1": "Infraestructura técnica para marcas globales",
  "hero_sub": "Centro de servicio posventa oficial de los fabricantes de celulares, en Argentina y Chile. Diagnóstico, reparación y logística con trazabilidad de punta a punta.",
  "cta1": "Contáctenos", "cta2": "Ver el proceso",
  "hero_alt": "Despiece de un teléfono: carcasa, batería, placa, cámara, chasis y pantalla",
  "callouts": [("Carcasa","P-01"),("Batería","P-02"),("Placa principal","P-04"),("Pantalla","P-07")],
  "hero_note": "Cada pieza queda registrada en la orden de servicio.", "hero_hint": "Pasá el mouse para ver las piezas", "hero_hint_t": "Tocá para ver las piezas",
  "proof": "Partner oficial de los fabricantes de celulares, con técnicos certificados, procesos auditados y repuestos originales.",
  "brands_label": "Estamos detrás de estas marcas",
  "stats": [(2,"","Países: Argentina y Chile"),(8,"","Marcas y socios"),(3,"","Laboratorios dedicados en Balboa 220"),(5,"","Pasos con trazabilidad")],
  "groups": {"fab":"Fabricantes","op":"Operadoras","seg":"Aseguradora"},
  "who_lead": "MDI no repara teléfonos. Sostiene la promesa de otras marcas.",
  "who_p": "MDI Latam opera laboratorios de diagnóstico, reparación y logística de celulares que funcionan como centro de servicio posventa oficial de los fabricantes, en Argentina y Chile, y como socio operativo de operadoras, aseguradoras y programas de protección.",
  "is_t": "Qué somos", "isnot_t": "Qué no somos",
  "is_list": ["Partner oficial de los fabricantes: infraestructura técnica certificada para celulares.","<a href=\"#laboratorio\">Laboratorios exclusivos</a> de diagnóstico, reparación y logística, con trazabilidad total.","Un empleador técnico de referencia que forma y certifica talento."],
  "isnot_list": ["Un local de reparaciones de mostrador.","Un proveedor genérico intercambiable por precio.","Un taller. Trabajamos en <a href=\"#laboratorio\">laboratorios exclusivos</a>."],
  "f_type": "Tipo de consulta", "f_type_opts": ["Marca / fabricante","Operadora","Aseguradora","Programa de protección","Otro"],
  "c_email": "Correo", "c_loc": "Ubicación", "c_loc_v": "Buenos Aires, Argentina · Chile",
  "sec": ["Quiénes somos","Método","Proceso","Contacto"],
  "log_label": "Registro de ejemplo",
  "ficha_t": "Ficha técnica",
  "ficha": [("Tipo","Partner oficial · Centro de servicio posventa"),("Servicios","Diagnóstico · Reparación · Logística de celulares"),("Países","Argentina · Chile"),("Fabricantes","Motorola · Samsung · Huawei · Honor · Xiaomi"),("Operadoras","Claro · Personal"),("Aseguradora","Assurant")],
  "ds_cols": ["Código","Principio","Cómo se aplica","Evidencia"],
  "evidence": ["Protocolo de marca + control de calidad","Historial por equipo, auditable","Técnicos certificados por marca","Equipos que siguen funcionando"],
  "auth": "Estamos detrás de estas marcas",
  "lab_kicker": "Laboratorios exclusivos", "lab_h2": "Nuestros laboratorios, sin filtros", "lab_note": "Fotos reales de nuestro laboratorio de Balboa 220, Buenos Aires.",
  "lab_caps": ["Puestos de trabajo","Línea de reparación","Área de laboratorio"],
  "band_cap": "Laboratorio · Buenos Aires · Chile",
  "about_kicker": "Quiénes somos", "about_h2": "Lo que hacemos y hacia dónde vamos",
  "mision_t": "Misión",
  "mision": "Extender la vida útil de la tecnología mediante servicios de diagnóstico, reparación y logística de precisión, garantizando calidad, trazabilidad y eficiencia en cada dispositivo, y honrando la confianza que las marcas y las personas depositan en nosotros.",
  "vision_t": "Visión",
  "vision": "Ser la infraestructura de servicio técnico líder de Latinoamérica: el socio que las grandes marcas eligen para operar su posventa, y el respaldo que hace posible una tecnología más circular, accesible y confiable.",
  "team_alt": "Técnicos de MDI Latam trabajando en el laboratorio",
  "team_caption": "Laboratorio · Técnicos certificados",
  "photo_alt": "Técnico de MDI Latam reparando una placa bajo el microscopio",
  "photo_caption": "Reparación a nivel de placa",
  "method_kicker": "Cómo trabajamos", "method_h2": "Un método, cuatro principios",
  "principles": [
    ("precision","Precisión","Diagnóstico con protocolo certificado por las marcas y control de calidad antes de cerrar cada orden."),
    ("traza","Trazabilidad total","Cada equipo queda documentado del ingreso a la entrega, con historial disponible para auditoría."),
    ("talento","Técnicos certificados","Técnicos certificados por las propias marcas. Detrás de cada reparación hay una persona certificada."),
    ("circular","Circularidad con respaldo","Reparar extiende la vida útil de cada dispositivo. Medimos la sostenibilidad en equipos que siguen funcionando."),
  ],
  "process_kicker": "El proceso", "process_h2": "Del ingreso a la entrega",
  "steps": [
    ("Recepción y registro","El equipo ingresa al sistema y queda registrado con su orden de trabajo."),
    ("Diagnóstico","Se aplica el protocolo certificado por la marca y se documenta la falla antes de intervenir."),
    ("Reparación","Un técnico certificado repara con repuestos originales validados."),
    ("Control de calidad","Se verifica el equipo antes de cerrar la orden."),
    ("Entrega e historial","El dispositivo vuelve con su historial completo, disponible para auditoría."),
  ],
  "ticket_label": "Ejemplo de orden de servicio",
  "ticket_state": ["Completado","Completado","Completado","En curso","Pendiente"],
  "band_h2": "Somos la infraestructura detrás de la tecnología",
  "band_p": "Si su marca, operadora, aseguradora o programa de protección necesita un socio técnico con procesos auditados y trazabilidad de punta a punta, en Argentina o en Chile, conversemos.",
  "contact_kicker": "Contacto", "contact_h2": "Conversemos sobre su operación",
  "contact_p": "Cuéntenos qué necesita su marca, aseguradora o programa de protección y nos pondremos en contacto.",
  "contact_direct": "O escríbanos directamente a",
  "f_name": "Nombre y apellido", "f_email": "Correo corporativo", "f_company": "Empresa", "f_country": "País", "f_msg": "Mensaje",
  "f_consent": 'Acepto la <a href="/privacidad/">política de privacidad</a>.', "f_sla": "Respondemos dentro de las 24 h hábiles.", "foot_priv": "Privacidad",
  "f_send": "Enviar", "f_sending": "Enviando…",
  "f_ok": "Gracias. Recibimos su mensaje y le responderemos a la brevedad.",
  "f_err": "No pudimos enviar el formulario. Se abrirá su correo para que lo envíe desde ahí.",
  "f_subject": "Nuevo contacto desde la web — MDI Latam",
  "footer_rights": "© 2026 MDI Latam. Todos los derechos reservados.", "footer_lang": "English version",
 },
 "en": {
  "lang": "en", "locale": "en_US", "path": "en/", "other_path": "../index.html", "other_label": "ES", "this_label": "EN", "root": "../",
  "title": "MDI Latam — Official after-sales service partner for mobile phones",
  "desc": "Official partner and after-sales service center for mobile phone manufacturers in Argentina and Chile: diagnostics, repair and logistics with end-to-end traceability.",
  "nav": [("#about","About"),("#lab","Labs"),("#process","Process"),("#coverage","Argentina & Chile")],
  "nav_cta": "Contact", "skip": "Skip to content",
  "hero_kicker": "Official partner · After-sales service center",
  "hero_h1": "Technical infrastructure for global brands",
  "hero_sub": "Official after-sales service center for mobile phone manufacturers in Argentina and Chile. Diagnostics, repair and logistics with end-to-end traceability.",
  "cta1": "Contact us", "cta2": "See the process",
  "hero_alt": "Exploded view of a phone: back cover, battery, board, camera, frame and display",
  "callouts": [("Back cover","P-01"),("Battery","P-02"),("Main board","P-04"),("Display","P-07")],
  "hero_note": "Every part is logged in the service order.", "hero_hint": "Hover to see the parts", "hero_hint_t": "Tap to see the parts",
  "proof": "Official partner of mobile phone manufacturers, with certified technicians, audited processes and original parts.",
  "brands_label": "We're behind these brands",
  "stats": [(2,"","Countries: Argentina and Chile"),(8,"","Brands and partners"),(3,"","Dedicated labs at Balboa 220"),(5,"","Traceable steps")],
  "groups": {"fab":"Manufacturers","op":"Carriers","seg":"Insurer"},
  "who_lead": "We don't just repair phones. We uphold other brands' promises.",
  "who_p": "MDI Latam runs diagnostics, repair and logistics labs for mobile phones that operate as the manufacturers' official after-sales service center in Argentina and Chile, and as an operating partner for carriers, insurers and protection programs.",
  "is_t": "What we are", "isnot_t": "What we're not",
  "is_list": ["The manufacturers' official partner: certified technical infrastructure for mobile phones.","<a href=\"#lab\">Dedicated labs</a> for diagnostics, repair and logistics, with full traceability.","A benchmark technical employer that trains and certifies talent."],
  "isnot_list": ["A walk-in repair shop.","A generic supplier chosen on price alone.","A workshop. We work in <a href=\"#lab\">dedicated labs</a>."],
  "f_type": "Inquiry type", "f_type_opts": ["Brand / manufacturer","Carrier","Insurer","Protection program","Other"],
  "c_email": "Email", "c_loc": "Location", "c_loc_v": "Buenos Aires, Argentina · Chile",
  "sec": ["Who we are","Method","Process","Contact"],
  "log_label": "Sample log",
  "ficha_t": "Company sheet",
  "ficha": [("Type","Official partner · After-sales service center"),("Services","Mobile phone diagnostics · Repair · Logistics"),("Countries","Argentina · Chile"),("Manufacturers","Motorola · Samsung · Huawei · Honor · Xiaomi"),("Carriers","Claro · Personal"),("Insurer","Assurant")],
  "ds_cols": ["Code","Principle","How it's applied","Evidence"],
  "evidence": ["Brand protocol + quality control","Per-device record, auditable","Brand-certified technicians","Devices that keep working"],
  "auth": "We're behind these brands",
  "lab_kicker": "Dedicated labs", "lab_h2": "Our labs, unfiltered", "lab_note": "Real photos of our lab at Balboa 220, Buenos Aires.",
  "lab_caps": ["Workstations","Repair line","Lab floor"],
  "band_cap": "Lab · Buenos Aires · Chile",
  "about_kicker": "Who we are", "about_h2": "What we do and where we're headed",
  "mision_t": "Mission",
  "mision": "To extend the life of technology through precision diagnostics, repair and logistics services, ensuring quality, traceability and efficiency for every device, and honoring the trust that brands and people place in us.",
  "vision_t": "Vision",
  "vision": "To be Latin America's leading technical service infrastructure: the partner major brands choose to run their after-sales service, and the backbone of more circular, accessible and reliable technology.",
  "team_alt": "MDI Latam technicians working in the lab",
  "team_caption": "Lab · Certified technicians",
  "photo_alt": "MDI Latam technician repairing a circuit board under a microscope",
  "photo_caption": "Board-level repair",
  "method_kicker": "How we work", "method_h2": "One method, four principles",
  "principles": [
    ("precision","Precision","Diagnostics following brand-certified protocols, and quality control before every order is closed."),
    ("traza","Full traceability","Every device is documented from intake to delivery, with its record available for audit."),
    ("talento","Certified technicians","Technicians certified by the brands themselves. Behind every repair there is a certified person."),
    ("circular","Circularity you can measure","Repair extends the life of every device. We measure sustainability in devices that keep working."),
  ],
  "process_kicker": "The process", "process_h2": "From intake to delivery",
  "steps": [
    ("Intake and registration","The device enters our system and is registered with its work order."),
    ("Diagnostics","The brand-certified protocol is applied and the fault is documented before any intervention."),
    ("Repair","A certified technician repairs it with validated original parts."),
    ("Quality control","The device is verified before the order is closed."),
    ("Delivery and record","The device is returned with its complete service record, available for audit."),
  ],
  "ticket_label": "Sample service order",
  "ticket_state": ["Completed","Completed","Completed","In progress","Pending"],
  "band_h2": "The infrastructure behind technology",
  "band_p": "If your brand, carrier, insurer or protection program needs a technical partner with audited processes and end-to-end traceability, in Argentina or Chile, let's talk.",
  "contact_kicker": "Contact", "contact_h2": "Let's talk about your operation",
  "contact_p": "Tell us what your brand, insurer or protection program needs and we'll get back to you.",
  "contact_direct": "Or email us directly at",
  "f_name": "Full name", "f_email": "Work email", "f_company": "Company", "f_country": "Country", "f_msg": "Message",
  "f_consent": 'I accept the <a href="/privacidad/#en">privacy policy</a>.', "f_sla": "We reply within one business day.", "foot_priv": "Privacy",
  "f_send": "Send", "f_sending": "Sending…",
  "f_ok": "Thank you. We've received your message and will get back to you shortly.",
  "f_err": "We couldn't send the form. Your email app will open so you can send it from there.",
  "f_subject": "Nuevo contacto desde la web (versión en inglés) — MDI Latam",
  "footer_rights": "© 2026 MDI Latam. All rights reserved.", "footer_lang": "Versión en español",
 },
}

LAYERS=[(26,209),(165,328),(270,439),(384,553),(495,766),(693,919)]


T["zh"] = {
  "lang": "zh-Hans", "locale": "zh_CN", "path": "zh/", "root": "../", "this_label": "中文",
  "title": "MDI Latam — 手机官方售后服务合作伙伴",
  "desc": "阿根廷与智利手机制造商的官方合作伙伴和售后服务中心：诊断、维修与物流，全程可追溯。",
  "nav": [("#guanyu","关于我们"),("#shiyanshi","实验室"),("#liucheng","服务流程"),("#fugai","阿根廷与智利")],
  "nav_cta": "联系我们", "skip": "跳至内容",
  "hero_kicker": "官方合作伙伴 · 售后服务中心",
  "hero_h1": "服务全球品牌的|技术基础设施",
  "hero_sub": "阿根廷与智利手机制造商的官方售后服务中心。诊断、维修与物流，全程可追溯。",
  "cta1": "联系我们", "cta2": "了解流程",
  "hero_alt": "手机拆解图：后盖、电池、主板、摄像头、中框与屏幕",
  "callouts": [("后盖","P-01"),("电池","P-02"),("主板","P-04"),("屏幕","P-07")],
  "hero_note": "每个零件都会记录在服务工单中。", "hero_hint": "悬停查看零件", "hero_hint_t": "点击查看零件",
  "proof": "手机制造商的官方合作伙伴，拥有认证技术人员、经审核的流程和原厂零件。",
  "brands_label": "我们是这些品牌背后的力量",
  "stats": [(2,"","个国家：阿根廷与智利"),(8,"","个品牌与合作伙伴"),(3,"","个 Balboa 220 专属实验室"),(5,"","个可追溯步骤")],
  "groups": {"fab":"制造商","op":"运营商","seg":"保险公司"},
  "who_lead": "我们不只是维修手机，我们守护的是品牌的承诺。",
  "who_p": "MDI Latam 运营专注手机诊断、维修与物流的实验室，在阿根廷和智利担任制造商的官方售后服务中心，也是运营商、保险公司和保障计划的运营合作伙伴。",
  "is_t": "我们是", "isnot_t": "我们不是",
  "is_list": ["制造商的官方合作伙伴：面向手机的认证技术基础设施。","<a href=\"#shiyanshi\">专属实验室</a>，提供诊断、维修与物流，全程可追溯。","培养并认证技术人才的标杆雇主。"],
  "isnot_list": ["面向散客的维修门店。","只拼价格、可随意替换的普通供应商。","普通作坊：我们在<a href=\"#shiyanshi\">专属实验室</a>中工作。"],
  "f_type": "咨询类型", "f_type_opts": ["品牌 / 制造商","运营商","保险公司","保障计划","其他"],
  "c_email": "邮箱", "c_loc": "地址", "c_loc_v": "阿根廷 布宜诺斯艾利斯 · 智利",
  "sec": ["关于我们","工作方法","服务流程","联系我们"],
  "log_label": "示例记录",
  "ficha_t": "企业档案",
  "ficha": [("类型","官方合作伙伴 · 售后服务中心"),("服务","手机诊断 · 维修 · 物流"),("国家","阿根廷 · 智利"),("制造商","Motorola · Samsung · Huawei · Honor · Xiaomi"),("运营商","Claro · Personal"),("保险公司","Assurant")],
  "ds_cols": ["编号","原则","如何执行","依据"],
  "evidence": ["品牌规程 + 质量检验","每台设备记录，可审计","品牌认证技术人员","持续运行的设备"],
  "auth": "我们是这些品牌背后的力量",
  "lab_kicker": "专属实验室", "lab_h2": "真实的实验室现场", "lab_note": "布宜诺斯艾利斯 Balboa 220 实验室实拍照片。",
  "lab_caps": ["工作台","维修线","实验室区域"],
  "band_cap": "实验室 · 布宜诺斯艾利斯 · 智利",
  "about_kicker": "关于我们", "about_h2": "我们做什么，我们的方向",
  "mision_t": "使命",
  "mision": "通过精准的诊断、维修与物流服务延长科技产品的使用寿命，确保每台设备的质量、可追溯性与效率，不负品牌与用户对我们的信任。",
  "vision_t": "愿景",
  "vision": "成为拉丁美洲领先的技术服务基础设施：大品牌运营售后服务的首选合作伙伴，也是推动科技更加循环、普及与可靠的坚实后盾。",
  "team_alt": "MDI Latam 技术人员在实验室工作",
  "team_caption": "实验室 · 认证技术人员",
  "photo_alt": "MDI Latam 技术人员在显微镜下维修电路板",
  "photo_caption": "主板级维修",
  "method_kicker": "工作方式", "method_h2": "一套方法，四项原则",
  "principles": [
    ("precision","精准","采用品牌认证的诊断规程，每张工单关闭前均经过质量检验。"),
    ("traza","全程可追溯","每台设备从接收到交付全程记录，维修历史可供审计。"),
    ("talento","认证人才","技术人员由品牌直接认证。每一次维修背后，都有一位持证专业人员。"),
    ("circular","有据可依的循环经济","维修延长每台设备的使用寿命。我们以持续正常运行的设备来衡量可持续性。"),
  ],
  "process_kicker": "服务流程", "process_h2": "从接收到交付",
  "steps": [
    ("接收与登记","设备录入系统，并生成对应的工单。"),
    ("诊断","执行品牌认证的规程，在维修前记录故障。"),
    ("维修","由认证技术人员使用经验证的原厂零件进行维修。"),
    ("质量检验","工单关闭前对设备进行检验。"),
    ("交付与记录","设备连同完整的维修记录一并交还，可供审计。"),
  ],
  "ticket_label": "服务工单示例",
  "ticket_state": ["已完成","已完成","已完成","进行中","待处理"],
  "band_h2": "科技背后的基础设施",
  "band_p": "如果您的品牌、运营商、保险公司或保障计划在阿根廷或智利需要一个流程经审核、全程可追溯的技术合作伙伴，欢迎与我们洽谈。",
  "contact_kicker": "联系我们", "contact_h2": "与我们洽谈您的业务",
  "contact_p": "请告诉我们您的品牌、保险公司或保障计划的需求，我们会尽快与您联系。",
  "contact_direct": "或直接发送邮件至",
  "f_name": "姓名", "f_email": "工作邮箱", "f_company": "公司", "f_country": "国家/地区", "f_msg": "留言",
  "f_consent": '我同意<a href="/privacidad/#en">隐私政策</a>。', "f_sla": "我们将在一个工作日内回复。", "foot_priv": "隐私政策",
  "f_send": "发送", "f_sending": "发送中…",
  "f_ok": "谢谢！我们已收到您的留言，将尽快回复。",
  "f_err": "表单发送失败，将打开您的邮件应用以便直接发送。",
  "f_subject": "Nuevo contacto desde la web (versión en chino) — MDI Latam",
  "footer_rights": "© 2026 MDI Latam。保留所有权利。",
}


X = {
 "es": {"flow_k":"Diagrama del flujo","flow_h":"Recorrido de un equipo por la planta","flow_tags":["Ingreso","Banco de diagnóstico","Laboratorio","QA","Despacho"],
        "eco_k":"Ecosistema del grupo","eco_h":"La cadena de confianza",
        "eco_n":[("Fabricantes de celulares","Motorola · Samsung · Huawei · Honor · Xiaomi"),("Operadoras y aseguradoras","Claro · Personal · Assurant"),("MDI Latam","Centro de servicio posventa oficial"),("Consumidor","Garantía real, no un eslogan")],
        "eco_e":["certifican","delegan su posventa","certifica","entrega"],
        "map_k":"Cobertura","map_h":"Argentina y Chile","map_base":"Operación","map_city":"Buenos Aires, AR · Chile",
        "map_hint":"Elija un país para ver con quién trabajamos y nuestro laboratorio.","map_partners":"Con quién trabajamos","map_lab":"Laboratorio","map_addr":"Dirección",
        "map_pending":"A confirmar","map_soon":"Operamos en Chile. Escríbanos y le contamos cómo trabajamos allá y con qué marcas.","map_ops":"Operación en Chile","map_photos_pending":"Fotos del laboratorio a sumar","map_open":"Abrir en Google Maps",
        "countries":{"ar":"Argentina","cl":"Chile"},
        "ban_fab":"Centro de servicio posventa oficial de","ban_op":"Servicio técnico para los clientes de","ban_seg":"Laboratorio dedicado para","ban_sub":"Argentina · Chile",
        "hb_k":"MDI Latam · Partner oficial de servicio posventa","hb_note":"Diagnóstico, reparación y logística con trazabilidad de punta a punta.",
        "hc_status":"Estado del sistema","hc_ops":"Operación","hc_ok":"Activa"},
 "en": {"flow_k":"Process flow","flow_h":"A device's route through the plant","flow_tags":["Intake","Diagnostic bench","Lab","QA","Dispatch"],
        "eco_k":"Group ecosystem","eco_h":"The chain of trust",
        "eco_n":[("Phone manufacturers","Motorola · Samsung · Huawei · Honor · Xiaomi"),("Carriers and insurers","Claro · Personal · Assurant"),("MDI Latam","Official after-sales service center"),("Consumer","A real warranty, not a slogan")],
        "eco_e":["certify","delegate after-sales","certifies","delivers"],
        "map_k":"Coverage","map_h":"Argentina and Chile","map_base":"Operations","map_city":"Buenos Aires, AR · Chile",
        "map_hint":"Choose a country to see who we work with and our lab.","map_partners":"Who we work with","map_lab":"Lab","map_addr":"Address",
        "map_pending":"To be confirmed","map_soon":"We operate in Chile. Write to us to learn how we work there and with which brands.","map_ops":"Operations in Chile","map_photos_pending":"Lab photos coming","map_open":"Open in Google Maps",
        "countries":{"ar":"Argentina","cl":"Chile"},
        "ban_fab":"Official after-sales service center for","ban_op":"Technical service for customers of","ban_seg":"Dedicated lab for","ban_sub":"Argentina · Chile",
        "hb_k":"MDI Latam · Official after-sales service partner","hb_note":"Diagnostics, repair and logistics with end-to-end traceability.",
        "hc_status":"System status","hc_ops":"Operation","hc_ok":"Active"},
 "zh": {"flow_k":"流程图","flow_h":"设备在工厂中的流转路径","flow_tags":["接收","诊断台","实验室","质检","出库"],
        "eco_k":"集团生态","eco_h":"信任链",
        "eco_n":[("手机制造商","Motorola · Samsung · Huawei · Honor · Xiaomi"),("运营商与保险公司","Claro · Personal · Assurant"),("MDI Latam","官方售后服务中心"),("消费者","真正的保修，而非口号")],
        "eco_e":["认证","委托售后","认证","交付"],
        "map_k":"覆盖范围","map_h":"阿根廷与智利","map_base":"运营","map_city":"布宜诺斯艾利斯 · 智利",
        "map_hint":"选择国家，查看我们的合作伙伴与实验室。","map_partners":"合作伙伴","map_lab":"实验室","map_addr":"地址",
        "map_pending":"待确认","map_soon":"我们在智利开展业务。欢迎联系我们，了解我们在当地的合作品牌与服务方式。","map_ops":"智利业务","map_photos_pending":"实验室照片即将补充","map_open":"在 Google 地图中打开",
        "countries":{"ar":"阿根廷","cl":"智利"},
        "ban_fab":"官方售后服务中心","ban_op":"为以下运营商客户提供技术服务：","ban_seg":"专属实验室：","ban_sub":"阿根廷 · 智利",
        "hb_k":"MDI Latam · 官方售后服务合作伙伴","hb_note":"诊断、维修与物流，全程可追溯。",
        "hc_status":"系统状态","hc_ops":"运营","hc_ok":"运行中"},
}

import json as _json
_D = _json.load(open(pathlib.Path(__file__).parent / "latam_dots.json"))
def latam_map(cls=""):
    lon0,lon1,lat0,lat1 = _D["box"]; W,H = (lon1-lon0)*10, (lat1-lat0)*10
    pj = lambda lo,la: ((lo-lon0)*10, (lat1-la)*10)
    def _cls(n): return ' class="cv"' if n in COVERAGE else (' class="ar"' if n=="Argentina" else "")
    def _c(lo,la,n): return '<circle cx="%.0f" cy="%.0f" r="3.3"%s/>' % (pj(lo,la)[0], pj(lo,la)[1], _cls(n))
    geos = {c["geo"]:c["code"] for c in COUNTRIES}
    dots = "".join(_c(lo,la,n) for lo,la,n in _D["pts"] if n not in geos)
    for g,code in geos.items():
        dots += f'<g class="ctry" data-c="{code}" tabindex="-1">' + "".join(_c(lo,la,n) for lo,la,n in _D["pts"] if n==g) + '</g>'
    bx,by = pj(-58.38,-34.60)
    cx,cy = pj(-70.65,-33.45)   # Chile (ubicación de referencia hasta confirmar la dirección)
    return f'<svg class="map {cls}" viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="Latinoamérica · Argentina y Chile"><g class="dots">{dots}</g><g class="ba pin" data-c="ar" transform="translate({bx:.0f} {by:.0f})"><circle class="r1" r="14"/><circle class="r2" r="14"/><circle class="c" r="7"/></g><g class="ba pin" data-c="cl" transform="translate({cx:.0f} {cy:.0f})"><circle class="r1" r="14"/><circle class="r2" r="14"/><circle class="c" r="7"/></g></svg>', (bx/W*100, by/H*100)

# Posición de cada etiqueta sobre el render (en % de la imagen): punto de la pieza
CALLOUT_POS = [(64,9),(68,25),(72,47),(62,85)]

CSS = r"""
:root{
  --tinta:#13131C; --noche:#1B1B27; --panel:#262636; --linea:#3E3D51;
  --lavanda:#8382BE; --lavanda-prof:#4D4B8B; --lavanda-claro:#D5D4ED;
  --niebla:#F5F5F9; --gris:#9191A1; --gris-texto:#636374;
  --logo-mdi:var(--niebla); --logo-latam:var(--lavanda);
  --mono:"Martian Mono",ui-monospace,monospace; --sans:"Inter",system-ui,sans-serif;
  --max:1200px; --pad:clamp(20px,4vw,48px); --tan8:0.1405;
}
*{box-sizing:border-box;margin:0;padding:0;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:80px;-webkit-text-size-adjust:100%}
body{background:var(--tinta);color:var(--niebla);font:400 17px/1.6 var(--sans);-webkit-font-smoothing:antialiased;overflow-x:clip}
a{color:inherit} img{display:block;max-width:100%}
.wrap{max-width:var(--max);margin:0 auto;padding:0 var(--pad)}
.skip{position:absolute;left:-999px;top:8px;background:var(--lavanda);color:var(--tinta);padding:8px 14px;z-index:100;border-radius:4px}
.skip:focus{left:8px}
:focus-visible{outline:2px solid var(--lavanda);outline-offset:3px;border-radius:2px}
.kicker{font:500 12px/1.4 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--lavanda);display:flex;align-items:center;gap:10px}
.kicker::before{content:"";width:14px;height:8px;background:var(--lavanda);transform:skewX(-8deg)}
h1,h2,h3{font-family:var(--mono);font-weight:600;letter-spacing:-.02em;line-height:1.1;text-wrap:balance}
h2{font-size:clamp(26px,3.4vw,40px);margin-top:16px;max-width:22ch}
h3{font-size:17px;letter-spacing:-.01em}

/* Header */
header{position:sticky;top:0;z-index:50;background:color-mix(in srgb,var(--tinta) 80%,transparent);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid color-mix(in srgb,var(--linea) 70%,transparent)}
.bar{display:flex;align-items:center;gap:32px;height:68px}
.logo{height:22px;width:auto}
.bar nav{display:flex;gap:28px;margin-left:auto}
.bar nav a{text-decoration:none;font-size:15px;color:var(--gris);transition:color .2s}
.bar nav a:hover{color:var(--niebla)}
.lang{display:flex;border:1px solid var(--linea);border-radius:999px;font:500 12px/1 var(--mono);overflow:hidden}
.lang a,.lang span{padding:9px 12px;text-decoration:none}
.lang span{background:var(--panel);color:var(--niebla)}
.lang a{color:var(--gris)} .lang a:hover{color:var(--niebla)}
.btn{display:inline-flex;align-items:center;gap:10px;font:600 15px/1 var(--sans);text-decoration:none;padding:15px 22px;border-radius:6px;border:1px solid transparent;cursor:pointer;transition:background .2s,border-color .2s,color .2s,transform .2s}
.btn-primary{background:var(--lavanda);color:var(--tinta)}
.btn-primary:hover{background:var(--lavanda-claro);transform:translateY(-1px)}
.btn-ghost{border-color:var(--linea);color:var(--niebla)}
.btn-ghost:hover{border-color:var(--lavanda)}
.btn-sm{padding:11px 16px;font-size:14px}
.btn svg{width:16px;height:16px}

/* Hero */
.hero{position:relative;overflow:hidden;border-bottom:1px solid var(--linea)}
.hero::before{content:"";position:absolute;inset:0;background-image:linear-gradient(var(--linea) 1px,transparent 1px),linear-gradient(90deg,var(--linea) 1px,transparent 1px);background-size:64px 64px;opacity:.28;mask-image:radial-gradient(ellipse 70% 80% at 30% 40%,#000 15%,transparent 70%);-webkit-mask-image:radial-gradient(ellipse 70% 80% at 30% 40%,#000 15%,transparent 70%)}
.hero .wrap{position:relative;z-index:1;display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:40px;align-items:center;padding-top:clamp(48px,7vw,96px);padding-bottom:clamp(48px,7vw,88px)}
.hero h1{font-size:clamp(34px,5vw,62px);margin:22px 0;max-width:15ch;line-height:1.05}
.hero p.sub{font-size:clamp(17px,1.6vw,20px);color:var(--lavanda-claro);max-width:36ch}
.hero .ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:36px}
.explode{position:relative;margin:0;aspect-ratio:670/920;max-height:640px;justify-self:center;width:100%;max-width:470px}
.explode::before{content:"";position:absolute;inset:10% -10% 10% 10%;background:radial-gradient(closest-side,color-mix(in srgb,var(--lavanda) 30%,transparent),transparent);filter:blur(30px);z-index:-1}
.layers{position:absolute;inset:0}
.ly{position:absolute;left:0;width:100%;translate:calc(var(--mx,0)*var(--z)*1px) calc(var(--my,0)*var(--z)*1px);transition:translate .4s ease-out;animation:explode 1.5s cubic-bezier(.2,.75,.15,1) both;animation-delay:calc(.25s + var(--i)*.07s)}
.ly img{width:100%;height:100%;animation:float 7s ease-in-out infinite alternate;animation-delay:calc(var(--i)*-1.1s)}
@keyframes explode{from{transform:translateY(var(--dy));opacity:0}35%{opacity:1}to{transform:none;opacity:1}}
@keyframes float{from{transform:translateY(-5px)}to{transform:translateY(5px)}}
.co{position:absolute;left:0;transform:translateY(-50%);z-index:2;opacity:0;animation:fade .6s ease both;animation-delay:calc(1.5s + var(--i)*.15s);display:flex;align-items:center;font:500 11px/1.2 var(--mono);letter-spacing:.06em;text-transform:uppercase;white-space:nowrap}
.co b{font-weight:500;color:var(--niebla);background:color-mix(in srgb,var(--tinta) 75%,transparent);padding:6px 8px;border:1px solid var(--linea);border-radius:4px}
.co i{font-style:normal;color:var(--lavanda);margin-left:6px}
.co::after{content:"";height:1px;flex:1;transform-origin:left;animation:grow .7s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(1.6s + var(--i)*.15s);background:linear-gradient(90deg,var(--lavanda),color-mix(in srgb,var(--lavanda) 40%,transparent))}
.co span.pt{position:absolute;right:-4px;width:8px;height:8px;border-radius:50%;background:var(--lavanda);box-shadow:0 0 0 4px color-mix(in srgb,var(--lavanda) 25%,transparent)}
.explode figcaption{opacity:0;animation:fade .8s ease 2.3s both;position:absolute;left:0;bottom:0;font-size:13px;color:var(--gris);max-width:24ch}

/* Proof */
.proof{border-bottom:1px solid var(--linea);background:var(--noche)}
.proof .wrap{display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:center;padding-top:40px;padding-bottom:40px}
.proof p{font-size:clamp(17px,1.5vw,19px);max-width:46ch}
.brands small{display:block;font:500 11px/1.3 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--gris);margin-bottom:14px}
.brands ul{list-style:none;display:flex;flex-wrap:wrap;gap:12px 40px}
.brands li{font:600 22px/1 var(--sans);letter-spacing:-.01em;color:var(--gris)}

section.block{padding:clamp(72px,10vw,128px) 0}

/* About */
.about{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px;margin-top:48px}
.stack{display:grid;gap:20px}
.panel{background:var(--noche);border:1px solid var(--linea);border-radius:10px;padding:clamp(24px,3vw,36px)}
.panel .tag{font:500 12px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--lavanda)}
.panel p{margin-top:14px;color:var(--lavanda-claro);font-size:16.5px}
.shot{position:relative;border-radius:10px;overflow:hidden;border:1px solid var(--linea);min-height:320px}
.shot img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.shot figcaption,.photo figcaption{position:absolute;left:16px;bottom:16px;font:500 11px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;background:color-mix(in srgb,var(--tinta) 75%,transparent);padding:9px 12px;border-radius:4px}

/* Photo band, 8° cut: único gesto de la pieza */
.photo figure{position:relative;clip-path:polygon(0 calc(100vw * var(--tan8)),100% 0,100% 100%,0 100%)}
.photo img{width:100%;height:clamp(360px,50vw,620px);object-fit:cover;object-position:60% 50%}
.photo figcaption{left:auto;right:var(--pad);bottom:24px}

/* Principles */
.grid4{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px;margin-top:48px}
.card{background:var(--noche);border:1px solid var(--linea);border-radius:10px;overflow:hidden;display:flex;flex-direction:column;transition:border-color .25s,transform .25s}
.card:hover{border-color:var(--lavanda-prof);transform:translateY(-3px)}
.card .img{position:relative;aspect-ratio:16/8;overflow:hidden}
.card .img img{width:100%;height:100%;object-fit:cover;transition:transform .6s ease}
.card:hover .img img{transform:scale(1.04)}
.card .img::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 45%,var(--noche))}
.card .body{padding:4px 28px 30px;display:flex;flex-direction:column;gap:10px;margin-top:-30px;position:relative}
.card .ic{width:46px;height:46px;padding:9px;color:var(--lavanda);background:var(--tinta);border:1px solid var(--linea);border-radius:8px;margin-bottom:6px}
.card p{color:var(--gris);font-size:16px}

/* Process */
.proc{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:40px;align-items:start;margin-top:56px}
.steps{list-style:none;display:grid;gap:14px}
.steps li{display:grid;grid-template-columns:140px minmax(0,1fr);gap:24px;align-items:center;background:var(--noche);border:1px solid var(--linea);border-radius:10px;padding:16px 24px 16px 16px;transition:border-color .25s}
.steps li:hover{border-color:var(--lavanda-prof)}
.steps .art{color:var(--lavanda-claro);background:var(--tinta);border-radius:8px;padding:8px;aspect-ratio:160/110}
.steps .art svg{width:100%;height:100%}
.steps .art .acc{stroke:var(--lavanda)}
.steps .n{font:500 12px/1 var(--mono);color:var(--lavanda);letter-spacing:.08em}
.steps h3{margin:8px 0 6px;font-size:16.5px}
.steps p{color:var(--gris);font-size:15.5px}
.ticket{position:sticky;top:100px;background:var(--noche);border:1px solid var(--linea);border-radius:10px;padding:22px 22px 10px;box-shadow:0 30px 60px -24px rgba(0,0,0,.7)}
.ticket-head{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding-bottom:14px;border-bottom:1px solid var(--linea);margin-bottom:6px;flex-wrap:wrap}
.ticket-head small{font:500 11px/1.3 var(--mono);color:var(--gris);text-transform:uppercase;letter-spacing:.1em}
.ticket-head b{font:500 13px/1 var(--mono)}
.ticket ol{list-style:none}
.ticket li{display:grid;grid-template-columns:18px minmax(0,1fr) auto;gap:12px;align-items:center;padding:12px 0;border-bottom:1px dashed var(--linea);font-size:15px}
.ticket li:last-child{border-bottom:0}
.dot{width:10px;height:10px;border-radius:50%;border:1.5px solid var(--gris);justify-self:center}
.done .dot{background:var(--lavanda);border-color:var(--lavanda)}
.now .dot{border-color:var(--lavanda);animation:pulse 2s infinite}
@keyframes pulse{0%,100%{box-shadow:0 0 0 0 color-mix(in srgb,var(--lavanda) 45%,transparent)}50%{box-shadow:0 0 0 6px transparent}}
.state{font:500 11px/1 var(--mono);text-transform:uppercase;letter-spacing:.08em;color:var(--gris)}
.done .state{color:var(--lavanda)} .now .state{color:var(--lavanda-claro)} .todo{color:var(--gris)}

/* Closing band with big logo (como el hero de Framer) */
.band{position:relative;overflow:hidden;text-align:center;padding:clamp(80px,11vw,140px) 0;border-top:1px solid var(--linea)}
.band::before{content:"";position:absolute;left:50%;top:50%;width:900px;height:520px;transform:translate(-50%,-50%);background:radial-gradient(closest-side,color-mix(in srgb,var(--lavanda) 26%,transparent),transparent);filter:blur(20px)}
.band .big{position:relative;width:min(760px,86vw);height:auto;margin:0 auto 40px;filter:drop-shadow(0 10px 40px color-mix(in srgb,var(--lavanda) 30%,transparent))}
.band h2{margin:0 auto;max-width:24ch;position:relative}
.band p{position:relative;max-width:52ch;margin:18px auto 0;color:var(--lavanda-claro)}
.band .btn{margin-top:32px;position:relative}

/* Contact */
.contact{background:var(--noche);border-top:1px solid var(--linea);border-bottom:1px solid var(--linea)}
.contact .wrap{display:grid;grid-template-columns:.9fr 1.1fr;gap:clamp(40px,6vw,88px)}
.contact p.lead{margin-top:20px;color:var(--lavanda-claro);max-width:42ch}
.contact .direct{margin-top:28px;color:var(--gris);font-size:15px}
.contact .direct a{display:inline-block;margin-top:6px;font:500 15px/1.3 var(--mono);color:var(--niebla);text-decoration:none;border-bottom:1px solid var(--lavanda);word-break:break-all}
form{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.field{display:flex;flex-direction:column;gap:8px}
.field.full{grid-column:1/-1}
label{font:500 12px/1 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--gris)}
input,textarea{font:400 16px/1.4 var(--sans);color:var(--niebla);background:var(--tinta);border:1px solid var(--linea);border-radius:6px;padding:13px 14px;min-height:48px;transition:border-color .2s}
input:focus,textarea:focus{outline:none;border-color:var(--lavanda);box-shadow:0 0 0 3px color-mix(in srgb,var(--lavanda) 25%,transparent)}
textarea{min-height:140px;resize:vertical}
.hp{position:absolute;left:-9999px}
.form-foot{grid-column:1/-1;display:flex;align-items:center;gap:18px;flex-wrap:wrap}
.status{font-size:15px;color:var(--lavanda-claro)} .status.err{color:#e5a2a2}
button[disabled]{opacity:.6;cursor:wait}

footer{padding:48px 0 40px}
footer .wrap{display:flex;flex-wrap:wrap;gap:20px 40px;align-items:center;justify-content:space-between}
footer .logo{height:20px}
footer nav{display:flex;gap:24px;flex-wrap:wrap}
footer a{color:var(--gris);text-decoration:none;font-size:14px}
footer a:hover{color:var(--niebla)}
footer small{color:var(--gris-texto);font-size:13px;width:100%;padding-top:24px;border-top:1px solid var(--linea)}

.rv{opacity:0;transform:translateY(18px);transition:opacity .7s ease,transform .7s ease}
.rv.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.rv{opacity:1;transform:none;transition:none}html{scroll-behavior:auto}.now .dot{animation:none}}


/* Quiénes somos ampliado */
.who{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;margin-top:40px;align-items:start}
.who .lead{font:600 clamp(22px,2.4vw,30px)/1.25 var(--mono);letter-spacing:-.02em;color:var(--niebla)}
.who p:not(.lead){color:var(--lavanda-claro);font-size:17px}
.isnot{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:20px;margin-top:40px}
.isnot ul{list-style:none;margin-top:16px;display:grid;gap:12px}
.isnot li{display:grid;grid-template-columns:22px minmax(0,1fr);gap:10px;color:var(--lavanda-claro);font-size:16px}
.isnot .yes li::before{content:"";width:12px;height:8px;margin-top:7px;background:var(--lavanda);transform:skewX(-8deg)}
.isnot .no li{color:var(--gris)}
.isnot .no li::before{content:"";width:12px;height:1.5px;margin-top:11px;background:var(--gris)}
.about{margin-top:20px}
/* Contacto */
.cinfo{margin-top:28px;display:grid;gap:14px}
.cinfo div{display:grid;grid-template-columns:110px minmax(0,1fr);gap:12px;padding-bottom:14px;border-bottom:1px solid var(--linea)}
.cinfo dt{font:500 12px/1.6 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--gris)}
.cinfo dd{font-size:16px}
.cinfo a{color:var(--niebla);text-decoration:none;border-bottom:1px solid var(--lavanda);word-break:break-all}
select{font:400 16px/1.4 var(--sans);color:var(--niebla);background:var(--tinta);border:1px solid var(--linea);border-radius:6px;padding:13px 14px;min-height:48px;appearance:none;background-image:linear-gradient(45deg,transparent 50%,var(--gris) 50%),linear-gradient(135deg,var(--gris) 50%,transparent 50%);background-position:calc(100% - 20px) 50%,calc(100% - 15px) 50%;background-size:5px 5px;background-repeat:no-repeat}
select:focus{outline:none;border-color:var(--lavanda)}
/* Botón flotante de contacto (celular) */
.fab{display:none}
@media (max-width:760px){
  .hcta{display:none}
  .fab{display:inline-flex;align-items:center;gap:8px;position:fixed;right:16px;bottom:16px;z-index:60;background:var(--lavanda);color:var(--tinta);font:600 15px/1 var(--sans);text-decoration:none;padding:14px 18px;border-radius:999px;box-shadow:0 12px 30px -8px rgba(0,0,0,.7);opacity:0;transform:translateY(20px);pointer-events:none;transition:opacity .3s,transform .3s}
  .fab svg{width:16px;height:16px}
  body.past .fab{opacity:1;transform:none;pointer-events:auto}
  .who,.isnot{grid-template-columns:1fr;gap:20px}
  .lang a,.lang span{padding:9px 9px}
}
/* Chino: tipografía con glifos CJK */
html[lang="zh-Hans"] body{font-family:"Inter","Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif}
html[lang="zh-Hans"] h1,html[lang="zh-Hans"] h2,html[lang="zh-Hans"] h3,html[lang="zh-Hans"] .who .lead{font-family:"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif;font-weight:700;letter-spacing:0}
html[lang="zh-Hans"] .hero h1{max-width:12em;line-height:1.2}
html[lang="zh-Hans"] .lang [lang="zh-Hans"],.lang span:last-child{font-family:"Noto Sans SC",sans-serif}

/* Marcas con link */
.brands a{color:var(--gris);text-decoration:none;transition:color .2s}
.brands a:hover{color:var(--niebla)}
.brands img{height:26px;width:auto;filter:grayscale(1) brightness(1.6);opacity:.75;transition:opacity .2s}
.brands a:hover img{opacity:1}
.brands ul{gap:14px 34px}
/* Galería del laboratorio (fotos reales) */
.lab .note{margin-top:12px;color:var(--gris);font-size:15px}
.gallery{display:grid;grid-template-columns:1.2fr 1fr 1fr;grid-template-rows:260px 260px;gap:16px;margin-top:36px}
.gallery .g{position:relative;margin:0;border-radius:10px;overflow:hidden;border:1px solid var(--linea)}
.gallery .g:first-child{grid-row:span 2}
.gallery .g:nth-child(4){grid-column:span 2}
.gallery img{width:100%;height:100%;object-fit:cover;transition:transform .6s ease}
.gallery .g:hover img{transform:scale(1.04)}
.gallery figcaption{position:absolute;left:12px;bottom:12px;font:500 11px/1.3 var(--mono);letter-spacing:.1em;text-transform:uppercase;background:color-mix(in srgb,var(--tinta) 78%,transparent);padding:8px 10px;border-radius:4px;max-width:calc(100% - 24px)}
@media (max-width:760px){.gallery{grid-template-columns:1fr 1fr;grid-template-rows:auto}.gallery .g{aspect-ratio:4/5}.gallery .g:first-child{grid-row:auto;grid-column:span 2;aspect-ratio:4/3}.gallery .g:nth-child(4){grid-column:span 2;aspect-ratio:16/9}}

/* ===== Sistema "documento técnico" ===== */
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;background-image:linear-gradient(90deg,color-mix(in srgb,var(--linea) 38%,transparent) 1px,transparent 1px);background-size:calc((min(100vw,var(--max)) - 2*var(--pad))/12) 100%;background-position:calc(50% - (min(100vw,var(--max)) - 2*var(--pad))/2) 0;opacity:.35}
main,header,footer{position:relative;z-index:1}
.sheet{display:grid;grid-template-columns:auto 1fr auto;gap:16px;align-items:center;font:500 11px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;padding:10px 0;border-top:1px solid var(--niebla);border-bottom:1px solid var(--linea);color:var(--gris)}
.sheet .no{color:var(--tinta);background:var(--lavanda);padding:5px 7px;letter-spacing:.06em}
.sheet .lb{color:var(--niebla)}
.sheet+h2{margin-top:28px}
@media (max-width:760px){.sheet .rv2{display:none}}
/* Mira de instrumento */

.xh{position:absolute;inset:0;pointer-events:none;z-index:2;opacity:0;transition:opacity .25s}
.xh.on{opacity:1}
.xh .xv{position:absolute;top:0;bottom:0;left:var(--x);width:1px;background:color-mix(in srgb,var(--lavanda) 45%,transparent)}
.xh .xz{position:absolute;left:0;right:0;top:var(--y);height:1px;background:color-mix(in srgb,var(--lavanda) 45%,transparent)}
.xh .xr{position:absolute;left:calc(var(--x) + 10px);top:calc(var(--y) + 10px);font:500 10px/1 var(--mono);letter-spacing:.08em;color:var(--lavanda-claro);background:var(--tinta);border:1px solid var(--linea);padding:5px 7px;white-space:nowrap}
/* Registro que corre */
.tlog{position:relative;z-index:1;display:grid;grid-template-columns:auto 1fr;border-top:1px solid var(--linea);font:500 11px/1 var(--mono);letter-spacing:.06em;text-transform:uppercase}
.tlog b{font-weight:500;color:var(--tinta);background:var(--lavanda);padding:12px 16px;white-space:nowrap}
.tlog .tl{overflow:hidden;mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);-webkit-mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}
.tlog .tt{display:flex;width:max-content;animation:tick 60s linear infinite}
.tlog span{padding:12px 28px;color:var(--gris);border-right:1px solid var(--linea);white-space:nowrap}
.tlog span::before{content:"●";color:var(--lavanda);margin-right:10px;font-size:8px;vertical-align:2px}
@keyframes tick{to{transform:translateX(-50%)}}
/* Marcas como tabla */
.proof .brands ul{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:0;border:1px solid var(--linea);border-radius:6px;overflow:hidden}
.proof .brands li{border-right:1px solid var(--linea);font-size:16px}
.proof .brands li:last-child{border-right:0}
.proof .brands a{display:flex;align-items:center;justify-content:center;height:56px;padding:0 8px;transition:background .2s,color .2s}
.proof .brands a:hover{background:var(--panel);color:var(--niebla)}
@media (max-width:760px){.proof .brands ul{grid-template-columns:repeat(3,minmax(0,1fr))}.proof .brands li:nth-child(3){border-right:0}.proof .brands li:nth-child(-n+3){border-bottom:1px solid var(--linea)}}
/* Ficha técnica */
.ficha{position:relative}
.ficha dl{margin-top:16px;display:grid}
.ficha dl div{display:grid;grid-template-columns:110px minmax(0,1fr);gap:12px;padding:12px 0;border-bottom:1px dashed var(--linea)}
.ficha dt{font:500 11px/1.6 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--gris)}
.ficha dd{color:var(--lavanda-claro);font-size:15.5px}
.ficha .stamp{position:absolute;right:20px;top:20px;font:500 10px/1 var(--mono);letter-spacing:.12em;color:var(--lavanda);border:1px solid var(--lavanda);padding:6px 8px;transform:rotate(-8deg)}
/* Hoja de especificaciones */
.ds{margin-top:44px;border-top:1px solid var(--niebla)}
.dh,.dr{display:grid;grid-template-columns:90px minmax(0,1.1fr) minmax(0,2fr) minmax(0,1.3fr);gap:24px;align-items:start;padding:22px 0;border-bottom:1px solid var(--linea)}
.dh{padding:12px 0;font:500 11px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--gris)}
.dr{position:relative;transition:background .25s}
.dr::before{content:"";position:absolute;left:-16px;top:0;bottom:0;width:3px;background:var(--lavanda);transform:scaleY(0);transform-origin:top;transition:transform .35s}
.dr:hover{background:color-mix(in srgb,var(--panel) 55%,transparent)}
.dr:hover::before{transform:none}
.dr .cd{font:500 13px/1.5 var(--mono);color:var(--lavanda)}
.dr .pr{display:flex;gap:12px;align-items:center;font:600 18px/1.3 var(--mono);letter-spacing:-.01em}
html[lang="zh-Hans"] .dr .pr{font-family:"Noto Sans SC",sans-serif}
.dr .pr i{flex:none;width:34px;height:34px;color:var(--lavanda)}
.dr .ap{color:var(--lavanda-claro);font-size:16px}
.dr .ev{font:500 12px/1.6 var(--mono);letter-spacing:.04em;color:var(--niebla);border-left:1px solid var(--lavanda);padding-left:14px}
@media (max-width:860px){.dh{display:none}.dr{grid-template-columns:60px minmax(0,1fr);gap:10px 16px}.dr .ap,.dr .ev{grid-column:2}}
/* Proceso guiado por el scroll */
.steps{position:relative;padding-left:34px}
.steps .rail{position:absolute;left:10px;top:8px;bottom:8px;width:2px;background:var(--linea)}
.steps .rail i{position:absolute;left:0;top:0;width:100%;height:0;background:var(--lavanda);box-shadow:0 0 12px var(--lavanda)}
.steps li::before{content:"";position:absolute;left:-29px;top:50%;width:12px;height:12px;margin-top:-6px;border-radius:50%;background:var(--tinta);border:2px solid var(--linea);transition:background .3s,border-color .3s,box-shadow .3s}
.steps li.on::before{background:var(--lavanda);border-color:var(--lavanda);box-shadow:0 0 0 5px color-mix(in srgb,var(--lavanda) 22%,transparent)}
.steps li{position:relative;transition:border-color .3s,background .3s}
.steps li.on{border-color:var(--lavanda-prof)}
@media (max-width:980px){.steps{border-left:0;margin-left:0}.steps li{padding:14px}}

/* ===== Diagrama del flujo ===== */
.proc2 .sub2{margin-top:10px;color:var(--gris);font:500 12px/1.4 var(--mono);letter-spacing:.1em;text-transform:uppercase}
.flow{position:relative;margin-top:44px}
.flow .track{position:absolute;left:10%;right:10%;top:54px;height:2px;background:repeating-linear-gradient(90deg,var(--linea) 0 8px,transparent 8px 14px)}
.flow .pkt{position:absolute;top:-6px;left:0;width:14px;height:14px;border-radius:3px;background:var(--lavanda);box-shadow:0 0 18px var(--lavanda);transform:translateX(-50%) rotate(8deg);transition:left .9s cubic-bezier(.6,0,.2,1)}
.flow ol{list-style:none;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px;position:relative}
.flow .st{display:flex;flex-direction:column;align-items:center;text-align:center;gap:8px;padding:0 4px;transition:opacity .4s}
.flow .st .sc{font:500 11px/1 var(--mono);color:var(--gris);letter-spacing:.1em}
.flow .st .si{width:96px;height:66px;padding:6px;background:var(--noche);border:1px solid var(--linea);border-radius:8px;color:var(--lavanda-claro);transition:border-color .4s,box-shadow .4s,transform .4s}
.flow .st .si svg{width:100%;height:100%}
.flow .st .si .acc{stroke:var(--lavanda)}
.flow .st b{font:600 15px/1.25 var(--mono);margin-top:6px}
.flow .st small{font:500 10.5px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;color:var(--lavanda)}
.flow .st p{font-size:14.5px;color:var(--gris);max-width:24ch}
.flow .st.on .si{border-color:var(--lavanda);box-shadow:0 0 0 4px color-mix(in srgb,var(--lavanda) 20%,transparent);transform:translateY(-3px)}
.proc2 .ticket{position:static;max-width:520px;margin:44px auto 0}
@media (max-width:860px){.flow .track{left:47px;right:auto;top:30px;bottom:30px;width:2px;height:auto;background:repeating-linear-gradient(180deg,var(--linea) 0 8px,transparent 8px 14px)}
 .flow .pkt{left:-6px!important;top:var(--py,0);transition:top .9s cubic-bezier(.6,0,.2,1)}
 .flow ol{grid-template-columns:1fr;gap:22px}.flow .st{display:grid;grid-template-columns:96px minmax(0,1fr);grid-template-rows:auto auto auto auto;text-align:left;align-items:start;column-gap:16px;row-gap:4px}
 .flow .st .si{grid-row:1/5;grid-column:1}.flow .st .sc,.flow .st b,.flow .st small,.flow .st p{grid-column:2}.flow .st b{margin-top:0}}
/* ===== Ecosistema ===== */
.eco{display:grid;grid-template-columns:minmax(0,1.2fr) 70px minmax(0,1fr) 70px minmax(0,1fr) 70px minmax(0,1fr);align-items:center;margin-top:44px}
.eco .col{display:grid;gap:14px}
.eco .node{position:relative;background:var(--noche);border:1px solid var(--linea);border-radius:8px;padding:18px}
.eco .node b{display:block;font:600 15px/1.25 var(--mono)}
.eco .node small{display:block;margin-top:6px;color:var(--gris);font-size:13.5px}
.eco .node.mdi{border-color:var(--lavanda);box-shadow:0 0 0 4px color-mix(in srgb,var(--lavanda) 14%,transparent),0 20px 50px -20px color-mix(in srgb,var(--lavanda) 45%,transparent);text-align:center}
.eco .node.mdi .logo{height:24px;margin:0 auto}
.eco .node.end{border-style:dashed}
.eco .link{position:relative;height:2px;background:var(--linea);overflow:visible}
.eco .link i{position:absolute;inset:0;background:repeating-linear-gradient(90deg,var(--lavanda) 0 10px,transparent 10px 20px);animation:flowx 1.2s linear infinite;opacity:.9}
.eco .link::after{content:"";position:absolute;right:-1px;top:-4px;border:5px solid transparent;border-left:7px solid var(--lavanda);border-right:0}
.eco .edge{position:absolute;left:50%;top:-22px;transform:translateX(-50%);font:500 10px/1 var(--mono);letter-spacing:.08em;text-transform:uppercase;color:var(--lavanda-claro);white-space:nowrap}
.eco .col.in .edge{left:auto;right:-62px;top:50%;transform:translateY(-50%);display:none}
@keyframes flowx{to{background-position:20px 0}}
@media (max-width:980px){.eco{grid-template-columns:1fr;gap:0}.eco .link{width:2px;height:46px;margin:0 auto}.eco .link i{background:repeating-linear-gradient(180deg,var(--lavanda) 0 10px,transparent 10px 20px);animation:flowy 1.2s linear infinite}.eco .link::after{right:-4px;top:auto;bottom:-2px;border:5px solid transparent;border-top:7px solid var(--lavanda);border-bottom:0}.eco .edge{left:14px;top:50%;transform:translateY(-50%)}}
@keyframes flowy{to{background-position:0 20px}}
/* ===== Mapa ===== */
.mapgrid{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:40px;align-items:center}
.mapfig{position:relative;margin:0}
.map{width:100%;height:auto;display:block}
.map .dots circle{fill:var(--linea)}
.map .dots circle.ar{fill:color-mix(in srgb,var(--lavanda) 55%,var(--linea))}
.map .dots circle.cv{fill:var(--lavanda)}
.map .ba .c{fill:var(--lavanda)}
.map .ba .r1,.map .ba .r2{fill:none;stroke:var(--lavanda);stroke-width:2;animation:ping 2.4s ease-out infinite;transform-box:fill-box;transform-origin:center}
.map .ba .r2{animation-delay:1.2s}
@keyframes ping{from{transform:scale(.6);opacity:1}to{transform:scale(4.5);opacity:0}}
.mapfig figcaption{position:absolute;transform:translate(14px,-50%);font:500 11px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;background:var(--tinta);border:1px solid var(--lavanda);padding:6px 8px;white-space:nowrap}
.map .dots circle{opacity:0;animation:dotin .6s ease forwards;animation-delay:calc(var(--d,0)*1ms)}
.mapfig.in .dots circle{opacity:1}
@keyframes dotin{to{opacity:1}}
@media (max-width:860px){.mapgrid{grid-template-columns:1fr}}

/* ===== Propuesta B: Editorial clara ===== */
.v-b{--tinta-b:#13131C;background:var(--niebla);color:var(--tinta)}
.v-b{--niebla-t:#13131C}
.v-b body,.v-b{}
body.v-b{background:var(--niebla);color:var(--tinta);--linea:#D5D4ED;--noche:#FFFFFF;--panel:#EAEAF6;--gris:#636374;--lavanda-claro:#4D4B8B;--logo-mdi:#13131C;--logo-latam:#8382BE}
body.v-b h1,body.v-b h2,body.v-b h3,body.v-b .who .lead{color:var(--tinta)}
body.v-b header{background:color-mix(in srgb,#F5F5F9 85%,transparent)}
body.v-b .bar nav a:hover,body.v-b .lang a:hover{color:var(--tinta)}
body.v-b .lang span{background:var(--tinta);color:#F5F5F9}
body.v-b .btn-primary{background:var(--tinta);color:#F5F5F9}
body.v-b .btn-primary:hover{background:#4D4B8B}
body.v-b .btn-ghost{color:var(--tinta);border-color:var(--tinta)}
body.v-b .kicker{color:#4D4B8B}.v-b .kicker::before{background:#4D4B8B}
body.v-b .sheet{border-top-color:var(--tinta)}
body.v-b .sheet .lb{color:var(--tinta)}
body.v-b .sheet .no{color:#F5F5F9;background:var(--tinta)}
body.v-b .ds{border-top-color:var(--tinta)}
body.v-b .dr .ev{color:var(--tinta)}
body.v-b .panel p,body.v-b .isnot li,body.v-b .who p:not(.lead),body.v-b .dr .ap,body.v-b .ficha dd{color:#2b2b3a}
body.v-b .proof{background:#EAEAF6}
body.v-b .contact{background:#EAEAF6}
body.v-b input,body.v-b textarea,body.v-b select{background:#fff;color:var(--tinta)}
body.v-b .band::before{opacity:.5}
body.v-b .band .big{filter:none}
body.v-b .map .dots circle{fill:#D5D4ED}
body.v-b .map .ba .c{fill:#4D4B8B}
body.v-b .mapfig figcaption{background:#fff;color:var(--tinta)}
body.v-b .eco .edge{color:#4D4B8B}
body.v-b .flow .st .si{color:#4D4B8B}
body.v-b .fab{background:var(--tinta);color:#F5F5F9}
body.v-b footer small{color:#9191A1}
body.v-b .ticket li{color:var(--tinta)}
.heroB .wrap{display:block;padding-top:clamp(56px,8vw,110px);padding-bottom:clamp(40px,6vw,72px)}
.heroB .mega{font-size:clamp(36px,6vw,92px);line-height:1;letter-spacing:-.045em;margin:26px 0 40px;max-width:22ch}
.heroB .hb-row{display:flex;flex-wrap:wrap;gap:24px 48px;align-items:center;justify-content:space-between;border-top:1px solid var(--tinta);padding-top:24px}
.heroB .sub{font-size:19px;max-width:40ch;color:#2b2b3a}
.heroB .facts{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));margin-top:48px;border-top:1px solid var(--linea)}
.heroB .facts div{padding:16px 16px 0 0}
.heroB .facts dt{font:500 10.5px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:#636374}
.heroB .facts dd{margin-top:8px;font:500 14px/1.4 var(--sans)}
body.v-b .hero::before{opacity:.5}
@media (max-width:860px){.heroB .facts{grid-template-columns:1fr 1fr}}

/* ===== Propuesta C: Sala de operaciones ===== */
.heroC{min-height:min(92vh,880px);display:flex;flex-direction:column;justify-content:space-between}
.heroC .mapbg{position:absolute;right:-4%;top:4%;bottom:60px;width:58%;opacity:.95;pointer-events:none}
.heroC .mapbg .map{height:100%;width:auto;margin-left:auto}
.heroC .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:end;flex:1}
.heroC .hc-l{padding:clamp(56px,8vw,110px) 0 56px}
.heroC h1{font-size:clamp(34px,5vw,62px);margin:22px 0;max-width:15ch;line-height:1.05}
.heroC .sub{font-size:clamp(17px,1.6vw,20px);color:var(--lavanda-claro);max-width:36ch}
.heroC .ctas{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}
.heroC .hc-r{align-self:end;padding-bottom:56px;justify-self:end}
.panel2{background:color-mix(in srgb,var(--noche) 85%,transparent);backdrop-filter:blur(8px);border:1px solid var(--linea);border-radius:8px;padding:16px 18px;min-width:280px;font:500 12px/1.4 var(--mono)}
.panel2 small{display:block;color:var(--gris);letter-spacing:.12em;text-transform:uppercase;font-size:10.5px;margin-bottom:10px}
.panel2 .row{display:flex;justify-content:space-between;gap:16px;padding:8px 0;border-top:1px dashed var(--linea)}
.panel2 .row span{color:var(--gris)}
.panel2 .okb{color:var(--lavanda);font-weight:500}
body.v-c .map .dots circle{fill:#2c2b40}
body.v-c .map .dots circle.ar{fill:#4D4B8B}
@media (max-width:860px){.heroC .wrap{grid-template-columns:1fr}.heroC .mapbg{width:100%;right:-20%;opacity:.45}.heroC .hc-r{justify-self:start;padding-top:0}}

/* Animaciones */
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes grow{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes up{from{opacity:0;transform:translateY(22px)}to{opacity:1;transform:none}}
@keyframes drift{to{background-position:64px 64px,64px 64px}}
@keyframes breathe{0%,100%{opacity:.75;transform:translate(-50%,-50%) scale(1)}50%{opacity:1;transform:translate(-50%,-50%) scale(1.08)}}
.hero::before{animation:drift 14s linear infinite}
.hero .w{display:inline-block;animation:up .9s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(.1s + var(--i)*.07s)}
.hero .kicker{animation:fade .8s ease both}
.hero p.sub{animation:up .9s cubic-bezier(.2,.8,.2,1) .55s both}
.hero .ctas{animation:up .9s cubic-bezier(.2,.8,.2,1) .7s both}
.rv{transition-delay:calc(var(--d,0)*.1s)}
header{transition:box-shadow .3s,background .3s}
header.scrolled{box-shadow:0 10px 30px -10px rgba(0,0,0,.6)}
.btn svg{transition:transform .25s}
.btn:hover svg{transform:translateX(3px)}
.steps .art svg .d{stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.4s cubic-bezier(.4,.1,.2,1)}
.steps li.in .art svg .d{stroke-dashoffset:0}
.ticket .bar-p{height:2px;background:var(--linea);border-radius:2px;margin:-6px 0 8px;overflow:hidden}
.ticket .bar-p i{display:block;height:100%;width:var(--p,70%);background:linear-gradient(90deg,var(--lavanda-prof),var(--lavanda));transition:width .6s ease}
.ticket li{transition:color .4s}
.ticket .dot{transition:background .4s,border-color .4s}
.photo{overflow:hidden}
.photo img{scale:1.12;will-change:transform}
.band::before{animation:breathe 7s ease-in-out infinite}
.band .big .lt{transition:transform 1.2s cubic-bezier(.2,.8,.2,1) .2s,opacity 1.2s ease .2s}
.band .big .md{transition:opacity 1s ease}
.js .band:not(.in) .big .lt{transform:translateX(-24px);opacity:0}
.js .band:not(.in) .big .md{opacity:0}
.js .band:not(.in) h2,.js .band:not(.in) p,.js .band:not(.in) .btn{opacity:0;transform:translateY(16px)}
.band h2,.band p,.band .btn{transition:opacity .9s ease,transform .9s ease}
.band h2{transition-delay:.5s}.band p{transition-delay:.65s}.band .btn{transition-delay:.8s}
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition:none!important}
  .co,.explode figcaption{opacity:1}
  .steps .art svg .d{stroke-dashoffset:0}
  .band .big .lt,.band .big .md,.js .band h2,.js .band p,.js .band .btn{opacity:1!important;transform:none!important}
  .photo img{scale:1}
}

@media (max-width:980px){
  .hero .wrap,.proof .wrap,.contact .wrap,.about,.proc{grid-template-columns:1fr}
  .explode{max-width:420px}
  .ticket{position:static}
}
@media (max-width:760px){
  .bar nav{display:none}
  .bar{gap:12px}.bar .lang{margin-left:auto}
  .grid4,form{grid-template-columns:1fr}
  .steps li{grid-template-columns:96px minmax(0,1fr);gap:16px;padding:14px}
  .co{font-size:10px} .co b{padding:5px 6px} .co i{display:none}
}

/* ===== Ajustes 26/11: marcas en color, banners por marca, laboratorios, Argentina y Chile ===== */
.proof .wrap{grid-template-columns:1fr;gap:28px;padding-top:48px;padding-bottom:48px}
.ptxt{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:12px 48px;align-items:center}
.ptxt .kicker{font-size:13px}
.ptxt p{font-size:clamp(17px,1.5vw,19px);max-width:52ch}
.proof .brands{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,2fr) minmax(0,1fr);gap:20px}
.bgrp small{display:block;font:500 11px/1.3 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--gris);margin-bottom:10px}
.proof .brands ul{display:grid;grid-template-columns:repeat(auto-fit,minmax(104px,1fr));gap:10px;border:0;border-radius:0;overflow:visible}
.proof .brands li,.proof .brands li:last-child{border:0;font-size:inherit}
.proof .brands a{display:flex;align-items:center;justify-content:center;height:92px;padding:0 14px;background:#fff;border-radius:8px;transition:transform .25s,box-shadow .25s}
.proof .brands a:hover{background:#fff;transform:translateY(-3px);box-shadow:0 14px 30px -14px color-mix(in srgb,var(--lavanda) 70%,transparent)}
.wm{font:700 22px/1 var(--sans);letter-spacing:-.03em;color:var(--bc,#13131C);white-space:nowrap}
.brands img,.plogos img,.bl img{height:38px;width:auto;max-width:86%;object-fit:contain;filter:none;opacity:1}
@media (max-width:980px){.ptxt{grid-template-columns:1fr}.proof .brands{grid-template-columns:1fr}}
@media (max-width:760px){.proof .brands ul{grid-template-columns:repeat(3,minmax(0,1fr))}.proof .brands a{height:68px;padding:0 8px}.proof .brands .wm{font-size:17px}.proof .brands li:nth-child(-n+3){border-bottom:0}}
/* Banners: uno por marca */
.banners{border-bottom:1px solid var(--linea);padding:36px 0 28px}
.bstage{position:relative;height:clamp(280px,34vw,400px);border-radius:12px;overflow:hidden;border:1px solid var(--linea);background:var(--noche)}
.bn{position:absolute;inset:0;margin:0;opacity:0;transition:opacity .9s ease;pointer-events:none}
.bn.on{opacity:1;pointer-events:auto}
.bn img{width:100%;height:100%;object-fit:cover;filter:grayscale(.35) brightness(.6);transform:scale(1.06);transition:transform 6s ease}
.bn.on img{transform:scale(1)}
.bn::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,color-mix(in srgb,var(--bc) 78%,#0b0b12) 0,color-mix(in srgb,var(--bc) 55%,transparent) 42%,transparent 78%)}
.bn figcaption{position:absolute;z-index:1;left:clamp(20px,4vw,48px);top:50%;transform:translateY(-50%);display:grid;gap:16px;justify-items:start;max-width:min(560px,80%)}
.bl{display:inline-flex;align-items:center;justify-content:center;background:#fff;border-radius:10px;height:84px;min-width:190px;padding:0 26px}
.bl .wm{font-size:32px}
.bl img{height:46px}
.bn b{font:600 clamp(22px,2.8vw,34px)/1.15 var(--mono);letter-spacing:-.02em;color:#fff;text-wrap:balance}
html[lang="zh-Hans"] .bn b{font-family:"Noto Sans SC",sans-serif}
.bn small{font:500 11px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:#fff;opacity:.85}
.bdots{display:flex;gap:8px;justify-content:center;margin-top:16px}
.bdots button{width:26px;height:4px;border:0;border-radius:2px;background:var(--linea);cursor:pointer;padding:0;transition:background .3s,width .3s}
.bdots button[aria-current="true"]{background:var(--lavanda);width:44px}
/* Laboratorios exclusivos */
.lab .note,.map-s .note{margin-top:12px;color:var(--gris);font-size:15.5px}
.gallery.g6{grid-template-columns:repeat(3,minmax(0,1fr));grid-template-rows:280px 280px}
.gallery.g6 .g:first-child{grid-row:auto}.gallery.g6 .g:nth-child(4){grid-column:auto}
@media (max-width:760px){.gallery.g6{grid-template-columns:1fr 1fr;grid-template-rows:auto}.gallery.g6 .g,.gallery.g6 .g:first-child,.gallery.g6 .g:nth-child(4){grid-column:auto;aspect-ratio:3/4}}
.gallery.g3{grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);grid-template-rows:280px 280px}
@media (max-width:760px){.gallery.g3{grid-template-columns:1fr 1fr;grid-template-rows:auto}.gallery.g3 .g:first-child{grid-column:span 2}}
.isnot a{color:var(--lavanda-claro);text-decoration:none;border-bottom:1px solid var(--lavanda)}
.isnot a:hover{color:var(--niebla)}
/* Argentina y Chile */
.cgrid{grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);margin-top:36px;align-items:start}
.ctabs{display:flex;gap:8px;margin-bottom:16px}
.ctabs button{font:500 13px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;padding:14px 20px;border:1px solid var(--linea);background:var(--noche);color:var(--gris);border-radius:6px;cursor:pointer;transition:background .2s,color .2s,border-color .2s}
.ctabs button:hover{color:var(--niebla);border-color:var(--lavanda)}
.ctabs button[aria-selected="true"]{background:var(--lavanda);color:var(--tinta);border-color:var(--lavanda)}
.cpanel{background:var(--noche);border:1px solid var(--linea);border-radius:10px;padding:clamp(20px,3vw,28px)}
.cpanel h3{font-size:24px}
.cpanel .lbl{display:block;font:500 11px/1.3 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--gris);margin:20px 0 10px}
.plogos{list-style:none;display:flex;flex-wrap:wrap;gap:8px}
.plogos li{background:#fff;border-radius:6px;height:50px;padding:0 16px;display:flex;align-items:center}
.plogos .wm{font-size:17px}.plogos img{height:26px}
.plogos li.pend{background:transparent}
.pend{border:1px dashed var(--lavanda-prof);color:var(--lavanda-claro);font:500 12px/1.4 var(--mono);letter-spacing:.06em;text-transform:uppercase}
.addr{font-size:17px}
.csoon{margin:14px 0 18px;color:var(--lavanda-claro);max-width:46ch}.addr.pend{display:inline-block;padding:8px 12px;border-radius:6px}
.cphotos{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin-top:16px}
.cphotos img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:6px}
.cphotos .ph{grid-column:1/-1;height:110px;display:grid;place-items:center;border-radius:6px}
.cmap iframe{display:block;width:100%;height:240px;border:0;border-radius:8px;margin-top:16px}
.cmap .mapph{height:140px;margin-top:16px;display:grid;place-items:center;border-radius:8px}
.mlink{display:inline-block;margin-top:10px;font-size:14px;color:var(--lavanda-claro);text-decoration:none;border-bottom:1px solid var(--lavanda)}
.map .ctry{cursor:pointer;outline:none}
.map .ctry circle{fill:color-mix(in srgb,var(--lavanda) 22%,var(--linea));transition:fill .3s}
.map .ctry:hover circle{fill:var(--lavanda-claro)}
.map .ctry.sel circle{fill:var(--lavanda)}
@media (max-width:860px){.cgrid{grid-template-columns:1fr}.mapfig{max-width:420px;margin:0 auto}}







main{overflow-x:clip}
/* ===== Panel de país v2: mismo sistema que la cadena ===== */
.cpanel{padding:26px 26px 22px;border-radius:16px}
.cpanel h3{font:600 26px/1.1 var(--sans);letter-spacing:-.02em}
.caddr{display:flex;align-items:flex-start;gap:12px;margin-top:14px;padding:14px 16px;border-radius:12px;background:color-mix(in srgb,var(--lavanda) 10%,transparent);border:1px solid color-mix(in srgb,var(--lavanda) 22%,transparent)}
.caddr svg{width:20px;height:20px;flex:none;color:var(--lavanda-claro);margin-top:2px}
.caddr span{font-size:16.5px;color:var(--niebla);line-height:1.35}
.caddr small{display:block;font:500 10.5px/1.4 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--lavanda-claro);margin-bottom:3px}
.cpanel .lbl{margin:22px 0 4px}
.cpanel .lgs{margin-top:10px;gap:12px 22px}
.cpanel .lgs li{opacity:0;transform:translateY(6px);animation:popin .5s cubic-bezier(.2,.8,.2,1) forwards;animation-delay:calc(var(--k,0)*.05s + .1s)}
.cpanel:hover .lgs img,.cpanel:hover .lgs .wm{opacity:.9}
/* Fotos + mapa en un solo bloque */
.cmedia{margin-top:22px;border-radius:14px;overflow:hidden;border:1px solid var(--linea);background:var(--tinta)}
.cstrip{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px}
.cstrip img{width:100%;height:128px;object-fit:cover;display:block;filter:saturate(.85);transition:filter .4s,transform .6s cubic-bezier(.2,.8,.2,1)}
.cstrip img:hover{filter:saturate(1.05);transform:scale(1.04)}
.cmap2{position:relative;border-top:2px solid var(--tinta)}
.cmap2 iframe{display:block;width:100%;height:230px;border:0;filter:invert(.92) hue-rotate(195deg) saturate(.55) brightness(.92) contrast(.95)}
.cmap2::after{content:"";position:absolute;inset:0;pointer-events:none;background:linear-gradient(180deg,transparent 60%,color-mix(in srgb,var(--tinta) 70%,transparent));mix-blend-mode:multiply}
.cmap2 .mlink{position:absolute;z-index:2;right:12px;bottom:12px;margin:0;display:inline-flex;align-items:center;gap:6px;padding:9px 14px;border-radius:999px;border:1px solid color-mix(in srgb,var(--lavanda) 50%,transparent);background:color-mix(in srgb,var(--tinta) 82%,transparent);backdrop-filter:blur(8px);color:var(--niebla);font:500 11px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;text-decoration:none;transition:background .25s,border-color .25s}
.cmap2 .mlink:hover{background:var(--lavanda);color:var(--tinta);border-color:var(--lavanda)}
@media (max-width:520px){.cstrip img{height:96px}.cmap2 iframe{height:200px}}
/* ===== Cadena de confianza v3: un solo sistema, peso equilibrado ===== */
.eco3 .elead{margin-top:14px;color:var(--lavanda-claro);font-size:clamp(17px,1.5vw,19px);max-width:52ch}
.eco3 .hint{margin-top:22px}
.kst{display:none;padding:16px 24px 0;font:500 11px/1 var(--mono);letter-spacing:.16em;text-transform:uppercase;color:var(--lavanda)}
.k3.core .kst{position:relative;z-index:1;padding:18px 22px 0}
.ch3{margin-top:48px;--cols:minmax(0,1fr) minmax(0,1.12fr) minmax(0,1fr);--gap:22px}
/* Recorrido */
.trk{position:relative;display:grid;grid-template-columns:var(--cols);column-gap:var(--gap);align-items:center;padding-bottom:22px}
.trk .tn,.trk .tv{position:relative;z-index:1}
.trk .tn{grid-row:1;display:inline-flex;align-items:center;gap:10px;font:500 11.5px/1 var(--mono);letter-spacing:.16em;text-transform:uppercase;color:var(--niebla);background:var(--tinta);padding-right:12px;justify-self:start}
.trk .tn:nth-of-type(1){grid-column:1}.trk .tn:nth-of-type(2){grid-column:2}.trk .tn:nth-of-type(3){grid-column:3}
.trk .tn i{width:9px;height:9px;border-radius:50%;background:var(--tinta);border:2px solid var(--lavanda)}
.trk .tn.c i{background:var(--lavanda);box-shadow:0 0 0 4px color-mix(in srgb,var(--lavanda) 25%,transparent)}
.trk .tv{grid-row:1;justify-self:end;font:500 10.5px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--lavanda-claro);background:var(--tinta);padding:0 10px}
.trk .tv:nth-of-type(1){grid-column:1}.trk .tv:nth-of-type(2){grid-column:2}
.trk .tl{position:absolute;left:4px;right:0;top:5px;height:1px;background:linear-gradient(90deg,var(--lavanda),var(--linea) 60%,var(--lavanda))}
.trk .wd{position:absolute;top:-3px;left:0;width:7px;height:7px;border-radius:50%;background:var(--lavanda-claro);box-shadow:0 0 10px var(--lavanda);animation:travel 5s linear infinite}
.trk .wd.d2{animation-delay:-1.7s}.trk .wd.d3{animation-delay:-3.4s}
/* Tres tarjetas, misma altura */
.cols{display:grid;grid-template-columns:var(--cols);gap:var(--gap);align-items:stretch}
.k3{background:var(--noche);border:1px solid var(--linea);border-radius:16px;display:flex;flex-direction:column;position:relative;overflow:hidden}
.k3:not(.core)::after{content:"";position:absolute;right:-70px;top:-70px;width:200px;height:200px;border-radius:50%;background:radial-gradient(closest-side,color-mix(in srgb,var(--lavanda) 22%,transparent),transparent);pointer-events:none}
.rw{flex:1;display:flex;flex-direction:column;justify-content:center;padding:22px 24px;border-top:1px solid var(--linea);transition:background .3s}
.rw:first-child{border-top:0}.k3 .kst+.rw{border-top:0}
.rw:hover,.rw.open{background:color-mix(in srgb,var(--lavanda) 6%,transparent)}
.rw .xpb{gap:14px}
.rw .xpb b{flex:1;min-width:0;font:600 19px/1.2 var(--sans);letter-spacing:-.015em;color:var(--niebla)}
.rw .ric{width:44px;height:44px;flex:none;filter:drop-shadow(0 6px 10px rgba(0,0,0,.45))}
.rw .xpc p{margin-top:10px;color:var(--lavanda-claro);font-size:14.5px;line-height:1.5}
.chev{flex:none;width:9px;height:9px;border-right:1.5px solid var(--lavanda-claro);border-bottom:1.5px solid var(--lavanda-claro);transform:rotate(45deg) translate(-2px,-2px);transition:transform .4s cubic-bezier(.3,1.4,.5,1)}
.xp.open .chev{transform:rotate(-135deg)}
/* Logos monocromos: no compiten con el contenido; color al pasar */
.lgs{list-style:none;display:flex;flex-wrap:wrap;align-items:center;gap:10px 20px;margin-top:16px}
.lgs li{display:flex;align-items:center;height:22px}
.lgs img{height:17px;width:auto;filter:brightness(0) invert(1);opacity:.62;transition:filter .3s,opacity .3s}
.lgs .wm{font:600 15px/1 var(--sans);color:var(--niebla)!important;opacity:.62;transition:opacity .3s}
.lgs .wm.sym{gap:6px}
.lgs .wm.sym img{height:15px;opacity:1}
.rw:hover .lgs img{opacity:.95}.rw:hover .lgs .wm{opacity:.95}
/* Núcleo */
.k3.core{border-color:color-mix(in srgb,var(--lavanda) 70%,transparent);background:#16152a;box-shadow:0 30px 70px -30px color-mix(in srgb,#4c48f7 55%,transparent)}
.k3.core .cin{position:relative;z-index:1;padding:22px 22px 20px;display:flex;flex-direction:column;height:100%}
.chd{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap}
.chd .logo{height:24px;width:auto}
.chd small{font:500 10px/1.3 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--lavanda-claro);text-align:right}
.tiles{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:18px}
.tile{all:unset;box-sizing:border-box;cursor:pointer;display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;background:color-mix(in srgb,var(--tinta) 55%,transparent);border:1px solid color-mix(in srgb,var(--lavanda) 22%,transparent);backdrop-filter:blur(6px);transition:background .3s,border-color .3s,transform .3s}
.tile img{width:34px;height:34px;flex:none;filter:drop-shadow(0 4px 8px rgba(0,0,0,.45));transition:transform .4s cubic-bezier(.3,1.6,.5,1)}
.tile b{font:600 14px/1.2 var(--sans);color:var(--niebla)}
.tile:hover{border-color:var(--lavanda)}
.tile:hover img{transform:rotate(-8deg) scale(1.08)}
.tile.on{background:color-mix(in srgb,var(--lavanda) 26%,transparent);border-color:var(--lavanda-claro)}
.tile:focus-visible{outline:2px solid var(--lavanda-claro);outline-offset:2px}
.tds{position:relative;margin-top:14px;min-height:64px;flex:1}
.td{position:absolute;inset:0 0 auto 0;color:var(--lavanda-claro);font-size:14.5px;line-height:1.5;opacity:0;transform:translateY(6px);transition:opacity .35s ease,transform .45s cubic-bezier(.2,.8,.2,1);pointer-events:none}
.td.on{opacity:1;transform:none}
.k3.core .where{margin-top:12px}
@media (max-width:1080px){
  .cols{grid-template-columns:1fr;max-width:560px}
  .trk{display:none}
  .kst{display:block}
}
@media (max-width:520px){.tiles{grid-template-columns:1fr}.chd small{text-align:left}}
@media (prefers-reduced-motion:reduce){.trk .wd{display:none}}
/* ===== Tocá y se abre ===== */
.xpb{all:unset;box-sizing:border-box;cursor:pointer;display:flex;align-items:center;gap:12px;width:100%}
.xpb:focus-visible{outline:2px solid var(--lavanda);outline-offset:4px;border-radius:6px}
.xi{flex:none;margin-left:auto;width:26px;height:26px;border-radius:50%;border:1px solid color-mix(in srgb,var(--lavanda) 55%,transparent);position:relative;transition:transform .45s cubic-bezier(.3,1.4,.5,1),background .3s,border-color .3s}
.xi::before,.xi::after{content:"";position:absolute;left:50%;top:50%;width:10px;height:1.5px;background:var(--lavanda-claro);transform:translate(-50%,-50%)}
.xi::after{transform:translate(-50%,-50%) rotate(90deg);transition:transform .45s cubic-bezier(.3,1.4,.5,1)}
.xp.open .xi{transform:rotate(180deg);background:var(--lavanda);border-color:var(--lavanda)}
.xp.open .xi::before,.xp.open .xi::after{background:var(--tinta)}
.xp.open .xi::after{transform:translate(-50%,-50%) rotate(0deg)}
.xpb:hover .xi{border-color:var(--lavanda)}
.xpc{display:grid;grid-template-rows:0fr;transition:grid-template-rows .5s cubic-bezier(.2,.8,.2,1)}
.xpc>div{overflow:hidden;min-height:0;opacity:0;transform:translateY(-6px);transition:opacity .4s ease,transform .5s cubic-bezier(.2,.8,.2,1)}
.xp.open .xpc{grid-template-rows:1fr}
.xp.open .xpc>div{opacity:1;transform:none;transition-delay:.08s}
/* Cadena */
.cn{padding:18px 18px 18px 20px}
.cn .xpb>b{font:600 18px/1.2 var(--sans);letter-spacing:-.015em;color:var(--niebla)}
.cn .xpc p{margin-top:10px}
.cn.dest{display:block}
.cn .cim{width:52px;height:52px;flex:none;filter:drop-shadow(0 8px 14px rgba(0,0,0,.5));animation:flt 6s ease-in-out infinite alternate}
.sn{font-size:11px;color:var(--lavanda);gap:10px}
.sn::before{content:"";width:18px;height:1px;background:var(--lavanda)}
.caps li{display:block;padding:0}
.caps .xpb{padding:12px 0;gap:12px}
.caps .xpb img{width:40px;height:40px;flex:none}
.caps .xpb b{font:600 16px/1.25 var(--sans);color:var(--niebla)}
.caps .xpc span{display:block;padding:0 0 12px 52px}
.caps li:hover img{animation:bob 1.2s ease-in-out infinite}
/* Método como lista desplegable */
.mlist{margin-top:40px;border-top:1px solid var(--linea)}
.mx{border-bottom:1px solid var(--linea);transition:background .3s}
.mx:hover,.mx.open{background:linear-gradient(90deg,color-mix(in srgb,var(--lavanda) 9%,transparent),transparent 70%)}
.mx .xpb{padding:20px 8px;gap:20px}
.mx .i3{width:56px;height:56px;flex:none}
.mx .mh{font:600 clamp(20px,2.2vw,28px)/1.15 var(--sans);letter-spacing:-.025em;color:var(--niebla)}
.mx .xi{width:34px;height:34px}
.mx .xpc>div{padding:0 8px 24px 84px;display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:24px;align-items:start}
.mx .xpc p{color:var(--lavanda-claro);font-size:16.5px;max-width:56ch}
.mev{font:500 11.5px/1.5 var(--mono);letter-spacing:.06em;text-transform:uppercase;color:var(--niebla);border-left:2px solid var(--lavanda);padding:4px 0 4px 14px}
@media (max-width:760px){.mx .xpc>div{grid-template-columns:1fr;padding-left:8px}.mx .i3{width:44px;height:44px}}
/* Proceso: el detalle se ve en el paso activo; tocá un paso para verlo */
.flow .st{cursor:pointer}
.flow .st p{max-height:0;opacity:0;overflow:hidden;transition:max-height .5s ease,opacity .4s ease}
.flow .st.on p{max-height:140px;opacity:1}
.flow .st:not(.on) .si.i3{opacity:.65;transform:scale(.94)}
.flow .st .si.i3{transition:opacity .4s,transform .4s,border-color .4s,box-shadow .4s}
.hint{display:inline-flex;align-items:center;gap:8px;margin-top:12px;font:500 11px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--gris)}
.hint::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--lavanda);animation:ping2 2s ease-out infinite}
/* ===== La cadena de confianza (rediseño) ===== */
.eco2 .elead{margin-top:14px;color:var(--lavanda-claro);font-size:clamp(17px,1.5vw,19px);max-width:52ch}
.chain{display:grid;grid-template-columns:minmax(0,1fr) 92px minmax(0,1.25fr) 92px minmax(0,1fr);align-items:center;margin-top:52px}
.stg{display:grid;gap:14px;align-content:center;position:relative}
.sn{display:flex;align-items:baseline;gap:12px;font:500 11px/1 var(--mono);letter-spacing:.16em;text-transform:uppercase;color:var(--gris);margin-bottom:4px}
.sn em{font:600 44px/.8 var(--mono);font-style:normal;letter-spacing:-.04em;color:transparent;-webkit-text-stroke:1px var(--lavanda)}
.cn{background:var(--noche);border:1px solid var(--linea);border-radius:14px;padding:22px 22px 20px;position:relative;overflow:hidden;transition:border-color .3s,transform .35s cubic-bezier(.2,.8,.2,1)}
.cn:hover{border-color:var(--lavanda-prof);transform:translateY(-3px)}
.cn>b,.cn div>b{display:block;font:600 19px/1.2 var(--sans);letter-spacing:-.015em;color:var(--niebla)}
.cn p{margin-top:6px;color:var(--gris);font-size:14.5px;line-height:1.5}
.cn .lg{list-style:none;display:flex;flex-wrap:wrap;gap:6px;margin-top:14px}
.cn .lg li{background:#fff;border-radius:6px;height:34px;padding:0 10px;display:flex;align-items:center}
.cn .lg img{height:15px;width:auto}
.cn .lg .wm{font-size:12.5px}.cn .lg .wm.sym{gap:5px}
.cn .lg li{opacity:0;transform:translateY(8px);transition:opacity .5s ease,transform .5s cubic-bezier(.2,.8,.2,1)}
.stg.in .cn .lg li{opacity:1;transform:none}
.stg.in .cn .lg li:nth-child(2){transition-delay:.06s}.stg.in .cn .lg li:nth-child(3){transition-delay:.12s}.stg.in .cn .lg li:nth-child(4){transition-delay:.18s}.stg.in .cn .lg li:nth-child(5){transition-delay:.24s}
/* Núcleo MDI */
.cn.core{padding:0;border-color:var(--lavanda);box-shadow:0 0 0 4px color-mix(in srgb,var(--lavanda) 12%,transparent),0 40px 80px -30px color-mix(in srgb,#4c48f7 55%,transparent);background:#16152a}
.flute.fc{height:100%;mask-image:none;-webkit-mask-image:none;opacity:.9}
.flute.fc .b1{width:120%;height:120%;left:-10%;top:30%}
.flute.fc .b2{width:80%;height:80%;left:-20%;top:-30%}
.cin{position:relative;z-index:1;padding:26px 26px 22px}
.cin>.logo{height:30px;width:auto}
.ctag{display:block;margin-top:10px;font:500 11px/1.4 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--lavanda-claro)}
.caps{list-style:none;margin-top:20px;display:grid;gap:2px;border-top:1px solid color-mix(in srgb,var(--lavanda) 30%,transparent)}
.caps li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:12px;align-items:center;padding:11px 0;border-bottom:1px solid color-mix(in srgb,var(--lavanda) 18%,transparent);opacity:0;transform:translateX(-10px);transition:opacity .6s ease,transform .6s cubic-bezier(.2,.8,.2,1);transition-delay:calc(.4s + var(--k)*.12s)}
.stg.in .caps li{opacity:1;transform:none}
.caps img{width:44px;height:44px;filter:drop-shadow(0 6px 10px rgba(0,0,0,.45))}
.caps li:hover img{animation:bob 1.2s ease-in-out infinite}
.caps b{display:block;font:600 15.5px/1.25 var(--sans);color:var(--niebla)}
.caps span{display:block;font-size:13.5px;line-height:1.45;color:var(--lavanda-claro);opacity:.85}
.where{display:inline-flex;align-items:center;gap:8px;margin-top:16px;font:500 11px/1 var(--mono);letter-spacing:.14em;text-transform:uppercase;color:var(--niebla)}
.where i{width:8px;height:8px;border-radius:50%;background:#B9F3E4;box-shadow:0 0 0 0 #B9F3E4;animation:ping2 2s ease-out infinite}
@keyframes ping2{to{box-shadow:0 0 0 10px transparent}}
/* Destino */
.cn.dest{display:grid;grid-template-columns:64px minmax(0,1fr);gap:14px;align-items:center}
.cn.dest img{width:64px;height:64px;filter:drop-shadow(0 8px 14px rgba(0,0,0,.5));animation:flt 6s ease-in-out infinite alternate}
.cn.dest:nth-child(3) img{animation-delay:-3s}
/* Conectores con pulsos */
.wire{position:relative;height:2px;align-self:center}
.wire .wt{position:absolute;inset:0;background:linear-gradient(90deg,var(--linea),var(--lavanda),var(--linea))}
.wire .wd{position:absolute;top:-3px;left:0;width:8px;height:8px;border-radius:50%;background:var(--lavanda-claro);box-shadow:0 0 12px var(--lavanda),0 0 2px #fff;animation:travel 2.4s linear infinite}
.wire .wd.d2{animation-delay:-.8s}.wire .wd.d3{animation-delay:-1.6s}
.wire::after{content:"";position:absolute;right:-2px;top:-5px;border:6px solid transparent;border-left:8px solid var(--lavanda);border-right:0}
@keyframes travel{from{left:0;opacity:0}15%{opacity:1}85%{opacity:1}to{left:calc(100% - 8px);opacity:0}}
.wl{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);font:500 10px/1.3 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--lavanda-claro);text-align:center;width:120px}
@media (max-width:1080px){
  .chain{grid-template-columns:1fr;gap:0;max-width:560px;margin-inline:auto}
  .wire{width:2px;height:70px;justify-self:center;margin:6px 0}
  .wire .wt{background:linear-gradient(180deg,var(--linea),var(--lavanda),var(--linea))}
  .wire .wd{left:-3px;animation-name:travelv}
  .wire::after{right:auto;left:-5px;top:auto;bottom:-4px;border:6px solid transparent;border-top:8px solid var(--lavanda);border-bottom:0}
  .wl{left:18px;bottom:auto;top:50%;transform:translateY(-50%);text-align:left;width:200px}
}
@keyframes travelv{from{top:0;opacity:0}15%{opacity:1}85%{opacity:1}to{top:calc(100% - 8px);opacity:0}}
@media (prefers-reduced-motion:reduce){.cn .lg li,.caps li{opacity:1!important;transform:none!important}.wire .wd{display:none}}
.chain .caps li.xp{display:block;padding:0;grid-template-columns:none}
.chain .caps .xpb b{display:block;flex:1;min-width:0}
.chain .caps .xpc span{display:block;padding:0 0 12px 52px;font-size:13.5px;line-height:1.45;color:var(--lavanda-claro)}
.chain .cn.dest{display:block}
.chain .cn .xpb>b{flex:1;min-width:0}

/* Despiece: etiquetas solo al pasar el mouse (o al tocar en celular) */
.co b{opacity:0;transform:translateX(10px);transition:opacity .35s ease,transform .45s cubic-bezier(.2,.8,.2,1);transition-delay:calc(var(--i)*.06s)}
.co::after{transform:scaleX(0)!important;transition:transform .5s cubic-bezier(.2,.8,.2,1);transition-delay:calc(var(--i)*.06s);animation:none!important}
.explode:hover .co b,.explode.show .co b,.explode:focus-within .co b{opacity:1;transform:none}
.explode:hover .co::after,.explode.show .co::after{transform:scaleX(1)!important}
.co span.pt{animation:ptp 2.2s ease-out infinite;animation-delay:calc(var(--i)*.3s)}
@keyframes ptp{0%{box-shadow:0 0 0 0 color-mix(in srgb,var(--lavanda) 60%,transparent)}100%{box-shadow:0 0 0 10px transparent}}
.explode{cursor:pointer}
.explode figcaption{transition:opacity .4s}
.explode:not(:hover):not(.show) figcaption{opacity:.0!important}
.explode .ehint{position:absolute;right:0;bottom:-6px;font:500 10.5px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--gris);display:flex;align-items:center;gap:8px;transition:opacity .3s}
.explode .ehint::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--lavanda);animation:ping2 2s ease-out infinite}
.explode:hover .ehint,.explode.show .ehint{opacity:0}
/* Objetos 3D a la derecha, lejos del título */
.hero .explode .fl1{width:24%;left:auto;right:-12%;top:-8%;z-index:-1}
.hero .explode .fl2{width:20%;left:auto;right:-12%;top:38%}
.hero .explode .fl3{width:18%;left:auto;right:-8%;bottom:4%}
@media (min-width:981px) and (max-width:1280px){.hero .explode .fl1{right:-4%;top:-10%;width:20%}.hero .explode .fl2{right:-4%}.hero .explode .fl3{right:-2%;bottom:4%}}
@media (max-width:980px){.hero .explode .fl1{right:-2%;top:-4%;width:22%}.hero .explode .fl2{right:-2%;top:44%}.hero .explode .fl3{right:2%;bottom:4%}}
.ehint .ht{display:none}@media (hover:none){.ehint .ht{display:inline}.ehint .hm{display:none}}
/* ===== Motion: vidrio acanalado + luz viva + textura ===== */
.flute{position:absolute;left:0;right:0;bottom:0;height:62%;z-index:0;overflow:hidden;pointer-events:none;mask-image:linear-gradient(180deg,transparent,#000 38%);-webkit-mask-image:linear-gradient(180deg,transparent,#000 38%)}
.flute .blob{position:absolute;border-radius:50%;filter:blur(40px);mix-blend-mode:screen;will-change:transform}
.flute .b1{width:46vw;height:46vw;left:calc(var(--fx,.55)*100% - 23vw);top:30%;background:radial-gradient(closest-side,#4c48f7,transparent);animation:drift1 14s ease-in-out infinite alternate;transition:left 1.2s cubic-bezier(.2,.8,.2,1)}
.flute .b2{width:34vw;height:34vw;left:8%;top:45%;background:radial-gradient(closest-side,var(--lavanda),transparent);animation:drift2 17s ease-in-out infinite alternate}
.flute .b3{width:26vw;height:26vw;right:6%;top:55%;background:radial-gradient(closest-side,#B9F3E4,transparent);opacity:.45;animation:drift1 19s ease-in-out infinite alternate-reverse}
@keyframes drift1{from{transform:translate(-6%,8%) scale(1)}to{transform:translate(10%,-10%) scale(1.25)}}
@keyframes drift2{from{transform:translate(0,0) scale(1.1)}to{transform:translate(30%,-12%) scale(.85)}}
.flute .ribs{position:absolute;inset:0;display:flex}
.flute .ribs span{flex:1;backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);background:linear-gradient(90deg,rgba(255,255,255,.10),rgba(255,255,255,0) 30%,rgba(19,19,28,.0) 62%,rgba(19,19,28,.38));border-left:1px solid rgba(255,255,255,.06)}
.hero .flute{height:58%}
.hero .wrap,.hero .tlog{position:relative;z-index:1}
.flute.fb{height:100%;mask-image:radial-gradient(ellipse 80% 75% at 50% 55%,#000 30%,transparent 80%);-webkit-mask-image:radial-gradient(ellipse 80% 75% at 50% 55%,#000 30%,transparent 80%)}
.band::before{display:none}
/* Banners: el vidrio acanalado deja ver la foto a la derecha */
.bribs{position:absolute;right:0;top:0;bottom:0;width:46%;display:flex;z-index:1;pointer-events:none;mask-image:linear-gradient(90deg,transparent,#000 30%);-webkit-mask-image:linear-gradient(90deg,transparent,#000 30%)}
.bribs i{flex:1;backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);background:linear-gradient(90deg,rgba(255,255,255,.14),transparent 35%,rgba(0,0,0,.22));border-left:1px solid rgba(255,255,255,.08);transform:translateY(100%);transition:transform .9s cubic-bezier(.2,.8,.2,1)}
.bn.on .bribs i{transform:none}
.bribs i:nth-child(1){transition-delay:.05s}.bribs i:nth-child(2){transition-delay:.1s}.bribs i:nth-child(3){transition-delay:.15s}.bribs i:nth-child(4){transition-delay:.2s}.bribs i:nth-child(5){transition-delay:.25s}.bribs i:nth-child(6){transition-delay:.3s}.bribs i:nth-child(7){transition-delay:.35s}.bribs i:nth-child(8){transition-delay:.4s}.bribs i:nth-child(9){transition-delay:.45s}
/* Textura granulada sobre todo el sitio (no plano) */
body::after{content:"";position:fixed;inset:-50%;z-index:80;pointer-events:none;opacity:.07;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .9 0'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)'/%3E%3C/svg%3E");animation:grainmove 1.2s steps(6) infinite}
@keyframes grainmove{0%{transform:translate(0,0)}20%{transform:translate(-3%,2%)}40%{transform:translate(2%,-3%)}60%{transform:translate(-2%,-1%)}80%{transform:translate(3%,3%)}100%{transform:translate(0,0)}}
/* Títulos grandes con brillo que recorre las letras */
.hero h1 .w{background:linear-gradient(100deg,var(--niebla) 40%,var(--lavanda-claro) 50%,var(--niebla) 60%);background-size:300% 100%;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent;animation:up .9s cubic-bezier(.2,.8,.2,1) both,sheen 6s ease-in-out infinite 2.5s;animation-delay:calc(.1s + var(--i)*.07s),calc(2.5s + var(--i)*.12s)}
@keyframes sheen{0%,60%{background-position:100% 0}100%{background-position:0 0}}
@media (prefers-reduced-motion:reduce){body::after{animation:none}.flute .blob{animation:none}}
/* ===== Ilustraciones 3D granuladas + estilo cápsulas ===== */
.i3 img{width:100%;height:100%;object-fit:contain;filter:drop-shadow(0 10px 18px rgba(0,0,0,.45))}
.flow .st .si.i3{width:118px;height:118px;padding:6px;border-radius:22px;background:radial-gradient(circle at 30% 20%,color-mix(in srgb,var(--lavanda) 22%,var(--noche)),var(--noche) 70%)}
.flow .track{top:64px}
.flow .st.on .si.i3 img{animation:bob 1.6s ease-in-out infinite}
.dr .pr i.i3{width:58px;height:58px;flex:none}
.dr:hover .pr i.i3 img{transform:rotate(-6deg) scale(1.08);transition:transform .4s cubic-bezier(.3,1.6,.5,1)}
@media (max-width:860px){.flow .track{left:58px}.flow .st{grid-template-columns:118px minmax(0,1fr)}}
/* Hero: objetos que flotan */
.explode .fl{position:absolute;z-index:3;pointer-events:none;filter:drop-shadow(0 18px 30px rgba(0,0,0,.5));animation:flt 7s ease-in-out infinite alternate,fade 1s ease both}
.explode .fl1{width:34%;left:-22%;top:4%;z-index:-1;opacity:.9;animation-duration:9s,1s}
.explode .fl2{width:24%;right:-10%;top:30%;animation-delay:-2s,1.6s}
.explode .fl3{width:20%;left:-24%;bottom:24%;animation-delay:-4s,1.9s}
@media (min-width:981px) and (max-width:1280px){.hero h1{font-size:clamp(34px,4.1vw,62px)}.explode .fl1{width:24%;left:-6%;top:-6%}.explode .fl3{left:-10%;bottom:30%}}
@keyframes flt{from{transform:translateY(-10px) rotate(-4deg)}to{transform:translateY(12px) rotate(5deg)}}
@media (max-width:760px){.explode .fl1{width:22%;left:auto;right:-4%;top:-2%}.explode .fl2{right:-2%;top:44%}.explode .fl3{left:auto;right:4%;bottom:6%}}
/* Franja con texto corriendo (estilo deepo) */
.marq{background:var(--lavanda);color:var(--tinta);overflow:hidden;border-block:1px solid var(--lavanda-claro);transform:rotate(-1.4deg);margin:40px -20px 0;position:relative;z-index:2}
.marq .mq{display:flex;width:max-content;animation:tick 32s linear infinite}
.marq span{font:600 clamp(26px,4vw,52px)/1 var(--mono);letter-spacing:-.03em;padding:22px 28px;white-space:nowrap}
.marq i{font-style:normal;font:600 clamp(26px,4vw,52px)/1 var(--mono);padding:22px 0;display:inline-block;animation:spin 6s linear infinite}
html[lang="zh-Hans"] .marq span{font-family:"Noto Sans SC",sans-serif}
@keyframes spin{to{transform:rotate(360deg)}}
/* Laboratorio: cápsulas en diagonal con fotos reales */
.labtop{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:40px;align-items:center}
.pills{position:relative;height:360px}
.pill{position:absolute;width:31%;height:92%;border-radius:999px;overflow:hidden;transform:rotate(28deg);border:1px solid var(--linea);box-shadow:0 30px 60px -20px rgba(0,0,0,.7)}
.pill img{width:100%;height:100%;object-fit:cover;transform:rotate(-28deg) scale(1.7)}
.pill.p0{left:8%;top:2%}.pill.p1{left:36%;top:-6%;height:100%}.pill.p2{left:64%;top:6%;height:86%}
.pills::before{content:"";position:absolute;width:62%;aspect-ratio:1;right:-4%;bottom:-14%;border-radius:50%;border:26px solid var(--lavanda);opacity:.85;clip-path:inset(30% 0 0 0)}
.pill-i{position:absolute;width:30%;left:-4%;bottom:-8%;filter:drop-shadow(0 20px 30px rgba(0,0,0,.6));animation:flt 6s ease-in-out infinite alternate}
.js .pills .pill{opacity:0;translate:0 40px;transition:opacity .8s ease,translate 1s cubic-bezier(.2,.8,.2,1)}
.js .pills.in .pill{opacity:1;translate:0 0}
.pills .p1{transition-delay:.12s}.pills .p2{transition-delay:.24s}
@media (max-width:860px){.labtop{grid-template-columns:1fr}.pills{height:280px}}
/* Tarjetas con resplandor en la esquina */
.panel,.cpanel,.flow .st .si{position:relative;overflow:hidden}
.panel::after,.cpanel::after{content:"";position:absolute;right:-60px;top:-60px;width:180px;height:180px;border-radius:50%;background:radial-gradient(closest-side,color-mix(in srgb,var(--lavanda) 38%,transparent),transparent);pointer-events:none;transition:transform .6s ease}
.panel:hover::after,.cpanel:hover::after{transform:scale(1.4)}
/* Cobertura y cierre */
.cbox{position:relative}
.cpin{position:absolute;right:-10px;top:-70px;width:110px;z-index:2;filter:drop-shadow(0 16px 24px rgba(0,0,0,.55));animation:flt 5s ease-in-out infinite alternate;pointer-events:none}
.band .bf{position:absolute;pointer-events:none;filter:drop-shadow(0 20px 30px rgba(0,0,0,.55));animation:flt 8s ease-in-out infinite alternate;z-index:0}
.band .bf1{width:min(150px,18vw);left:6%;top:14%}
.band .bf2{width:min(120px,14vw);right:8%;top:10%;animation-delay:-3s}
.band .bf3{width:min(170px,20vw);right:12%;bottom:6%;animation-delay:-5s;opacity:.8}
.band .wrap{position:relative;z-index:1}
@media (max-width:760px){.cpin{width:80px;top:-56px}.band .bf2{display:none}}
@media (prefers-reduced-motion:reduce){.js .pills .pill{opacity:1;translate:none}}
/* ===== Más animaciones ===== */
/* Barra de progreso de lectura */
.consent{display:flex;gap:12px;align-items:center;font:400 14.5px/1.4 var(--sans)!important;letter-spacing:0!important;text-transform:none!important;color:var(--gris);cursor:pointer;grid-column:1/-1}
.consent input{width:18px;height:18px;margin:0;accent-color:var(--lavanda);flex:none;min-height:0}
.consent a{color:var(--lavanda-claro)}
.sla{font:500 12px/1.4 var(--mono);letter-spacing:.04em;color:var(--gris)}
.sprog{position:fixed;left:0;top:0;height:2px;width:100%;transform-origin:left;transform:scaleX(var(--sp,0));background:linear-gradient(90deg,var(--lavanda-prof),var(--lavanda),var(--lavanda-claro));z-index:70;pointer-events:none}
/* Títulos: palabra por palabra */
.js h2.split .sw{display:inline-block;opacity:0;transform:translateY(.6em) rotate(2deg);filter:blur(4px);transition:opacity .7s ease,transform .8s cubic-bezier(.2,.8,.2,1),filter .7s ease;transition-delay:calc(var(--w)*.06s)}
.js h2.split.in .sw{opacity:1;transform:none;filter:none}
.js .kicker.kin::before{transform:skewX(-8deg) scaleX(0);transform-origin:left;transition:transform .6s cubic-bezier(.2,.8,.2,1)}
.js .kicker.kin.in::before{transform:skewX(-8deg) scaleX(1)}
/* Logos: entran de a uno y brillan al pasar */
.js .proof .brands li{opacity:0;transform:translateY(16px) scale(.96);transition:opacity .6s ease,transform .6s cubic-bezier(.2,.8,.2,1);transition-delay:calc(var(--k)*.06s)}
.js .proof .brands.in li{opacity:1;transform:none}
.proof .brands a{position:relative;overflow:hidden}
.proof .brands a::after{content:"";position:absolute;inset:0;background:linear-gradient(110deg,transparent 35%,rgba(131,130,190,.28) 50%,transparent 65%);transform:translateX(-120%);transition:transform .8s ease}
.proof .brands a:hover::after{transform:translateX(120%)}
.wm.sym{display:inline-flex;align-items:center;gap:9px;color:#13131C}
.wm.sym img{height:1.25em;width:auto;max-width:none;flex:none}
.proof .brands .wm.sym{font-size:17px;gap:7px;letter-spacing:-.02em}
.bl img{height:34px;width:auto;max-width:none}
@media (max-width:760px){.proof .brands .wm.sym{font-size:13px;gap:5px}}
/* Banners: el texto sube con cada marca y la barra marca el tiempo */
.bn .bl{transform:scale(.9) translateY(10px);opacity:0;transition:transform .8s cubic-bezier(.2,.8,.2,1) .15s,opacity .6s ease .15s}
.bn b,.bn small{transform:translateY(18px);opacity:0;transition:transform .8s cubic-bezier(.2,.8,.2,1),opacity .7s ease}
.bn b{transition-delay:.3s}.bn small{transition-delay:.45s}
.bn.on .bl,.bn.on b,.bn.on small{transform:none;opacity:1}
.bdots button{position:relative;overflow:hidden}
.bdots button[aria-current="true"]{background:var(--linea)}
.bdots button[aria-current="true"]::after{content:"";position:absolute;inset:0;background:var(--lavanda);transform-origin:left;animation:bfill var(--bt,4.2s) linear forwards}
.bstage.paused~.bdots button::after{animation-play-state:paused}
@keyframes bfill{from{transform:scaleX(0)}to{transform:scaleX(1)}}
/* Cifras */
.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:0;margin-top:28px;border-top:1px solid var(--linea)}
.stats .st{padding:22px 20px 4px 0;border-right:1px solid var(--linea)}
.stats .st:last-child{border-right:0}
.stats .st:not(:first-child){padding-left:20px}
.stats dt{font:600 clamp(34px,4vw,52px)/1 var(--mono);letter-spacing:-.03em;color:var(--niebla)}
.stats dd{margin-top:8px;color:var(--gris);font-size:14.5px}
@media (max-width:760px){.stats{grid-template-columns:1fr 1fr}.stats .st:nth-child(2){border-right:0}.stats .st:nth-child(3){padding-left:0}.stats .st{padding-bottom:16px}}
/* Galería: cortina al aparecer y foto ampliada */
.js .gallery .g{clip-path:inset(0 0 100% 0);transition:clip-path 1s cubic-bezier(.7,0,.2,1);transition-delay:calc(var(--d)*.09s)}
.js .gallery.in .g{clip-path:inset(0 0 0 0)}
.gallery .zoom{display:block;width:100%;height:100%;cursor:zoom-in}
.lbox{position:fixed;inset:0;z-index:90;background:color-mix(in srgb,var(--tinta) 92%,transparent);backdrop-filter:blur(6px);display:grid;grid-template-columns:64px 1fr 64px;align-items:center;padding:24px;animation:fade .3s ease}
.lbox[hidden]{display:none}
.lbox figure{margin:0;display:grid;justify-items:center;gap:14px}
.lbox img{max-width:100%;max-height:80vh;border-radius:10px;animation:lbin .45s cubic-bezier(.2,.8,.2,1)}
.lbox figcaption{font:500 12px/1 var(--mono);letter-spacing:.12em;text-transform:uppercase;color:var(--lavanda-claro)}
.lbox button{background:none;border:1px solid var(--linea);color:var(--niebla);width:48px;height:48px;border-radius:50%;font-size:24px;cursor:pointer;justify-self:center;transition:border-color .2s,background .2s}
.lbox button:hover{border-color:var(--lavanda);background:var(--panel)}
.lbox .lbx{position:absolute;top:20px;right:20px}
@keyframes lbin{from{opacity:0;transform:scale(.94)}to{opacity:1;transform:none}}
/* Luz que sigue al mouse en tarjetas */
.panel,.cpanel,.leader,.ticket{background-image:radial-gradient(420px circle at var(--mx2,-999px) var(--my2,-999px),color-mix(in srgb,var(--lavanda) 13%,transparent),transparent 60%)}
/* Proceso: los íconos flotan */
.flow .st.on .si svg{animation:bob 1.6s ease-in-out infinite}
@keyframes bob{50%{transform:translateY(-3px)}}
/* Mapa: país elegido late y el panel entra */
.map .pin{transition:opacity .4s}
.map .pin:not(.sel){opacity:.25}
.map .pin:not(.sel) .r1,.map .pin:not(.sel) .r2{animation:none;opacity:0}
.map .ctry.sel circle{animation:dotpulse 2.4s ease-in-out infinite;animation-delay:calc(var(--j,0)*8ms)}
@keyframes dotpulse{50%{fill:var(--lavanda-claro)}}
.cpanel:not([hidden]){animation:panelin .5s cubic-bezier(.2,.8,.2,1)}
.cpanel:not([hidden]) .plogos li{animation:popin .5s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(var(--k,0)*.05s + .1s)}
.cpanel:not([hidden]) .cphotos img{animation:popin .6s cubic-bezier(.2,.8,.2,1) both;animation-delay:calc(var(--k,0)*.08s + .25s)}
@keyframes panelin{from{opacity:0;transform:translateX(16px)}to{opacity:1;transform:none}}
@keyframes popin{from{opacity:0;transform:translateY(10px) scale(.95)}to{opacity:1;transform:none}}
/* Botones con brillo */
.btn-primary{position:relative;overflow:hidden}
.btn-primary::before{content:"";position:absolute;inset:0;background:linear-gradient(110deg,transparent 30%,rgba(255,255,255,.45) 50%,transparent 70%);transform:translateX(-120%);animation:shine 5s ease-in-out infinite 2s}
@keyframes shine{0%,70%{transform:translateX(-120%)}100%{transform:translateX(120%)}}
/* Ficha: el sello cae */
.js .ficha .stamp{opacity:0;transform:rotate(-8deg) scale(1.8);transition:opacity .4s ease .6s,transform .5s cubic-bezier(.3,1.6,.5,1) .6s}
.js .ficha.in .stamp{opacity:1;transform:rotate(-8deg) scale(1)}
@media (prefers-reduced-motion:reduce){
  .js h2.split .sw,.js .proof .brands li,.bn .bl,.bn b,.bn small,.js .ficha .stamp{opacity:1!important;transform:none!important;filter:none!important}
  .js .gallery .g{clip-path:none}
  .sprog{display:none}
}
/* Marcas: tamaño óptico parejo y grilla alineada */
.lgs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px 18px;align-items:center}
.lgs li{height:28px;display:flex;align-items:center;justify-content:flex-start}
.lgs img{height:calc(20px*var(--lf,1));max-width:100%;filter:brightness(0) invert(1);opacity:.72}
.lgs .wm{font:600 15px/1 var(--sans);letter-spacing:-.01em;opacity:.72}
.lgs .wm.sym{gap:7px}
.lgs .wm.sym img{height:1.15em;filter:brightness(0) invert(1);opacity:1}
.rw:hover .lgs img,.rw:hover .lgs .wm,.cpanel:hover .lgs img,.cpanel:hover .lgs .wm{opacity:.95}
.proof .brands a{padding:0 10px}.proof .brands img{height:calc(23px*var(--lf,1));max-width:92%}.proof .brands .wm.sym{font-size:15px;gap:6px}
.bl img{height:calc(30px*var(--lf,1))}
@media (max-width:420px){.lgs{grid-template-columns:repeat(2,minmax(0,1fr))}}

/* ===== Quiénes somos (editorial) ===== */
.about3 .ab1{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(28px,5vw,72px);align-items:end;margin-top:22px}
.about3 .ablead{font:600 clamp(30px,4.2vw,56px)/1.04 var(--mono);letter-spacing:-.035em;max-width:16ch;margin:0}
.about3 .abp{color:var(--lavanda-claro);font-size:clamp(16.5px,1.35vw,18.5px);line-height:1.6;max-width:46ch;padding-left:22px;border-left:1px solid var(--lavanda)}
.sl{display:block;font:500 11px/1 var(--mono);letter-spacing:.16em;text-transform:uppercase;color:var(--lavanda);margin-bottom:18px}
.sn2{display:grid;margin-top:clamp(56px,7vw,96px)}
.sn2>div{padding:28px 0 6px}
.sn2{grid-template-columns:1fr}
.sn2 .sy ul{grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(20px,3vw,40px)}
.sn2 .sy li{display:block;padding-top:16px;border-top:2px solid color-mix(in srgb,var(--lavanda) 45%,transparent)}
.sn2 .sy a{color:var(--niebla);text-decoration:none;border-bottom:1.5px solid var(--lavanda)}
.sn2 .sy a:hover{color:var(--lavanda-claro)}
.sn2 .sx{padding-left:clamp(20px,4vw,56px)}
.sn2 ul{list-style:none;display:grid;gap:16px}
.sn2 li{font:500 clamp(18px,1.7vw,22px)/1.3 var(--sans);letter-spacing:-.015em}
.sn2 .sy li{color:var(--niebla)}
.sn2 .sx li{color:var(--gris)}
.sn2 .sx li span{background:linear-gradient(var(--lavanda),var(--lavanda)) 0 58%/0 1.5px no-repeat;transition:background-size .9s cubic-bezier(.7,0,.2,1)}
.sn2.in .sx li span{background-size:100% 1.5px}
.sn2.in .sx li:nth-child(2) span{transition-delay:.25s}.sn2.in .sx li:nth-child(3) span{transition-delay:.5s}
.sn2 .sx a{color:var(--niebla);text-decoration:none;border-bottom:1px solid var(--lavanda);background:none}
.sn2 .sy li span{display:inline}
.sn2 .sy li::before{content:"";display:block;width:12px;height:8px;margin-bottom:14px;background:var(--lavanda);transform:skewX(-8deg)}
.sn2.in .sy li{animation:popin .7s cubic-bezier(.2,.8,.2,1) both}.sn2.in .sy li:nth-child(2){animation-delay:.12s}.sn2.in .sy li:nth-child(3){animation-delay:.24s}
.mv{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,5vw,72px);margin-top:clamp(56px,7vw,88px)}
.mv>div{position:relative;padding-top:22px}
.mv>div::before{content:"";position:absolute;left:0;top:0;height:2px;width:100%;background:linear-gradient(90deg,var(--lavanda),transparent);transform-origin:left;transform:scaleX(0);transition:transform 1.1s cubic-bezier(.7,0,.2,1)}
.mv>div.in::before{transform:scaleX(1)}
.mv p{font:400 clamp(18px,1.6vw,21px)/1.5 var(--sans);color:var(--niebla);letter-spacing:-.01em}
@media (max-width:860px){.about3 .ab1,.mv,.sn2 .sy ul{grid-template-columns:1fr}}
@media (prefers-reduced-motion:reduce){.sn2 .sx li span{background-size:100% 1.5px}.mv>div::before{transform:none}}
/* Cadena: centro con una frase y enlace al proceso */
.cstate{margin-top:20px;font:500 clamp(18px,1.6vw,21px)/1.4 var(--sans);letter-spacing:-.015em;color:var(--niebla);flex:1}
.clink{align-self:flex-start;margin-top:18px;display:inline-flex;gap:8px;align-items:center;padding:10px 16px;border-radius:999px;border:1px solid color-mix(in srgb,var(--lavanda) 60%,transparent);background:color-mix(in srgb,var(--tinta) 55%,transparent);backdrop-filter:blur(6px);color:var(--niebla);text-decoration:none;font:500 11px/1 var(--mono);letter-spacing:.1em;text-transform:uppercase;transition:background .25s,color .25s}
.clink:hover{background:var(--lavanda);color:var(--tinta)}
.clink span{transition:transform .3s}.clink:hover span{transform:translateY(3px)}
/* callouts a la derecha: aparecen al pasar el mouse, lejos del titulo */
.explode .co{right:-6%;width:auto;flex-direction:row-reverse}
.explode .co b{transform:translateX(-12px)}
.explode .co::after{transform-origin:left}
.explode .co span.pt{right:auto;left:-4px}
.explode .fl{transition:opacity .35s ease}
.explode:hover .fl,.explode.show .fl{opacity:0!important}
.explode .ehint{right:0}
@media (max-width:760px){.explode .co{right:0}}

/* sistema de recursos unificado: chip = marcador, regla = separador, punto = interacción */
.marq i{animation:none;width:clamp(16px,2vw,26px);height:clamp(10px,1.25vw,16px);padding:0;margin:0 clamp(18px,2.4vw,36px);background:var(--lavanda);transform:skewX(-8deg);vertical-align:middle;display:inline-block}
.mv>div::before{background:color-mix(in srgb,var(--lavanda) 45%,transparent)}
.sn2>div{padding-top:0}

/* enlaces en texto: color, sin subrayado (sistema) */
.sn2 .sy a,.sn2 .sx a,.cinfo a,.contact .direct a,.isnot a,.mlink,.consent a,.abp a{color:#A9A8DA;border-bottom:0;text-decoration:none;background:none;transition:color .25s}
.sn2 .sy a:hover,.cinfo a:hover,.contact .direct a:hover,.mlink:hover,.consent a:hover,.abp a:hover{color:var(--niebla)}

/* Qué somos: cada idea con su ilustración 3D, sin chips ni reglas */
.sn2 .sy li{border-top:0;padding-top:0;display:grid;grid-template-columns:64px minmax(0,1fr);gap:18px;align-items:start}
.sn2 .sy li::before{display:none}
.sn2 .sy .sic{width:64px;height:64px;filter:drop-shadow(0 10px 16px rgba(0,0,0,.5));animation:flt 6s ease-in-out infinite alternate;animation-delay:calc(var(--k)*-2s)}
.sn2 .sy li span{padding-top:6px}
.sn2 .sy li:hover .sic{transform:scale(1.06)}
@media (max-width:860px){.sn2 .sy li{grid-template-columns:52px minmax(0,1fr);gap:14px}.sn2 .sy .sic{width:52px;height:52px}.sn2 .sy li span{padding-top:4px}}
/* separador de la franja: punto, no chip */
.marq i{width:clamp(10px,1.1vw,14px);height:clamp(10px,1.1vw,14px);border-radius:50%;background:var(--tinta);transform:none}
@media (prefers-reduced-motion:reduce){.sn2 .sy .sic{animation:none}}

@media (min-width:861px){.sn2 .sy li{grid-template-columns:1fr;gap:14px}.sn2 .sy li span{padding-top:0}.sn2 .sy .sic{width:60px;height:60px}}
.mv>div::before{display:none}
.mv>div{padding-top:0}
.mv .sl{display:inline-flex;align-items:center;gap:10px}
.mv .sl::before{content:"";width:7px;height:7px;border-radius:50%;background:var(--lavanda);box-shadow:0 0 0 4px color-mix(in srgb,var(--lavanda) 20%,transparent)}

/* Sistema: el punto reemplaza al rombito en todo el sitio */
.kicker::before{width:7px;height:7px;border-radius:50%;transform:none;box-shadow:0 0 0 4px color-mix(in srgb,var(--lavanda) 20%,transparent);margin-left:4px;flex:none}
.js .kicker.kin::before{transform:scale(0);transition:transform .5s cubic-bezier(.3,1.6,.5,1)}
.js .kicker.kin.in::before{transform:scale(1)}
.flow .pkt{border-radius:50%;transform:translateX(-50%)}
.isnot .yes li::before{width:7px;height:7px;border-radius:50%;transform:none}

"""

JS = r"""
(function(){
  document.documentElement.classList.add('js');
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Aparición al hacer scroll
  var io='IntersectionObserver' in window ? new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}})},{threshold:.18}) : null;
  document.querySelectorAll('.rv,.io').forEach(function(el){io?io.observe(el):el.classList.add('in')});
  // Encabezado con sombra al bajar
  var hd=document.querySelector('header');
  // Parallax de la foto con corte a 8°
  var ph=document.querySelector('.photo img');
  var steps=document.querySelector('.steps'),fill=steps&&steps.querySelector('.rail i'),lis=steps?[].slice.call(steps.querySelectorAll('li')):[],lastAct=-2;
  var tk=document.querySelector('.ticket'),tli=tk?tk.querySelectorAll('li'):[],bar=tk&&tk.querySelector('.bar-p'),stt=tk?JSON.parse(tk.dataset.states):[];
  window.syncTicket=syncTicket;function syncTicket(a){if(!tk)return;tli.forEach(function(l,i){var c=i<a?'done':(i===a?'now':'todo');if(a>=4&&i===4)c='done';l.className=c;l.querySelector('.state').textContent=c==='done'?stt[0]:(c==='now'?stt[3]:stt[4])});bar.style.setProperty('--p',(Math.max(0,a+ (a>=4?1:0.5))*20)+'%')}
  var tick=false;
  function onScroll(){
    if(tick) return; tick=true;
    requestAnimationFrame(function(){
      hd.classList.toggle('scrolled',scrollY>10);document.body.classList.toggle('past',scrollY>innerHeight*.6);
      if(ph&&!reduce){var r=ph.parentNode.getBoundingClientRect(),vh=innerHeight;if(r.bottom>0&&r.top<vh){var p=(r.top+r.height/2-vh/2)/vh;ph.style.transform='translateY('+(p*-60)+'px)'}}
      if(steps){var rr=steps.getBoundingClientRect(),mid=innerHeight*.55,pr=Math.min(1,Math.max(0,(mid-rr.top)/rr.height));fill.style.height=(pr*100)+'%';var act=-1;lis.forEach(function(l,i){var b=l.getBoundingClientRect();if(b.top+b.height/2<mid)act=i;l.classList.toggle('on',b.top+b.height/2<mid)});if(act!==lastAct){lastAct=act;syncTicket(act)}}
      tick=false;
    });
  }
  addEventListener('scroll',onScroll,{passive:true}); addEventListener('resize',onScroll); onScroll();
  // Mira de instrumento en el inicio
  var hero=document.querySelector('.hero'),xh=hero&&hero.querySelector('.xh');
  if(xh&&!reduce&&matchMedia('(pointer:fine)').matches){var xr=xh.querySelector('.xr');
    hero.addEventListener('pointermove',function(e){var b=hero.getBoundingClientRect(),x=e.clientX-b.left,y=e.clientY-b.top;xh.style.setProperty('--x',x+'px');xh.style.setProperty('--y',y+'px');xh.classList.add('on');xr.textContent='X '+String(Math.round(x)).padStart(4,'0')+' · Y '+String(Math.round(y)).padStart(4,'0')});
    hero.addEventListener('pointerleave',function(){xh.classList.remove('on')});}
  // Profundidad del despiece con el mouse
  var ex=document.querySelector('.explode');
  if(ex&&!reduce&&matchMedia('(pointer:fine)').matches){
    ex.closest('.hero').addEventListener('pointermove',function(e){var b=ex.getBoundingClientRect();ex.style.setProperty('--mx',((e.clientX-b.left)/b.width-.5).toFixed(3));ex.style.setProperty('--my',((e.clientY-b.top)/b.height-.5).toFixed(3))});
    ex.closest('.hero').addEventListener('pointerleave',function(){ex.style.setProperty('--mx',0);ex.style.setProperty('--my',0)});
  }
  // Ilustraciones: cada trazo empieza un poco después del anterior
  document.querySelectorAll('.steps .art svg').forEach(function(sv){sv.querySelectorAll('.d').forEach(function(el,i){el.style.transitionDelay=(i*0.07)+'s'})});
  // La orden de ejemplo avanza paso a paso
  function runTicket(t){
    if(reduce) return;
    var li=t.querySelectorAll('li'),bar=t.querySelector('.bar-p'),st=JSON.parse(t.dataset.states);
    li.forEach(function(l){l.className='todo';l.querySelector('.state').textContent=st[4]});
    bar.style.setProperty('--p','0%');
    var i=0;(function step(){
      if(i<3){li[i].className='done';li[i].querySelector('.state').textContent=st[0];bar.style.setProperty('--p',((i+1)*20)+'%');i++;setTimeout(step,650)}
      else{li[3].className='now';li[3].querySelector('.state').textContent=st[3];bar.style.setProperty('--p','70%')}
    })();
  }
  var exf=document.querySelector('.explode');if(exf){exf.addEventListener('click',function(){exf.classList.toggle('show')})}
  // Núcleo: elegir una tarea muestra su detalle
  document.querySelectorAll('.k3.core').forEach(function(c){var ts=[].slice.call(c.querySelectorAll('.tile')),ds=[].slice.call(c.querySelectorAll('.td'));
    ts.forEach(function(t,i){t.addEventListener('click',function(){ts.forEach(function(u,j){u.classList.toggle('on',j===i);u.setAttribute('aria-pressed',j===i)});ds.forEach(function(d,j){d.classList.toggle('on',j===i)})})})});
  // Tocá y se abre
  document.querySelectorAll('.xp>.xpb').forEach(function(b){b.addEventListener('click',function(){var x=b.parentNode,o=!x.classList.contains('open');
    if(x.parentNode.classList.contains('caps')||x.parentNode.classList.contains('mlist')||x.parentNode.classList.contains('k3')){[].forEach.call(x.parentNode.children,function(y){if(y!==x){y.classList.remove('open');var bb=y.querySelector(':scope>.xpb');if(bb)bb.setAttribute('aria-expanded','false')}})}
    x.classList.toggle('open',o);b.setAttribute('aria-expanded',o)})});
  // Diagrama del flujo: el equipo recorre las estaciones
  var fl=document.querySelector('.flow');
  if(fl){var sts=[].slice.call(fl.querySelectorAll('.st')),pk=fl.querySelector('.pkt'),cur=0,timer=null;
    function place(i){sts.forEach(function(s,j){s.classList.toggle('on',j===i)});var s=sts[i],fb=fl.getBoundingClientRect(),sb=s.querySelector('.si').getBoundingClientRect(),tb=fl.querySelector('.track').getBoundingClientRect();
      pk.style.left=(sb.left+sb.width/2-tb.left)+'px';fl.style.setProperty('--py',(sb.top+sb.height/2-tb.top-7)+'px');pk.style.top='';
      if(window.matchMedia('(max-width:860px)').matches){pk.style.top=(sb.top+sb.height/2-tb.top-7)+'px'}
      if(typeof syncTicket==='function')syncTicket(i===4?4:i)}
    function run(){place(cur);cur=(cur+1)%sts.length}
    var fio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting&&!timer){run();timer=setInterval(run,reduce?3000:1700)}else if(!e.isIntersecting&&timer){clearInterval(timer);timer=null}})},{threshold:.3});fio.observe(fl);
    addEventListener('resize',function(){place((cur+sts.length-1)%sts.length)});
    sts.forEach(function(st,j){st.addEventListener('click',function(){clearInterval(timer);timer=-1;cur=j;place(j);cur=(j+1)%sts.length})});}
  // Mapa: los puntos aparecen en barrido
  document.querySelectorAll('.map .dots circle').forEach(function(c,i){c.style.setProperty('--d',(+c.getAttribute('cy'))*1.2|0)});
  // Banners: una marca por vez
  var bs=document.querySelector('.bstage');
  if(bs){var bn=[].slice.call(bs.querySelectorAll('.bn')),bd=[].slice.call(document.querySelectorAll('.bdots button')),bi=0,bt=null;
    function show(i){bi=(i+bn.length)%bn.length;bn.forEach(function(f,j){f.classList.toggle('on',j===bi)});bd.forEach(function(b,j){if(j===bi)b.setAttribute('aria-current','true');else b.removeAttribute('aria-current')})}
    function play(){if(reduce||bt)return;bt=setInterval(function(){show(bi+1)},4200)}
    function stop(){clearInterval(bt);bt=null}
    bd.forEach(function(b,j){b.addEventListener('click',function(){stop();show(j);play()})});
    bs.addEventListener('pointerenter',function(){stop();bs.classList.add('paused')});bs.addEventListener('pointerleave',function(){bs.classList.remove('paused');play()});play();}
  // Argentina / Chile: pestañas y clic en el mapa
  var cb=document.querySelector('.cbox');
  if(cb){var tabs=[].slice.call(cb.querySelectorAll('[role=tab]')),gs=[].slice.call(document.querySelectorAll('.map .ctry'));
    function pick(c){tabs.forEach(function(t){var on=t.dataset.c===c;t.setAttribute('aria-selected',on);document.getElementById('cp-'+t.dataset.c).hidden=!on});gs.forEach(function(g){g.classList.toggle('sel',g.dataset.c===c)});document.querySelectorAll('.map .pin').forEach(function(g){g.classList.toggle('sel',g.dataset.c===c)});var fc=document.querySelector('.mapfig figcaption');if(fc){var pn=document.querySelector('.map .pin[data-c="'+c+'"]'),sv=pn&&pn.ownerSVGElement;if(pn){var m=pn.transform.baseVal.consolidate().matrix,vb=sv.viewBox.baseVal;fc.style.left=(m.e/vb.width*100)+'%';fc.style.top=(m.f/vb.height*100)+'%';fc.textContent=document.getElementById('ct-'+c).textContent}}}
    tabs.forEach(function(t){t.addEventListener('click',function(){pick(t.dataset.c)})});
    gs.forEach(function(g){g.addEventListener('click',function(){pick(g.dataset.c);if(matchMedia('(max-width:860px)').matches)cb.scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'})})});
    pick(tabs[0].dataset.c);}
  // La luz del vidrio sigue al mouse
  document.querySelectorAll('.hero,.band,.k3.core').forEach(function(sec){var f=sec.querySelector('.flute');if(!f||reduce)return;sec.addEventListener('pointermove',function(e){var b=sec.getBoundingClientRect();f.style.setProperty('--fx',((e.clientX-b.left)/b.width).toFixed(3))})});
  // ===== Más animaciones =====
  // Títulos palabra por palabra y kicker que se dibuja
  if('IntersectionObserver' in window && !reduce){
    var sio=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');sio.unobserve(e.target)}})},{threshold:.25});
    document.querySelectorAll('main h2:not(.mega)').forEach(function(h){if(h.closest('.band'))return;var ws=h.textContent.trim().split(/\s+/);if(document.documentElement.lang.indexOf('zh')===0){h.classList.add('rv');sio.observe(h);return}
      h.setAttribute('aria-label',h.textContent.trim());h.innerHTML=ws.map(function(w,i){return '<span class="sw" aria-hidden="true" style="--w:'+i+'">'+w+'</span>'}).join(' ');h.classList.add('split');sio.observe(h)});
    document.querySelectorAll('main .kicker').forEach(function(k){if(k.closest('.hero'))return;k.classList.add('kin');sio.observe(k)});
    var br=document.querySelector('.proof .brands');if(br){br.querySelectorAll('li').forEach(function(l,i){l.style.setProperty('--k',i)});sio.observe(br)}
    var fi=document.querySelector('.ficha');if(fi)sio.observe(fi);
    var ga=document.querySelector('.gallery');if(ga)sio.observe(ga);
    var pl=document.querySelector('.pills');if(pl)sio.observe(pl);
  }
  // Contadores
  var cnts=[].slice.call(document.querySelectorAll('.cnt'));
  if(cnts.length&&'IntersectionObserver' in window&&!reduce){cnts.forEach(function(c){c.textContent='0'});
    var cio=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;cio.unobserve(e.target);var el=e.target,to=+el.dataset.to,t0=0;
      requestAnimationFrame(function g(ts){if(!t0)t0=ts;var p=Math.min(1,(ts-t0)/1400),v=1-Math.pow(1-p,3);el.textContent=Math.round(to*v);if(p<1)requestAnimationFrame(g)})})},{threshold:.6});
    cnts.forEach(function(c){cio.observe(c)});}
  // Barra de progreso de lectura
  var sp=document.querySelector('.sprog');
  if(sp){addEventListener('scroll',function(){var h=document.documentElement;sp.style.setProperty('--sp',(h.scrollTop/(h.scrollHeight-innerHeight)).toFixed(4))},{passive:true})}
  // Luz que sigue al mouse
  if(!reduce&&matchMedia('(pointer:fine)').matches){document.addEventListener('pointermove',function(e){var c=e.target.closest&&e.target.closest('.panel,.cpanel,.leader,.ticket');if(!c)return;var b=c.getBoundingClientRect();c.style.setProperty('--mx2',(e.clientX-b.left)+'px');c.style.setProperty('--my2',(e.clientY-b.top)+'px')})}
  // Logos y fotos del panel de país: orden de entrada
  document.querySelectorAll('.cpanel').forEach(function(p){p.querySelectorAll('.lgs li,.cstrip img').forEach(function(x,i){x.style.setProperty('--k',i)})});
  document.querySelectorAll('.map .ctry').forEach(function(g){[].forEach.call(g.querySelectorAll('circle'),function(c){c.style.setProperty('--j',+c.getAttribute('cy'))})});
  // Fotos del laboratorio ampliadas
  var lb=document.querySelector('.lbox'),zs=[].slice.call(document.querySelectorAll('.gallery .zoom')),zi=0;
  if(lb&&zs.length){var li=lb.querySelector('img'),lc=lb.querySelector('figcaption');
    function lopen(i){zi=(i+zs.length)%zs.length;li.src=zs[zi].getAttribute('href');li.alt=zs[zi].dataset.cap;lc.textContent=zs[zi].dataset.cap;lb.hidden=false;li.style.animation='none';li.offsetHeight;li.style.animation=''}
    zs.forEach(function(z,i){z.addEventListener('click',function(ev){ev.preventDefault();lopen(i)})});
    lb.querySelector('.lbx').onclick=function(){lb.hidden=true};lb.querySelector('.lbp').onclick=function(){lopen(zi-1)};lb.querySelector('.lbn').onclick=function(){lopen(zi+1)};
    lb.addEventListener('click',function(e){if(e.target===lb)lb.hidden=true});
    addEventListener('keydown',function(e){if(lb.hidden)return;if(e.key==='Escape')lb.hidden=true;if(e.key==='ArrowLeft')lopen(zi-1);if(e.key==='ArrowRight')lopen(zi+1)});}
  // Formulario
  var f=document.getElementById('contact-form'); if(!f) return;
  var st=document.getElementById('form-status'), b=f.querySelector('button');
  f.addEventListener('submit',function(ev){
    ev.preventDefault();
    if(f._honey.value) return;
    if(f.dataset.preview==='1'){st.textContent='Vista previa: el formulario se activa en la versión publicada. / Preview: the form is active on the published site.';st.className='status';return;}
    var d={}; new FormData(f).forEach(function(v,k){d[k]=v});
    b.disabled=true; b.textContent=f.dataset.sending; st.textContent=''; st.className='status';
    fetch(f.action,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(d)})
      .then(function(r){return r.json().then(function(j){if(!r.ok||String(j.success)==='false')throw 0;})})
      .then(function(){st.textContent=f.dataset.ok;f.reset()})
      .catch(function(){
        st.textContent=f.dataset.err; st.className='status err';
        var body=[f.dataset.lname+': '+d.nombre, f.dataset.lemail+': '+d.email, f.dataset.lcompany+': '+d.empresa, f.dataset.lcountry+': '+d.pais, f.dataset.ltype+': '+d.tipo,'',d.mensaje].join('\n');
        setTimeout(function(){location.href='mailto:'+f.dataset.to+'?cc='+f.dataset.cc+'&subject='+encodeURIComponent(d._subject)+'&body='+encodeURIComponent(body)},900);
      })
      .then(function(){b.disabled=false;b.textContent=f.dataset.send});
  });
})();
"""

ARROW = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.6"><path d="M3 8h10M9 4l4 4-4 4"/></svg>'

def page(k):
    t = T[k]; r = t["root"]
    ids = {"es": ("nosotros","metodo","proceso","contacto","laboratorio","cobertura"), "en": ("about","method","process","contact","lab","coverage"), "zh": ("guanyu","fangfa","liucheng","lianxi","shiyanshi","fugai")}[k]
    x = X[k]
    def href(code_path): return (r + code_path + "index.html")
    langs = "".join((f'<span aria-current="true">{lab}</span>' if c==k else f'<a href="{href(pth)}" hreflang="{T[c]["lang"]}" lang="{T[c]["lang"]}">{lab}</a>') for c,lab,pth in LANGS)
    foot_langs = "".join(f'<a href="{href(pth)}" hreflang="{T[c]["lang"]}" lang="{T[c]["lang"]}">{ {"es":"Español","en":"English","zh":"中文"}[c] }</a>' for c,lab,pth in LANGS if c!=k)
    is_li = "".join(f"<li>{x}</li>" for x in t["is_list"])
    isnot_li = "".join(f"<li>{x}</li>" for x in t["isnot_list"])
    type_opts = "".join(f"<option>{o}</option>" for o in t["f_type_opts"])
    h1_plain = t["hero_h1"].replace("|","")
    zh_font = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@400;500;700&display=swap" rel="stylesheet">' if k=="zh" else ""
    BR = {b[0]: b for b in BRANDS}
    def logo_of(slug, cls=""):
        _, name, url, grp, col = BR[slug]
        for ext in ("svg","png"):
            fp = ROOT/"assets"/"marcas"/f"{slug}.{ext}"
            if fp.exists():
                # Tamaño óptico: todos los logos ocupan un área visual parecida, sin importar si son anchos o compactos
                lf = 1.0
                if ext == "svg":
                    m = re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+) ([\d.]+)"', fp.read_text(encoding="utf-8"))
                    if m:
                        ar = float(m.group(1)) / float(m.group(2))
                        lf = (4.0 / ar) ** 0.5 * LOGO_OPTICO.get(slug, 1.0)
                return f'<img class="{cls}" src="{r}assets/marcas/{slug}.{ext}" alt="{name}" style="--lf:{lf:.3f}">'
        if (ROOT/"assets"/"marcas"/f"{slug}-simbolo.svg").exists():
            return f'<span class="wm sym {cls}" style="--bc:{col}"><img src="{r}assets/marcas/{slug}-simbolo.svg" alt="">{name}</span>'
        return f'<span class="wm {cls}" style="--bc:{col}">{name}</span>'
    def brand_html(slug,name,url,grp,col):
        return f'<li><a href="{url}" target="_blank" rel="noopener" title="{name}">{logo_of(slug)}</a></li>'
    brands = "".join(f'<div class="bgrp"><small>{t["groups"][g]}</small><ul>' + "".join(brand_html(*b) for b in BRANDS if b[3]==g) + '</ul></div>' for g in ("fab","op","seg"))
    # Banners: uno por marca
    def ban_line(grp, name):
        return {"fab": f'{x["ban_fab"]} {name}' if k!="zh" else f'{name} {x["ban_fab"]}', "op": f'{x["ban_op"]} {name}', "seg": f'{x["ban_seg"]} {name}'}[grp]
    ban_imgs = [KIT_PHOTOS[0], LAB_PHOTOS[0], KIT_PHOTOS[1], KIT_PHOTOS[2], LAB_PHOTOS[1], KIT_PHOTOS[3], LAB_PHOTOS[2], KIT_PHOTOS[0]]
    banners = "".join(f'<figure class="bn{" on" if i==0 else ""}" style="--bc:{col}" data-i="{i}"><img src="{r}assets/{ban_imgs[i % len(ban_imgs)]}" alt="" loading="lazy"><span class="bribs" aria-hidden="true">{"<i></i>"*9}</span><figcaption><span class="bl">{logo_of(slug,"lg")}</span><b>{ban_line(grp,name)}</b><small>{x["ban_sub"]}</small></figcaption></figure>' for i,(slug,name,url,grp,col) in enumerate(BRANDS))
    stats = "".join(f'<div class="st rv" style="--d:{i}"><dt><b class="cnt" data-to="{n}">{n}</b>{suf}</dt><dd>{lab}</dd></div>' for i,(n,suf,lab) in enumerate(t["stats"]))
    AC = ' aria-current="true"'
    ban_dots = "".join(f'<button type="button" aria-label="{b[1]}" data-i="{i}"{AC if i==0 else ""}></button>' for i,b in enumerate(BRANDS))
    # Galería de laboratorios (fotos reales)
    gallery = "".join(f'<figure class="g" style="--d:{i}"><a href="{r}assets/{ph}" class="zoom" data-cap="{cap}"><img src="{r}assets/{ph}" alt="{cap}" loading="lazy"></a><figcaption>{cap}</figcaption></figure>' for i,(ph,cap) in enumerate(zip(LAB_PHOTOS, t["lab_caps"])))
    FLUTE_CORE = '<div class="flute fc" aria-hidden="true"><i class="blob b1"></i><i class="blob b2"></i><div class="ribs">' + '<span></span>'*8 + '</div></div>'
    marq = "".join(f'<span>{w}</span><i></i>' for w in MARQUEE[k])
    pills = "".join(f'<span class="pill p{i}"><img src="{r}assets/{ph}" alt="" loading="lazy"></span>' for i,ph in enumerate(KIT_PHOTOS[:3]))
    # Países
    def country_panel(c, first):
        nm = x["countries"][c["code"]]
        parts = "".join(f'<li title="{BR[s][1]}">{logo_of(s)}</li>' for s in c["partners"])
        photos = "".join(f'<img src="{r}assets/{ph}" alt="" loading="lazy">' for ph in c["photos"])
        addr = c["addr"]
        if c["maps_q"]:
            from urllib.parse import quote_plus
            q = quote_plus(c["maps_q"])
            mapf = f'<iframe title="{nm}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://www.google.com/maps?q={q}&output=embed"></iframe><a class="mlink" href="https://www.google.com/maps/search/?api=1&query={q}" target="_blank" rel="noopener">{x["map_open"]} ↗</a>'
        else:
            mapf = ""
        PIN = '<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M8 15s5-4.6 5-8.5A5 5 0 0 0 3 6.5C3 10.4 8 15 8 15z"/><circle cx="8" cy="6.5" r="1.8"/></svg>'
        media = ""
        if photos or mapf:
            media = f'<div class="cmedia">' + (f'<div class="cstrip">{photos}</div>' if photos else "") + (f'<div class="cmap2">{mapf}</div>' if mapf else "") + '</div>'
        body = (f'<p class="caddr">{PIN}<span><small>{x["map_lab"]}</small>{addr}</span></p>' if addr else "") + \
               (f'<small class="lbl">{x["map_partners"]}</small><ul class="lgs">{parts}</ul>' if parts else "") + media
        if not (parts and addr):
            body += f'<p class="csoon">{x["map_soon"]}</p><a class="btn btn-ghost btn-sm" href="#{ids[3]}">{t["cta1"]} {ARROW}</a>'
        return f'<div class="cpanel" id="cp-{c["code"]}" role="tabpanel" aria-labelledby="ct-{c["code"]}"{"" if first else " hidden"}><h3>{nm}</h3>{body}</div>'
    ctabs = "".join(f'<button type="button" role="tab" id="ct-{c["code"]}" aria-controls="cp-{c["code"]}" aria-selected="{"true" if i==0 else "false"}" data-c="{c["code"]}">{x["countries"][c["code"]]}</button>' for i,c in enumerate(COUNTRIES))
    cpanels = "".join(country_panel(c, i==0) for i,c in enumerate(COUNTRIES))
    addr_rows = "".join(f'<div><dt>{x["countries"][c["code"]]}</dt><dd>{c["addr"] or x["map_ops"]}</dd></div>' for c in COUNTRIES)
    def sheet(n): return f'<span class="kicker">{t["sec"][n]}</span>'
    ficha = "".join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in t["ficha"])
    c = t["ds_cols"]
    ds_rows = "".join(f'<div class="mx xp rv{" open" if n==0 else ""}" style="--d:{n}"><button type="button" class="xpb" aria-expanded="{"true" if n==0 else "false"}"><i class="i3" aria-hidden="true"><img src="{r}assets/ilus/{METHOD_ILUS[ic]}.svg" alt="" loading="lazy"></i><span class="mh">{h}</span><i class="xi" aria-hidden="true"></i></button><div class="xpc"><div><p>{p}</p><span class="mev">{c[3]} · {e}</span></div></div></div>' for n,((ic,h,p),e) in enumerate(zip(t["principles"],t["evidence"])))
    datasheet = f'<div class="mlist">{ds_rows}</div>'
    st_ok = t["ticket_state"]
    log_items = "".join(f'<span>OS-2026-00{4871+i*7} · {t["steps"][i%5][0]} · {st_ok[min(i%5,3)] if i%5<3 else st_ok[3]}</span>' for i in range(10))
    tlog = f'<div class="tlog" aria-hidden="true"><b>{t["log_label"]}</b><div class="tl"><div class="tt">{log_items}{log_items}</div></div></div>'
    robots = '<meta name="robots" content="noindex, nofollow">' if NOINDEX else ""
    nav = "".join(f'<a href="{h}">{l}</a>' for h,l in t["nav"])
    callouts = "".join(f'<span class="co" style="top:{y}%;left:{x}%;--i:{i}"><b>{n}</b><span class="pt" aria-hidden="true"></span></span>' for i,((n,c),(x,y)) in enumerate(zip(t["callouts"], CALLOUT_POS)))
    principles = "".join(f'<article class="card rv" style="--d:{n%2}"><div class="img"><img src="{r}assets/{PHOTOS[ic]}" alt="" loading="lazy"></div><div class="body"><div class="ic" aria-hidden="true">{ICONS[ic]}</div><h3>{h}</h3><p>{p}</p></div></article>' for n,(ic,h,p) in enumerate(t["principles"]))
    steps = "".join(f'<li class="rv" style="--d:{min(i,1)}"><div class="art" aria-hidden="true">{STEP_ART[i]}</div><div><span class="n">0{i+1}</span><h3>{h}</h3><p>{p}</p></div></li>' for i,(h,p) in enumerate(t["steps"]))
    tk = ""
    for i,((s,_),state) in enumerate(zip(t["steps"], t["ticket_state"])):
        cls = "done" if i<3 else ("now" if i==3 else "todo")
        tk += f'<li class="{cls}"><span class="dot"></span><span>{s}</span><span class="state">{state}</span></li>'
    big_logo = LOGO.replace('class="logo"','class="big"').replace('<g fill="var(--logo-mdi)">','<g class="md" fill="var(--logo-mdi)">').replace('<g fill="var(--logo-latam)">','<g class="lt" fill="var(--logo-latam)">')
    parts = t["hero_h1"].split("|") if "|" in t["hero_h1"] else t["hero_h1"].split()
    words = ("" if "|" in t["hero_h1"] else " ").join(f'<span class="w" style="--i:{i}">{w}</span>' for i,w in enumerate(parts))
    import json as _j
    states = _j.dumps(t["ticket_state"]).replace('"','&quot;')
    layers = "".join(f'<span class="ly" style="top:{y0/9.2:.3f}%;height:{(y1-y0)/9.2:.3f}%;--i:{i};--z:{(i-2.5)*4:.1f};--dy:{(460-(y0+y1)/2)*0.85/(y1-y0)*100:.1f}%"><img src="{r}assets/despiece/p{i+1}.webp" alt="" width="670" height="{y1-y0}"></span>' for i,(y0,y1) in enumerate(LAYERS))
    SEC = {}
    HEAD = f"""<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t['title']}</title>
<meta name="description" content="{t['desc']}">
<link rel="canonical" href="{SITE_URL}/{t['path']}">
<link rel="alternate" hreflang="es" href="{SITE_URL}/">
<link rel="alternate" hreflang="en" href="{SITE_URL}/en/">
<link rel="alternate" hreflang="zh-Hans" href="{SITE_URL}/zh/">
{robots}
<link rel="alternate" hreflang="x-default" href="{SITE_URL}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{t['title']}">
<meta property="og:description" content="{t['desc']}">
<meta property="og:locale" content="{t['locale']}">
<meta property="og:image" content="{SITE_URL}/assets/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{r}favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{r}assets/icon-180.png">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Organization","name":"MDI Latam","url":"{SITE_URL}/","logo":"{SITE_URL}/assets/icon-512.png","description":"{t['desc']}","address":[{{"@type":"PostalAddress","streetAddress":"Balboa 220","addressLocality":"Buenos Aires","addressCountry":"AR"}},{{"@type":"PostalAddress","addressCountry":"CL"}}],"areaServed":["AR","CL"]}}</script>
<meta name="theme-color" content="#13131C">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Martian+Mono:wght@500;600&display=swap" rel="stylesheet">
{zh_font}
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">{t['skip']}</a>
<header><div class="wrap bar">
  <a href="#top" aria-label="MDI Latam">{LOGO}</a>
  <nav aria-label="Principal">{nav}</nav>
  <div class="lang" aria-label="Idioma / Language / 语言">{langs}</div>
  <a class="btn btn-primary btn-sm hcta" href="#{ids[3]}">{t['nav_cta']}</a>
</div></header>

<main id="main">
"""
    SEC["HERO"] = f"""<section class="hero" id="top"><div class="flute" aria-hidden="true"><i class="blob b1"></i><i class="blob b2"></i><i class="blob b3"></i><div class="ribs"><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div></div><div class="wrap">
  <div>
    <span class="kicker">{t['hero_kicker']}</span>
    <h1 aria-label="{h1_plain}"><span aria-hidden="true">{words}</span></h1>
    <p class="sub">{t['hero_sub']}</p>
    <div class="ctas"><a class="btn btn-primary" href="#{ids[3]}">{t['cta1']} {ARROW}</a><a class="btn btn-ghost" href="#{ids[2]}">{t['cta2']}</a></div>
  </div>
  <figure class="explode">
    <img class="fl fl1" src="{r}assets/ilus/orbe.svg" alt="" aria-hidden="true"><img class="fl fl2" src="{r}assets/ilus/chip.svg" alt="" aria-hidden="true"><img class="fl fl3" src="{r}assets/ilus/escudo.svg" alt="" aria-hidden="true">
    <div class="layers" role="img" aria-label="{t['hero_alt']}">{layers}</div>
    {callouts}
    <figcaption>{t['hero_note']}</figcaption><span class="ehint" aria-hidden="true"><span class="hm">{t['hero_hint']}</span><span class="ht">{t['hero_hint_t']}</span></span>
  </figure>
</div>
</section>

"""
    SEC["PROOF"] = f"""<section class="proof"><div class="wrap">
  <div class="ptxt"><span class="kicker">{t['brands_label']}</span><p>{t['proof']}</p></div>
  <div class="brands">{brands}</div>
</div></section>
"""
    SEC["BANNERS"] = f"""<section class="banners" aria-roledescription="carousel" aria-label="{t['brands_label']}"><div class="wrap">
  <div class="bstage">{banners}</div>
  <div class="bdots">{ban_dots}</div>
</div></section>
"""
    SEC["LAB"] = f"""<div class="marq" aria-hidden="true"><div class="mq">{marq}{marq}</div></div>
<section class="block lab" id="{ids[4]}"><div class="wrap">
  <div class="labtop">
    <div><span class="kicker">{t['lab_kicker']}</span>
    <h2>{t['lab_h2']}</h2>
    <p class="note">{t['lab_note']}</p></div>
    <div class="pills rv" aria-hidden="true">{pills}<img class="pill-i" src="{r}assets/ilus/celular.svg" alt=""></div>
  </div>
  <div class="gallery{" g6" if len(LAB_PHOTOS)==6 else (" g3" if len(LAB_PHOTOS)==3 else "")} rv">{gallery}</div>
</div></section>

"""
    is_sp = "".join(f'<li style="--k:{j}"><img class="sic" src="{r}assets/ilus/{ic}.svg" alt="" aria-hidden="true"><span>{x_}</span></li>' for j,(ic,x_) in enumerate(zip(["escudo","chip","engranaje"], t["is_list"])))
    no_sp = "".join(f'<li><span>{x_}</span></li>' for x_ in t["isnot_list"])
    SEC["ABOUT"] = f"""<section class="block about3" id="{ids[0]}"><div class="wrap">
  {sheet(0)}
  <div class="ab1">
    <h2 class="ablead">{t['who_lead']}</h2>
    <p class="abp rv">{t['who_p']}</p>
  </div>
  <div class="sn2 rv">
    <div class="sy"><ul>{is_sp}</ul></div>
  </div>
  <div class="mv">
    <div class="rv"><span class="sl">{t['mision_t']}</span><p>{t['mision']}</p></div>
    <div class="rv" style="--d:1"><span class="sl">{t['vision_t']}</span><p>{t['vision']}</p></div>
  </div>
</div></section>

"""
    SEC["PHOTO"] = f"""<div class="photo"><figure>
  <img src="{r}assets/laboratorio.jpg" alt="{t['photo_alt']}" loading="lazy">
  <figcaption>{t['photo_caption']}</figcaption>
</figure></div>

"""
    SEC["METHOD"] = f"""<section class="block" id="{ids[1]}"><div class="wrap">
  {sheet(1)}
  <h2>{t['method_h2']}</h2>
  {datasheet}
</div></section>

"""
    SEC["PROCESS"] = f"""<section class="block" id="{ids[2]}" style="padding-top:0"><div class="wrap">
  {sheet(2)}
  <h2>{t['process_h2']}</h2>
  <div class="proc">
    <ol class="steps"><span class="rail" aria-hidden="true"><i></i></span>{steps}</ol>
    <aside class="ticket" aria-label="{t['ticket_label']}" data-states="{states}">
      <div class="ticket-head"><small>{t['ticket_label']}</small><b>OS-2026-004871</b></div><div class="bar-p"><i></i></div>
      <ol>{tk}</ol>
    </aside>
  </div>
</div></section>

"""
    SEC["BAND"] = f"""<section class="band io"><div class="flute fb" aria-hidden="true"><i class="blob b1"></i><i class="blob b2"></i><i class="blob b3"></i><div class="ribs"><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span><span></span></div></div><img class="bf bf1" src="{r}assets/ilus/celular.svg" alt="" aria-hidden="true"><img class="bf bf2" src="{r}assets/ilus/engranaje.svg" alt="" aria-hidden="true"><img class="bf bf3" src="{r}assets/ilus/orbe.svg" alt="" aria-hidden="true"><div class="wrap">
  {big_logo}
  <h2>{t['band_h2']}</h2>
  <p>{t['band_p']}</p>
  <a class="btn btn-primary" href="#{ids[3]}">{t['cta1']} {ARROW}</a>
</div></section>

"""
    SEC["CONTACT"] = f"""<section class="block contact" id="{ids[3]}"><div class="wrap">
  <div>
    {sheet(3)}
    <h2>{t['contact_h2']}</h2>
    <p class="lead">{t['contact_p']}</p>
    <dl class="cinfo">
      {"" if PREVIEW else f"<div><dt>{t['c_email']}</dt><dd><a href='mailto:{FORM_TO}'>{FORM_TO}</a></dd></div>"}
      {addr_rows}
    </dl>
  </div>
  <form id="contact-form" action="{"" if PREVIEW else "https://formsubmit.co/ajax/"+FORM_TO}" method="POST" data-preview="{1 if PREVIEW else 0}"
    data-to="{"" if PREVIEW else FORM_TO}" data-cc="{"" if PREVIEW else FORM_CC}" data-ok="{t['f_ok']}" data-err="{t['f_err']}" data-send="{t['f_send']}" data-sending="{t['f_sending']}"
    data-lname="{t['f_name']}" data-lemail="{t['f_email']}" data-lcompany="{t['f_company']}" data-lcountry="{t['f_country']}" data-ltype="{t['f_type']}">
    <input type="hidden" name="_subject" value="{t['f_subject']}">
    <input type="hidden" name="_cc" value="{"" if PREVIEW else FORM_CC}">
    <input type="hidden" name="_template" value="table">
    <input type="hidden" name="idioma" value="{t['this_label']}">
    <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <div class="field"><label for="f-nombre">{t['f_name']}</label><input id="f-nombre" name="nombre" autocomplete="name" required></div>
    <div class="field"><label for="f-email">{t['f_email']}</label><input id="f-email" name="email" type="email" autocomplete="email" required></div>
    <div class="field"><label for="f-empresa">{t['f_company']}</label><input id="f-empresa" name="empresa" autocomplete="organization" required></div>
    <div class="field"><label for="f-pais">{t['f_country']}</label><input id="f-pais" name="pais" autocomplete="country-name"></div>
    <div class="field full"><label for="f-tipo">{t['f_type']}</label><select id="f-tipo" name="tipo">{type_opts}</select></div>
    <div class="field full"><label for="f-msg">{t['f_msg']}</label><textarea id="f-msg" name="mensaje" required></textarea></div>
    <label class="consent full"><input type="checkbox" name="acepta_privacidad" value="si" required><span>{t['f_consent']}</span></label>
    <div class="form-foot"><button class="btn btn-primary" type="submit">{t['f_send']}</button><small class="sla">{t['f_sla']}</small><p class="status" id="form-status" role="status" aria-live="polite"></p></div>
  </form>
</div></section>
"""
    SEC["FOOT"] = f"""</main>

<footer><div class="wrap">
  <a href="#top" aria-label="MDI Latam">{LOGO}</a>
  <nav>{nav}<a href="#{ids[3]}">{t['nav_cta']}</a><a href="/privacidad/">{t['foot_priv']}</a>{foot_langs}</nav>
  <small>{t['footer_rights']}</small>
</div></footer>
<a class="fab" href="#{ids[3]}">{t['nav_cta']} {ARROW}</a>
<div class="lbox" hidden><button type="button" class="lbx" aria-label="×">×</button><button type="button" class="lbp" aria-label="‹">‹</button><figure><img alt=""><figcaption></figcaption></figure><button type="button" class="lbn" aria-label="›">›</button></div>
<i class="sprog" aria-hidden="true"></i>
<script>{JS}</script>
</body>
</html>"""
    # --- Diagrama del flujo ---
    stations = "".join(f'<li class="st" data-i="{i}"><div class="si i3" aria-hidden="true"><img src="{r}assets/ilus/{FLOW_ILUS[i]}.svg" alt="" loading="lazy"></div><b>{h}</b><small>{x["flow_tags"][i]}</small><p>{p}</p></li>' for i,(h,p) in enumerate(t["steps"]))
    flow = f'<div class="flow rv"><div class="track" aria-hidden="true"><i class="pkt"></i></div><ol>{stations}</ol></div>'
    ticket = f"""<aside class="ticket" aria-label="{t['ticket_label']}" data-states="{states}"><div class="ticket-head"><small>{t['ticket_label']}</small><b>OS-2026-004871</b></div><div class="bar-p"><i></i></div><ol>{tk}</ol></aside>"""
    SEC["PROCESS"] = f"""<section class="block proc2" id="{ids[2]}"><div class="wrap">
  {sheet(2)}
  <h2>{t['process_h2']}</h2>
  <p class="sub2">{x['flow_h']}</p><span class="hint">{ECO[k]['hint_flow']}</span>
  {flow}
  {ticket if VARIANT in ("a","c") else ""}
</div></section>
"""
    # --- Ecosistema ---
    n = x["eco_n"]; e = x["eco_e"]
    E = ECO[k]
    def lg(grp): return "".join(f'<li title="{b[1]}">{logo_of(b[0])}</li>' for b in BRANDS if b[3] in grp)
    def row(title, desc, vis="", ic="", open_=False):
        im = f'<img class="ric" src="{r}assets/ilus/{ic}.svg" alt="" aria-hidden="true">' if ic else ""
        return (f'<div class="rw xp{" open" if open_ else ""}"><button type="button" class="xpb" aria-expanded="{"true" if open_ else "false"}">{im}<b>{title}</b><i class="chev" aria-hidden="true"></i></button>'
                f'{vis}<div class="xpc"><div><p>{desc}</p></div></div></div>')
    tiles = "".join(f'<button type="button" class="tile{" on" if i==0 else ""}" data-i="{i}" aria-pressed="{"true" if i==0 else "false"}"><img src="{r}assets/ilus/{ic}.svg" alt="" aria-hidden="true"><b>{h}</b></button>' for i,(ic,h,d) in enumerate(E["caps"]))
    tdesc = "".join(f'<p class="td{" on" if i==0 else ""}" data-i="{i}">{d}</p>' for i,(ic,h,d) in enumerate(E["caps"]))
    SEC["ECO"] = f"""<section class="block eco3"><div class="wrap">
  <span class="kicker">{x['eco_k']}</span>
  <h2>{x['eco_h']}</h2>
  <p class="elead">{E['lead']}</p>
  <div class="ch3 rv">
    <div class="trk" aria-hidden="true">
      <span class="tn"><i></i>{E['st'][0]}</span><span class="tv">{E['w1']} →</span>
      <span class="tn c"><i></i>{E['st'][1]}</span><span class="tv">{E['w2']} →</span>
      <span class="tn"><i></i>{E['st'][2]}</span>
      <b class="tl"><i class="wd"></i><i class="wd d2"></i><i class="wd d3"></i></b>
    </div>
    <div class="cols">
      <article class="k3"><span class="kst">{E['st'][0]}</span>
        {row(E['fab'][0], E['fab'][1], ic="escudo")}
        {row(E['op'][0], E['op'][1], ic="caja")}
      </article>
      <article class="k3 core">{FLUTE_CORE}<span class="kst">{E['st'][1]}</span><div class="cin">
        <div class="chd">{LOGO}<small>{E['core']}</small></div>
        <p class="cstate">{E['state']}</p>
        <a class="clink" href="#{ids[2]}">{E['to_proc']} <span aria-hidden="true">↓</span></a>
        <span class="where"><i></i>{E['where']}</span>
      </div></article>
      <article class="k3"><span class="kst">{E['st'][2]}</span>
        {row(E['user'][0], E['user'][1], ic="celular")}
        {row(E['brand'][0], E['brand'][1], ic="escudo")}
      </article>
    </div>
  </div>
  <span class="hint">{E['hint']}</span>
</div></section>
"""
    # --- Mapa ---
    msvg,(mx,my) = latam_map()
    SEC["MAP"] = f"""<section class="block map-s" id="{ids[5]}"><div class="wrap">
  <span class="kicker">{x['map_k']}</span>
  <h2>{x['map_h']}</h2>
  <p class="note">{x['map_hint']}</p>
  <div class="mapgrid cgrid">
    <figure class="mapfig rv">{msvg}<figcaption style="left:{mx:.1f}%;top:{my:.1f}%">Buenos Aires</figcaption></figure>
    <div class="cbox"><img class="cpin" src="{r}assets/ilus/pin.svg" alt="" aria-hidden="true"><div class="ctabs" role="tablist">{ctabs}</div>{cpanels}</div>
  </div>
</div></section>
"""
    # --- Hero B: editorial tipográfico ---
    SEC["HERO_B"] = f"""<section class="hero heroB" id="top"><div class="wrap">
  <span class="kicker">{x['hb_k']}</span>
  <h1 class="mega" aria-label="{t['who_lead']}"><span aria-hidden="true">{" ".join(f'<span class="w" style="--i:{i}">{w}</span>' for i,w in enumerate(t['who_lead'].split()))}</span></h1>
  <div class="hb-row">
    <p class="sub">{x['hb_note']}</p>
    <div class="ctas"><a class="btn btn-primary" href="#{ids[3]}">{t['cta1']} {ARROW}</a><a class="btn btn-ghost" href="#{ids[2]}">{t['cta2']}</a></div>
  </div>
  <dl class="facts">{ficha}</dl>
</div></section>
"""
    # --- Hero C: sala de operaciones ---
    msvg2,(mx2,my2) = latam_map("big")
    SEC["HERO_C"] = f"""<section class="hero heroC" id="top">
  <div class="mapbg" aria-hidden="true">{msvg2}</div>
  <div class="wrap">
    <div class="hc-l">
      <span class="kicker">{t['hero_kicker']}</span>
      <h1 aria-label="{h1_plain}"><span aria-hidden="true">{words}</span></h1>
      <p class="sub">{t['hero_sub']}</p>
      <div class="ctas"><a class="btn btn-primary" href="#{ids[3]}">{t['cta1']} {ARROW}</a><a class="btn btn-ghost" href="#{ids[2]}">{t['cta2']}</a></div>
    </div>
    <div class="hc-r">
      <div class="panel2"><small>{x['hc_status']}</small><div class="row"><span>{x['map_base']}</span><b>{x['map_city']}</b></div><div class="row"><span>{x['hc_ops']}</span><b class="okb">● {x['hc_ok']}</b></div></div>
    </div>
  </div>
  </section>
"""
    order = VARIANTS[VARIANT]["order"]
    return HEAD.replace('<body>', f'<body class="v-{VARIANT}">',1) + "".join(SEC[x] for x in order) + SEC["FOOT"]

(ROOT / "index.html").write_text(page("es"), encoding="utf-8")
(ROOT / "en" / "index.html").write_text(page("en"), encoding="utf-8")
(ROOT / "zh").mkdir(exist_ok=True)
(ROOT / "zh" / "index.html").write_text(page("zh"), encoding="utf-8")
print("ok")
