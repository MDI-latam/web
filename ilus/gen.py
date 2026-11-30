# Ilustraciones 3D futuristas con degradado granulado (paleta MDI) -> assets/ilus/*.svg
import pathlib, sys
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "assets" / "ilus"; OUT.mkdir(parents=True, exist_ok=True)

# Paleta MDI
L0 = "#F5F5F9"; L1 = "#D5D4ED"; L2 = "#A9A8DA"; L3 = "#8382BE"; L4 = "#4D4B8B"; L5 = "#2A2950"; L6 = "#13131C"
ACC = "#B9F3E4"  # brillo frío para lo "futurista"

DEFS = f'''<defs>
 <filter id="grain" x="-10%" y="-10%" width="120%" height="120%">
  <feTurbulence type="fractalNoise" baseFrequency="1.35" numOctaves="2" seed="7" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 9 -4.2" result="dots"/>
  <feComposite in="SourceGraphic" in2="dots" operator="in"/>
 </filter>
 <filter id="grainS" x="-10%" y="-10%" width="120%" height="120%">
  <feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 7 -3.1" result="dots"/>
  <feComposite in="SourceGraphic" in2="dots" operator="in"/>
 </filter>
 <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9"/></filter>
 <linearGradient id="face" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{L1}"/><stop offset=".45" stop-color="{L3}"/><stop offset="1" stop-color="{L4}"/></linearGradient>
 <linearGradient id="side" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{L4}"/><stop offset="1" stop-color="{L5}"/></linearGradient>
 <linearGradient id="screen" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1d1c33"/><stop offset=".6" stop-color="{L5}"/><stop offset="1" stop-color="{L4}"/></linearGradient>
 <linearGradient id="glow" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ACC}"/><stop offset="1" stop-color="{L2}"/></linearGradient>
 <radialGradient id="shade" cx=".78" cy=".85" r=".9"><stop offset="0" stop-color="{L6}" stop-opacity="1"/><stop offset=".7" stop-color="{L6}" stop-opacity=".25"/><stop offset="1" stop-color="{L6}" stop-opacity="0"/></radialGradient>
 <radialGradient id="hi" cx=".25" cy=".18" r=".55"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
 <radialGradient id="orb" cx=".35" cy=".3" r=".75"><stop offset="0" stop-color="{L0}"/><stop offset=".35" stop-color="{L2}"/><stop offset=".75" stop-color="{L4}"/><stop offset="1" stop-color="{L5}"/></radialGradient>
</defs>'''

def solid(shape, fill="url(#face)", grain=True, hi=True):
    """Volumen: color base + sombra granulada + brillo granulado, recortados por la forma."""
    out = f'<g>{shape.format(f=fill)}'
    if grain:
        out += f'<g filter="url(#grain)">{shape.format(f="url(#shade)")}</g>'
    if hi:
        out += f'<g filter="url(#grainS)" opacity=".85">{shape.format(f="url(#hi)")}</g>'
    return out + '</g>'

def svg(body, vb="0 0 240 240"):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{DEFS}<ellipse cx="120" cy="214" rx="78" ry="12" fill="{L6}" opacity=".55" filter="url(#soft)"/>{body}</svg>'

ILUS = {}

# 1 · Celular flotante (recepción / hero)
ILUS["celular"] = svg(
    solid('<rect x="76" y="30" width="96" height="176" rx="20" fill="{f}"/>', "url(#side)", hi=False) +
    solid('<rect x="66" y="22" width="96" height="176" rx="20" fill="{f}"/>') +
    '<rect x="74" y="34" width="80" height="152" rx="13" fill="url(#screen)"/>' +
    f'<path d="M86 120l16 16 34-40" fill="none" stroke="{ACC}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' +
    f'<rect x="102" y="40" width="24" height="5" rx="2.5" fill="{L6}" opacity=".8"/>' +
    f'<g filter="url(#grainS)"><rect x="74" y="34" width="80" height="152" rx="13" fill="url(#hi)" opacity=".5"/></g>')

# 2 · Chip / placa (reparación)
pins = "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{L2}"/>' for x, y, w, h in
               [(70+i*22, 38, 8, 20) for i in range(5)] + [(70+i*22, 182, 8, 20) for i in range(5)] +
               [(38, 70+i*22, 20, 8) for i in range(5)] + [(182, 70+i*22, 20, 8) for i in range(5)])
ILUS["chip"] = svg(pins +
    solid('<rect x="58" y="64" width="128" height="128" rx="18" fill="{f}"/>', "url(#side)", hi=False) +
    solid('<rect x="52" y="54" width="128" height="128" rx="18" fill="{f}"/>') +
    '<rect x="82" y="84" width="68" height="68" rx="10" fill="url(#screen)"/>' +
    f'<path d="M98 118h12l6-14 8 28 6-14h12" fill="none" stroke="{ACC}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>')

