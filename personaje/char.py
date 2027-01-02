# Personaje "Chalo" - genera SVG por partes
def defs():
    return '''<defs>
<radialGradient id="skin" cx="40%" cy="35%" r="75%"><stop offset="0" stop-color="#f6c39b"/><stop offset=".6" stop-color="#e49d70"/><stop offset="1" stop-color="#c97b4f"/></radialGradient>
<radialGradient id="skin2" cx="40%" cy="30%" r="80%"><stop offset="0" stop-color="#f2b88f"/><stop offset="1" stop-color="#c47649"/></radialGradient>
<linearGradient id="cap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f7a57"/><stop offset="1" stop-color="#143d2e"/></linearGradient>
<linearGradient id="visor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1e5a40"/><stop offset="1" stop-color="#0f2e22"/></linearGradient>
<linearGradient id="shirt" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2e7d5b"/><stop offset="1" stop-color="#15402f"/></linearGradient>
<linearGradient id="jean" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3b5a86"/><stop offset=".5" stop-color="#4d6fa0"/><stop offset="1" stop-color="#2f4a70"/></linearGradient>
<linearGradient id="shoe" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d9dde0"/></linearGradient>
<radialGradient id="org" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="#ffb066"/><stop offset="1" stop-color="#e0731a"/></radialGradient>
<linearGradient id="hair" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a3123"/><stop offset="1" stop-color="#2a1a12"/></linearGradient>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#000" flood-opacity=".25"/></filter>
</defs>'''

def mouth(kind):
    if kind=='closed':  # sonrisa cerrada
        return '<path d="M-38 92 Q0 122 38 92" fill="none" stroke="#6b2d1c" stroke-width="9" stroke-linecap="round"/>'
    if kind=='half':
        return '<path d="M-36 88 Q0 92 36 88 Q30 124 0 126 Q-30 124 -36 88Z" fill="#6b2118"/><path d="M-22 112 Q0 104 22 112 Q12 124 0 124 Q-12 124 -22 112Z" fill="#e0675a"/><path d="M-30 89 Q0 93 30 89 L28 98 Q0 101 -28 98Z" fill="#fff"/>'
    if kind=='open':
        return '<path d="M-40 84 Q0 90 40 84 Q36 146 0 148 Q-36 146 -40 84Z" fill="#6b2118"/><path d="M-26 130 Q0 116 26 130 Q14 146 0 146 Q-14 146 -26 130Z" fill="#e0675a"/><path d="M-34 86 Q0 91 34 86 L32 97 Q0 101 -32 97Z" fill="#fff"/>'
    if kind=='wow':
        return '<ellipse cx="0" cy="110" rx="20" ry="26" fill="#6b2118"/><ellipse cx="0" cy="124" rx="12" ry="9" fill="#e0675a"/>'

def eyes(kind):
    if kind=='closed':
        e=''.join(f'<path d="M{x-24} 18 Q{x} 34 {x+24} 18" fill="none" stroke="#2a1a12" stroke-width="8" stroke-linecap="round"/>' for x in (-52,52))
        return e
    s=''
    for x in (-52,52):
        s+=f'<ellipse cx="{x}" cy="14" rx="27" ry="31" fill="#fff"/><ellipse cx="{x+4}" cy="18" rx="15" ry="17" fill="#3b2416"/><circle cx="{x+4}" cy="18" r="8" fill="#111"/><circle cx="{x+10}" cy="10" r="6" fill="#fff"/><circle cx="{x-2}" cy="26" r="2.6" fill="#fff" opacity=".8"/>'
    return s

def brows(kind):
    if kind=='up':
        return '<path d="M-80 -34 Q-52 -52 -24 -38" fill="none" stroke="#2a1a12" stroke-width="12" stroke-linecap="round"/><path d="M24 -38 Q52 -52 80 -34" fill="none" stroke="#2a1a12" stroke-width="12" stroke-linecap="round"/>'
    return '<path d="M-80 -24 Q-52 -38 -24 -28" fill="none" stroke="#2a1a12" stroke-width="12" stroke-linecap="round"/><path d="M24 -28 Q52 -38 80 -24" fill="none" stroke="#2a1a12" stroke-width="12" stroke-linecap="round"/>'

def head(m='closed',e='open',b='normal'):
    return f'''<g>
<ellipse cx="-118" cy="30" rx="24" ry="32" fill="url(#skin2)"/><ellipse cx="118" cy="30" rx="24" ry="32" fill="url(#skin2)"/>
<ellipse cx="-118" cy="30" rx="11" ry="17" fill="#c47649" opacity=".5"/><ellipse cx="118" cy="30" rx="11" ry="17" fill="#c47649" opacity=".5"/>
<rect x="-120" y="-110" width="240" height="270" rx="110" fill="url(#skin)"/>
<path d="M-112 -40 Q-118 -120 0 -124 Q118 -120 112 -40 Q100 -70 60 -76 Q0 -84 -60 -76 Q-100 -70 -112 -40Z" fill="url(#hair)"/>
<path d="M-116 -46 L-116 10 Q-106 -20 -100 -40Z" fill="url(#hair)"/><path d="M116 -46 L116 10 Q106 -20 100 -40Z" fill="url(#hair)"/>
<!-- gorra -->
<path d="M-124 -58 Q-126 -160 0 -164 Q126 -160 124 -58 Q0 -86 -124 -58Z" fill="url(#cap)"/>
<path d="M-128 -60 Q0 -92 128 -60 Q150 -54 162 -44 Q40 -76 -130 -50Z" fill="url(#visor)"/>
<circle cx="0" cy="-116" r="26" fill="url(#org)"/><text x="0" y="-106" text-anchor="middle" font-family="Anton,Impact,sans-serif" font-size="28" fill="#1a1a1a">CA</text>
<circle cx="0" cy="-163" r="8" fill="#143d2e"/>
<path d="M-70 -150 Q-40 -160 -20 -158" fill="none" stroke="#fff" stroke-width="6" opacity=".18" stroke-linecap="round"/>
<!-- mejillas -->
<ellipse cx="-78" cy="66" rx="20" ry="12" fill="#f06b5a" opacity=".35"/><ellipse cx="78" cy="66" rx="20" ry="12" fill="#f06b5a" opacity=".35"/>
{brows(b)}{eyes(e)}
<ellipse cx="0" cy="58" rx="19" ry="15" fill="#d7895c"/><ellipse cx="-5" cy="53" rx="7" ry="5" fill="#f6c39b" opacity=".7"/>
{mouth(m)}
<ellipse cx="-50" cy="-60" rx="40" ry="14" fill="#fff" opacity=".0"/>
</g>'''

