"""Generate the self-contained profile illustrations with Python 3."""
from pathlib import Path
from math import sin, pi, tanh

assets = Path(__file__).resolve().parents[1] / 'assets/profile'
mint, gold, white = '#55f2cd', '#ffc378', '#f3f8ff'


def label(x, y, text, size, color=white, weight=400, mono=False):
    font = 'Consolas, monospace' if mono else 'Arial, sans-serif'
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}">{text}</text>'


def line(d, color, width=2, speed=0):
    base = f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round"/>'
    if speed:
        base += f'<path class="pulse" d="{d}" fill="none" stroke="{mint}" stroke-width="{width+1}" stroke-dasharray="15 385" stroke-linecap="round" style="animation-duration:{speed}s"/>'
    return base


def dot(x, y, r=4, color=mint):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#102533" stroke="{color}" stroke-width="2"/>'


def save(name, width, height, title, body):
    (assets / (name+'.svg')).write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
<title>{title}</title>
<style>
.pulse{{animation:flow 4s linear infinite}}
@keyframes flow{{to{{stroke-dashoffset:-400}}}}
@media(prefers-reduced-motion:reduce){{.pulse{{animation:none}}}}
</style>
<defs>
<linearGradient id="fade"><stop offset="47%" stop-color="black"/><stop offset="55%" stop-color="white"/></linearGradient>
<mask id="right" maskUnits="userSpaceOnUse" x="0" y="0" width="1000" height="320"><rect width="1000" height="320" fill="url(#fade)"/></mask>
<radialGradient id="bg" cx="76%" cy="46%" r="65%"><stop stop-color="#103844"/><stop offset="1" stop-color="#0b1423"/></radialGradient>
<linearGradient id="chip" x2="1" y2="1"><stop stop-color="#355766"/><stop offset=".55" stop-color="#182c40"/><stop offset="1" stop-color="#101a2b"/></linearGradient>
<pattern id="grid" width="25" height="25" patternUnits="userSpaceOnUse"><path d="M25 0H0V25" fill="none" stroke="#87ddea" opacity=".13"/><circle r="1.4" fill="#89e8eb" opacity=".24"/></pattern>
<clipPath id="edge"><rect width="100%" height="100%" rx="18"/></clipPath>
</defs>
<g clip-path="url(#edge)"><rect width="100%" height="100%" fill="url(#bg)"/><rect width="100%" height="100%" fill="url(#grid)"/>
{body}</g></svg>""", encoding='utf8')


def processor():
    parts = ['<g transform="translate(748 158) scale(1 .64) rotate(-45)">']
    for angle in range(0, 360, 90):
        parts.append(f'<g transform="rotate({angle})">')
        for i in range(-5, 6):
            y = i*13
            end = 145 + (i*43+angle)%96
            bend = 45 if i > 0 else -45
            if abs(i) in (2, 4) or i == 0:
                parts.append(line(f'M90 {y}H{end}', '#3e999c', 2))
                parts.append(dot(end, y, 5, gold if i==0 else mint))
            else:
                parts.append(line(f'M90 {y}H{120+abs(i)*9}l65 {bend*65/45:.0f}h230', '#29898b', 2.4, 3+abs(i)*.5 if i in (-3,1,5) else 0))
            parts.append(f'<rect x="76" y="{y-4}" width="33" height="8" fill="{gold}" rx="2"/>')
        parts.append('</g>')
    parts.append('<rect x="-89" y="-83" width="172" height="172" rx="13" fill="#070f1b" stroke="#66899a" stroke-width="2"/><rect x="-82" y="-90" width="172" height="172" rx="12" fill="url(#chip)" stroke="#8ac5cc" stroke-width="2"/><rect x="-68" y="-76" width="144" height="144" rx="8" fill="none" stroke="#547381"/>')
    parts.extend([dot(-54,-61,4,gold),label(-38,10,'TG',55,white,700),label(-35,39,'TAD12E',19,mint,400,True),'</g>'])
    return '<g mask="url(#right)">' + ''.join(parts) + '</g>'


def banner(compact):
    body = '' if compact else processor()
    body += dot(44,48,5,mint) + label(61,54,'ADDIS ABABA  /  ETHIOPIA',17,mint,400,True)
    body += label(36,127,'Tadiwos Getahun',54,white,700)
    body += label(39,175,'Software developer',28,white,600)
    body += label(39,212,'Electrical &amp; communications engineering',22,'#bdd0e4')
    wave = 'M39 270h38' + ''.join(f'L{77+i} {270-18*sin(i*pi/23):.1f}' for i in range(139)) + 'h46l15 -15h70v29h55v-29h55'
    body += line(wave, '#429eab',2,5) + dot(457,255,4,gold)
    save('signal-mobile' if compact else 'signal',510 if compact else 1000,320,'Tadiwos Getahun — Software and electrical engineering',body)


def project(sim):
    body = ''
    if sim:
        body += line('M42 136H430M237 62V210','#638290',1)
        for sign, color in [(1,mint),(-1,gold)]:
            body += line('M'+' '.join(f'{x+237} {136-56*tanh((x+sign*45)/46)-.08*x:.1f}' for x in range(-175,176,2)),color,3)
        body += label(418,157,'H',15) + label(217,74,'B',15)
    else:
        for j in range(7):
            y = 74+j*20
            dy = (3-j)*4
            body += line(f'M64 {y}H{108+j*12}l32 {dy}H215', '#44999b',3,4 if j==2 else 0)
            body += dot(64,y,5,gold)
            body += line(f'M255 {y+dy}H{300+j*10}l32 {-dy}H406','#44999b',3,3 if j==4 else 0)
            body += dot(406,y,5,gold)
        body += '<rect x="190" y="72" width="90" height="126" rx="5" fill="#102335" stroke="#81c7c4"/>'
        for x in (184,272):
            for y in range(82,190,16):
                body += f'<rect x="{x}" y="{y}" width="14" height="8" fill="{gold}"/>'
        body += label(217,143,'U1',28,white,700,True)
    save('magnetics-mobile' if sim else 'board-mobile',470,210,'Magnetic hysteresis' if sim else 'PCB assistant',f'<g transform="translate(0 -30)">{body}</g>')
    body += label(27,40,'01   /   PCB AUTOMATION' if not sim else '02   /   SIMULATION',16,mint,400,True)
    body += label(26,259,'Magnetic hysteresis' if sim else 'KiCad PCB assistant',31,white,700)
    body += label(27,294,'Open 3D simulator ↗' if sim else 'Explore Python plugin ↗',20,mint)
    save('magnetics' if sim else 'board',470,323,'Hysteresis simulation' if sim else 'KiCad assistant',body)


for option in (False, True):
    banner(option)
    project(option)