# 3 · Escudo (control de calidad / garantía)
SH = '<path d="M120 26l70 26v52c0 46-31 78-70 96-39-18-70-50-70-96V52z" fill="{f}"/>'
SH2 = '<path d="M128 34l70 26v52c0 46-31 78-70 96-39-18-70-50-70-96V60z" fill="{f}"/>'
ILUS["escudo"] = svg(solid(SH2, "url(#side)", hi=False) + solid(SH) +
    f'<path d="M90 110l22 22 40-46" fill="none" stroke="{L0}" stroke-width="11" stroke-linecap="round" stroke-linejoin="round"/>' +
    f'<path d="M90 110l22 22 40-46" fill="none" stroke="{ACC}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" opacity=".9"/>')

# 4 · Lupa (diagnóstico)
ILUS["lupa"] = svg(
    solid('<path d="M146 140l22-22 52 52a15.5 15.5 0 0 1-22 22z" fill="{f}"/>', "url(#side)") +
    solid('<path d="M98 26a72 72 0 1 1 0 144a72 72 0 1 1 0-144zm0 24a48 48 0 1 0 0 96a48 48 0 1 0 0-96z" fill="{f}" fill-rule="evenodd"/>') +
    '<circle cx="98" cy="98" r="48" fill="url(#screen)" opacity=".85"/>' +
    f'<path d="M70 104h12l7-18 10 34 8-20 6 6h14" fill="none" stroke="{ACC}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>' +
    f'<g filter="url(#grainS)"><circle cx="86" cy="82" r="30" fill="url(#hi)" opacity=".55"/></g>')

# 5 · Caja isométrica (recepción y registro)
ILUS["caja"] = svg(
    solid('<path d="M120 34l78 38-78 38-78-38z" fill="{f}"/>', "url(#face)") +
    solid('<path d="M42 72l78 38v96l-78-38z" fill="{f}"/>', f"{L3}", hi=False) +
    solid('<path d="M198 72l-78 38v96l78-38z" fill="{f}"/>', "url(#side)", hi=False) +
    f'<path d="M81 53l78 38v22" fill="none" stroke="{L1}" stroke-width="10" opacity=".55"/>' +
    f'<g transform="translate(140 132) skewY(-26)"><rect width="40" height="26" rx="3" fill="{L0}"/>' +
    "".join(f'<rect x="{6+i*5}" y="5" width="{2 if i%2 else 3}" height="16" fill="{L5}"/>' for i in range(6)) + '</g>')

# 6 · Pin de ubicación (Argentina y Chile)
PIN = '<path d="M120 22c-40 0-70 30-70 68 0 52 70 118 70 118s70-66 70-118c0-38-30-68-70-68z" fill="{f}"/>'
ILUS["pin"] = svg(solid('<path d="M128 28c-40 0-70 30-70 68 0 52 70 118 70 118s70-66 70-118c0-38-30-68-70-68z" fill="{f}"/>', "url(#side)", hi=False) +
    solid(PIN) + '<circle cx="120" cy="90" r="28" fill="url(#screen)"/>' + f'<circle cx="120" cy="90" r="10" fill="{ACC}"/>')

# 7 · Engranaje (proceso / método)
import math
pts = []
for i in range(16):
    a = i*math.pi/8; r = 84 if i % 2 == 0 else 66
    for da in (-0.17, 0.17):
        pts.append((120+r*math.cos(a+da), 120+r*math.sin(a+da)))
G = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z M120 86a34 34 0 1 0 0.01 0Z"
ILUS["engranaje"] = svg(solid(f'<path transform="translate(8 8)" d="{G}" fill="{{f}}" fill-rule="evenodd"/>', "url(#side)", hi=False) +
    solid(f'<path d="{G}" fill="{{f}}" fill-rule="evenodd"/>'))

# 8 · Batería (circularidad: equipos que siguen funcionando)
ILUS["bateria"] = svg(
    solid('<rect x="70" y="52" width="108" height="156" rx="20" fill="{f}"/>', "url(#side)", hi=False) +
    solid('<rect x="62" y="44" width="108" height="156" rx="20" fill="{f}"/>') +
    solid('<rect x="96" y="28" width="40" height="20" rx="6" fill="{f}"/>', "url(#side)", hi=False) +
    '<rect x="76" y="62" width="80" height="124" rx="10" fill="url(#screen)"/>' +
    f'<rect x="84" y="120" width="64" height="58" rx="6" fill="url(#glow)"/>' +
    f'<path d="M122 76l-20 36h18l-8 30 26-42h-18z" fill="{L0}"/>')

# 9 · Esfera (decoración)
ILUS["orbe"] = svg(solid('<circle cx="120" cy="116" r="86" fill="{f}"/>', "url(#orb)") +
    f'<ellipse cx="120" cy="116" rx="120" ry="26" fill="none" stroke="{L2}" stroke-width="5" opacity=".7" transform="rotate(-18 120 116)"/>')

for k, v in ILUS.items():
    (OUT / f"{k}.svg").write_text(v, encoding="utf-8")
print(len(ILUS), "ok")