def body(pose='normal'):
    # brazos segun pose
    la='<path d="M-92 236 Q-140 300 -128 360" fill="none" stroke="url(#shirt)" stroke-width="46" stroke-linecap="round"/><circle cx="-128" cy="368" r="26" fill="url(#skin)"/>'
    ra='<path d="M92 236 Q140 300 128 360" fill="none" stroke="url(#shirt)" stroke-width="46" stroke-linecap="round"/><circle cx="128" cy="368" r="26" fill="url(#skin)"/>'
    if pose=='wave':
        ra='<path d="M92 230 Q170 200 180 120" fill="none" stroke="url(#shirt)" stroke-width="46" stroke-linecap="round"/><g transform="translate(184 96)"><circle r="28" fill="url(#skin)"/><rect x="-24" y="-52" width="12" height="32" rx="6" fill="url(#skin)"/><rect x="-9" y="-58" width="12" height="36" rx="6" fill="url(#skin)"/><rect x="6" y="-54" width="12" height="34" rx="6" fill="url(#skin)"/><rect x="18" y="-40" width="11" height="26" rx="6" fill="url(#skin)"/></g>'
    if pose=='point':
        ra='<path d="M92 232 Q170 240 220 200" fill="none" stroke="url(#shirt)" stroke-width="46" stroke-linecap="round"/><g transform="translate(232 192) rotate(-30)"><circle r="26" fill="url(#skin)"/><rect x="10" y="-9" width="46" height="18" rx="9" fill="url(#skin)"/></g>'
    if pose=='happy':
        la='<path d="M-92 232 Q-170 210 -176 130" fill="none" stroke="url(#shirt)" stroke-width="46" stroke-linecap="round"/><circle cx="-176" cy="116" r="28" fill="url(#skin)"/>'
        ra='<path d="M92 232 Q170 210 176 130" fill="none" stroke="url(#shirt)" stroke-width="46" stroke-linecap="round"/><circle cx="176" cy="116" r="28" fill="url(#skin)"/>'
    return f'''<g>
<ellipse cx="0" cy="560" rx="150" ry="22" fill="#000" opacity=".22"/>
<!-- piernas -->
<rect x="-66" y="390" width="58" height="140" rx="22" fill="url(#jean)"/><rect x="8" y="390" width="58" height="140" rx="22" fill="url(#jean)"/>
<!-- zapatos -->
<path d="M-84 520 Q-84 500 -60 500 L-10 500 Q6 500 6 520 L6 548 L-96 548 Q-98 530 -84 520Z" fill="url(#shoe)"/><rect x="-98" y="538" width="106" height="14" rx="7" fill="#F28C28"/>
<path d="M84 520 Q84 500 60 500 L10 500 Q-6 500 -6 520 L-6 548 L96 548 Q98 530 84 520Z" fill="url(#shoe)"/><rect x="-8" y="538" width="106" height="14" rx="7" fill="#F28C28"/>
{la}{ra}
<!-- torso -->
<path d="M-100 228 Q-104 200 -60 192 L60 192 Q104 200 100 228 L96 410 Q0 424 -96 410Z" fill="url(#shirt)"/>
<path d="M-36 192 L0 236 L36 192Z" fill="#0f2e22"/><path d="M-36 192 L0 226 L-6 246 L-42 204Z" fill="#fff" opacity=".9"/><path d="M36 192 L0 226 L6 246 L42 204Z" fill="#fff" opacity=".9"/>
<circle cx="0" cy="262" r="5" fill="#fff" opacity=".8"/><circle cx="0" cy="288" r="5" fill="#fff" opacity=".8"/>
<circle cx="52" cy="290" r="26" fill="url(#org)"/><text x="52" y="300" text-anchor="middle" font-family="Anton,Impact,sans-serif" font-size="26" fill="#1a1a1a">CA</text>
<rect x="-96" y="396" width="192" height="20" rx="8" fill="#2a2a2a"/><rect x="-14" y="394" width="28" height="24" rx="4" fill="#c9a24a"/>
<path d="M-80 220 Q-70 212 -50 210" fill="none" stroke="#fff" stroke-width="8" opacity=".15" stroke-linecap="round"/>
</g>'''

def character(m='closed',e='open',b='normal',pose='normal',scale=1,tx=0,ty=0):
    return f'<g transform="translate({tx} {ty}) scale({scale})" filter="url(#sh)">{body(pose)}<g transform="translate(0 30)">{head(m,e,b)}</g></g>'
