import os
OUT='/tmp/scenes'
HEAD='''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{font-family:SG;src:url(fonts/sg.woff2)}@font-face{font-family:IN;src:url(fonts/inter.woff2)}
html,body{margin:0;width:1600px;height:1000px;overflow:hidden;background:#000}svg{display:block}
</style></head><body><svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1000" viewBox="0 0 1600 1000">
<defs>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .09 0"/></filter>
<filter id="blur8"><feGaussianBlur stdDeviation="8"/></filter>
<filter id="blur20"><feGaussianBlur stdDeviation="20"/></filter>
<filter id="blur40" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
<filter id="glowW" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="0" stdDeviation="6" flood-color="#fff" flood-opacity=".8"/><feDropShadow dx="0" dy="0" stdDeviation="22" flood-color="#fff" flood-opacity=".35"/></filter>
<radialGradient id="vig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".45"/></radialGradient>
</defs>
'''
TAIL='''<rect width="1600" height="1000" filter="url(#grain)"/><rect width="1600" height="1000" fill="url(#vig)"/></svg></body></html>'''
L='logo/'
CW,CB='richie-r-logo-compact-dark.svg','richie-r-logo-compact-light.svg'
FW,FB='richie-r-logo-dark.svg','richie-r-logo-light.svg'
MW,MB='richie-r-monogram-dark.svg','richie-r-monogram-light.svg'
PW,PWW='B-pillar-mark_dark.svg','B-pillar-wordmark_dark.svg'
P=989.2/2855.2
MWW='C-monogram_white.svg'
def img(f,x,y,w,ratio,extra=''):
    return f'<image href="{L}{f}" x="{x}" y="{y}" width="{w}" height="{w/ratio:.1f}" {extra}/>'
C=2.801; F=2.428; M=1.333

scenes={}

# 1 WALL MURAL
s='''
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9c3d6"/><stop offset="1" stop-color="#f1dcc0"/></linearGradient>
<linearGradient id="wall" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e4ddd2"/><stop offset="1" stop-color="#c9c1b5"/></linearGradient>
<linearGradient id="ground" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9a948c"/><stop offset="1" stop-color="#6b665f"/></linearGradient>
<linearGradient id="sun" x1="0" y1="0" x2="1" y2=".4"><stop offset="0" stop-color="#fff3dd" stop-opacity=".45"/><stop offset=".6" stop-color="#fff3dd" stop-opacity="0"/></linearGradient>
<linearGradient id="muralRed" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff3b42"/><stop offset="1" stop-color="#a5121a"/></linearGradient>
<filter id="wallTex"><feTurbulence type="fractalNoise" baseFrequency=".012 .05" numOctaves="4" seed="8"/><feColorMatrix values="0 0 0 0 .35  0 0 0 0 .32  0 0 0 0 .3  0 0 0 .22 0"/></filter>
<rect width="1600" height="1000" fill="url(#sky)"/>
<rect x="0" y="70" width="1600" height="760" fill="url(#wall)"/>
<rect x="0" y="60" width="1600" height="16" fill="#bdb5a8"/>
<g stroke="#b7aea1" stroke-width="2" opacity=".6"><line x1="0" y1="330" x2="1600" y2="330"/><line x1="0" y1="590" x2="1600" y2="590"/><line x1="400" y1="76" x2="400" y2="830"/><line x1="800" y1="76" x2="800" y2="830"/><line x1="1200" y1="76" x2="1200" y2="830"/></g>
<!-- mural -->
<g>
<rect x="110" y="130" width="1380" height="640" fill="#141416" rx="4"/>
<rect x="110" y="610" width="1380" height="160" fill="url(#muralRed)"/><polygon points="1180,130 1490,130 1490,330" fill="url(#muralRed)" opacity=".9"/>
<g fill="#c1141c"><rect x="300" y="760" width="14" height="40" rx="7"/><rect x="520" y="760" width="12" height="56" rx="6"/><rect x="980" y="760" width="14" height="34" rx="7"/><rect x="1240" y="760" width="12" height="48" rx="6"/></g>

''' + img(CW,330,170,940,C) + '''
<text x="800" y="690" text-anchor="middle" font-family="SG" font-weight="700" font-size="38" letter-spacing="4" fill="#fff">YOUR BRAND. OUR CREATIVITY. <tspan fill="#141416">GREATER VISIBILITY.</tspan></text>
<text x="800" y="740" text-anchor="middle" font-family="SG" font-weight="500" font-size="22" letter-spacing="10" fill="#fff" opacity=".9">BRANDING · SIGNAGE · PRINTING — PIETERMARITZBURG</text>
</g>
<rect x="0" y="70" width="1600" height="760" filter="url(#wallTex)"/>
<rect x="0" y="830" width="1600" height="170" fill="url(#ground)"/>
<rect x="0" y="826" width="1600" height="10" fill="#5e5952"/>
<g stroke="#5e5952" stroke-width="2" opacity=".5"><line x1="200" y1="836" x2="120" y2="1000"/><line x1="600" y1="836" x2="560" y2="1000"/><line x1="1000" y1="836" x2="1040" y2="1000"/><line x1="1400" y1="836" x2="1480" y2="1000"/></g>
<!-- ladder -->
<ellipse cx="1500" cy="940" rx="150" ry="16" fill="#000" opacity=".25" filter="url(#blur8)"/>
<g transform="translate(210 0)"><g stroke="#7a7f86" stroke-width="12" stroke-linecap="round"><line x1="1230" y1="940" x2="1300" y2="470"/><line x1="1380" y1="940" x2="1310" y2="470"/></g><g stroke="#8f949b" stroke-width="8"><line x1="1245" y1="840" x2="1365" y2="840"/><line x1="1260" y1="740" x2="1350" y2="740"/><line x1="1275" y1="640" x2="1335" y2="640"/><line x1="1290" y1="540" x2="1320" y2="540"/></g></g>
<!-- paint buckets -->
<g transform="translate(1040 860)"><ellipse cx="0" cy="80" rx="70" ry="12" fill="#000" opacity=".25" filter="url(#blur8)"/><path d="M-55 0 L-48 78 Q0 92 48 78 L55 0 Z" fill="#e9e9ea"/><ellipse cx="0" cy="0" rx="55" ry="13" fill="#D71920"/><path d="M-55 6 Q-50 40 -40 30" stroke="#D71920" stroke-width="8" fill="none"/>''' + img(MB,-30,25,60,M) + '''</g>
<g transform="translate(1160 885)"><path d="M-38 0 L-34 54 Q0 64 34 54 L38 0 Z" fill="#1a1a1c"/><ellipse cx="0" cy="0" rx="38" ry="9" fill="#f2f2f2"/></g>
<rect width="1600" height="1000" fill="url(#sun)"/>
'''
scenes['portfolio-wall-mural']=s

# 2 VEHICLE
s='''
<radialGradient id="studio" cx=".5" cy=".38" r=".8"><stop offset="0" stop-color="#2b2b30"/><stop offset="1" stop-color="#09090a"/></radialGradient>
<linearGradient id="floor" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c1c20"/><stop offset="1" stop-color="#0b0b0c"/></linearGradient>
<linearGradient id="body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset=".7" stop-color="#eceef1"/><stop offset="1" stop-color="#c9cdd3"/></linearGradient>
<linearGradient id="glass" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a4558"/><stop offset=".5" stop-color="#151a24"/><stop offset="1" stop-color="#232a38"/></linearGradient>
<linearGradient id="swoosh" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#a5121a"/><stop offset=".5" stop-color="#D71920"/><stop offset="1" stop-color="#ff3b42"/></linearGradient>
<radialGradient id="rim" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#e5e7ea"/><stop offset="1" stop-color="#6b7078"/></radialGradient>
<clipPath id="vanclip"><path id="vanpath" d="M1390 735 L1390 262 Q1390 222 1350 222 L600 222 Q560 222 535 248 L390 392 Q372 410 345 418 L270 440 Q238 450 236 485 L232 700 Q232 735 265 735 Z"/></clipPath>
<rect width="1600" height="1000" fill="url(#studio)"/>
<rect y="800" width="1600" height="200" fill="url(#floor)"/>
<ellipse cx="800" cy="210" rx="700" ry="60" fill="#fff" opacity=".05" filter="url(#blur40)"/>
<ellipse cx="810" cy="840" rx="640" ry="36" fill="#000" opacity=".8" filter="url(#blur20)"/>
<ellipse cx="800" cy="880" rx="520" ry="40" fill="#D71920" opacity=".12" filter="url(#blur40)"/>
<g>
<use href="#vanpath" fill="url(#body)"/>
<g clip-path="url(#vanclip)">
<path d="M232 640 C520 640 900 600 1390 500 L1390 760 L232 760 Z" fill="url(#swoosh)"/>
<path d="M232 618 C520 618 900 578 1390 478" stroke="#141416" stroke-width="10" fill="none"/>
<rect x="232" y="222" width="1160" height="14" fill="#fff" opacity=".7"/>
</g>
<!-- windows -->
<path d="M425 388 L560 255 Q570 246 585 246 L755 246 L755 388 Z" fill="url(#glass)"/>
<rect x="790" y="246" width="265" height="142" rx="10" fill="url(#glass)"/>
<rect x="1090" y="246" width="255" height="142" rx="10" fill="url(#glass)"/>
<path d="M440 380 L560 262 L600 262 L480 380 Z" fill="#fff" opacity=".12"/>
<path d="M820 380 L900 254 L930 254 L850 380 Z" fill="#fff" opacity=".1"/>
<!-- door lines -->
<g stroke="#a9aeb5" stroke-width="2.5" fill="none"><path d="M772 236 L772 735"/><path d="M1070 236 L1070 735"/><path d="M420 400 L410 735"/></g>
<rect x="735" y="440" width="26" height="8" rx="4" fill="#9aa0a7"/><rect x="1045" y="440" width="18" height="8" rx="4" fill="#9aa0a7"/>
<!-- mirror, lights -->
<path d="M520 300 L470 300 Q455 300 455 315 L455 345 Q455 355 470 355 L500 355 Z" fill="#141416"/>
<path d="M238 470 L300 452 L300 500 L236 512 Z" fill="#fff6d8"/><path d="M238 470 L300 452 L300 500 L236 512 Z" fill="#fff" filter="url(#blur8)" opacity=".6"/>
<rect x="1376" y="290" width="16" height="140" rx="6" fill="#D71920"/>
<rect x="232" y="690" width="120" height="45" rx="10" fill="#1a1a1c"/>
<rect x="1310" y="690" width="82" height="45" rx="10" fill="#1a1a1c"/>
''' + img(CB,800,402,440,C) + '''
<text x="921" y="716" text-anchor="middle" font-family="SG" font-weight="700" font-size="34" fill="#fff">073 156 0260</text>

''' + img(MWW,1270,555,96,M) + '''
<!-- wheels -->
<g><circle cx="430" cy="760" r="96" fill="#0b0b0c"/><circle cx="1185" cy="760" r="96" fill="#0b0b0c"/></g>
<g><circle cx="430" cy="760" r="80" fill="#151517"/><circle cx="430" cy="760" r="48" fill="url(#rim)"/><circle cx="430" cy="760" r="14" fill="#3a3d42"/>
<circle cx="1185" cy="760" r="80" fill="#151517"/><circle cx="1185" cy="760" r="48" fill="url(#rim)"/><circle cx="1185" cy="760" r="14" fill="#3a3d42"/></g>
<g stroke="#4b4f55" stroke-width="6"><line x1="430" y1="716" x2="430" y2="804"/><line x1="386" y1="760" x2="474" y2="760"/><line x1="1185" y1="716" x2="1185" y2="804"/><line x1="1141" y1="760" x2="1229" y2="760"/></g>
</g>
<text x="800" y="960" text-anchor="middle" font-family="SG" font-size="22" letter-spacing="8" fill="#fff" opacity=".35">FULL VEHICLE WRAP · DOOR DECALS · FLEET BRANDING</text>
'''
scenes['portfolio-vehicle-branding']=s

# 3 SHOPFRONT
s='''
<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#151a33"/><stop offset=".6" stop-color="#4a3050"/><stop offset="1" stop-color="#d98a5e"/></linearGradient>
<linearGradient id="facade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2b2f"/><stop offset="1" stop-color="#1b1b1e"/></linearGradient>
<linearGradient id="interior" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6d29b"/><stop offset=".55" stop-color="#b97a4c"/><stop offset="1" stop-color="#3d281d"/></linearGradient>
<linearGradient id="walk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3536"/><stop offset="1" stop-color="#1d1a1b"/></linearGradient>
<linearGradient id="refl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".18"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<rect width="1600" height="1000" fill="url(#dusk)"/>
<rect x="140" y="90" width="1320" height="790" fill="url(#facade)"/>
<g stroke="#38383d" stroke-width="2"><line x1="140" y1="390" x2="1460" y2="390"/></g>
<!-- fascia sign -->
<rect x="200" y="150" width="1200" height="210" rx="8" fill="#0a0a0b"/>
<ellipse cx="800" cy="255" rx="420" ry="110" fill="#fff" opacity=".08" filter="url(#blur40)"/>
''' + img(CW,560,170,480,C,'filter="url(#glowW)"') + '''
<rect x="200" y="352" width="1200" height="8" fill="#ff3b42"/><rect x="200" y="350" width="1200" height="14" fill="#ff3b42" filter="url(#blur8)" opacity=".8"/>
<!-- window -->
<rect x="200" y="420" width="800" height="420" fill="url(#interior)"/>
<g fill="#2a1d16" opacity=".55"><rect x="260" y="640" width="260" height="200"/><rect x="600" y="600" width="330" height="240"/><rect x="640" y="520" width="250" height="70" fill="#D71920" opacity=".7"/></g>
<rect x="200" y="420" width="800" height="420" fill="url(#refl)"/>
''' + img(PW,250,440,90,P) + '''
<rect x="200" y="740" width="800" height="54" fill="#fff" opacity=".82"/>
<text x="600" y="776" text-anchor="middle" font-family="SG" font-weight="600" font-size="24" letter-spacing="7" fill="#141416">MARKETING · PR · PRINTING · BRANDING</text>
<rect x="196" y="416" width="808" height="428" fill="none" stroke="#111" stroke-width="10"/>
<!-- door -->
<rect x="1060" y="420" width="340" height="420" fill="#111"/>
<rect x="1080" y="440" width="300" height="400" fill="url(#interior)"/>
<rect x="1080" y="440" width="300" height="400" fill="url(#refl)"/>
''' + img(CW,1130,480,200,C) + '''
<rect x="1110" y="600" width="12" height="120" rx="6" fill="#c9ccd1"/>
<text x="1230" y="800" text-anchor="middle" font-family="SG" font-weight="600" font-size="18" letter-spacing="4" fill="#fff">WALK IN · CALL 073 156 0260</text>
<!-- wall lamps -->
<g fill="#ffd9a0"><circle cx="170" cy="470" r="10"/><circle cx="1430" cy="470" r="10"/></g>
<g fill="#ffd9a0" opacity=".35" filter="url(#blur20)"><circle cx="170" cy="490" r="40"/><circle cx="1430" cy="490" r="40"/></g>
<rect x="0" y="880" width="1600" height="120" fill="url(#walk)"/>
<ellipse cx="600" cy="905" rx="420" ry="30" fill="#f6d29b" opacity=".25" filter="url(#blur20)"/>
<ellipse cx="800" cy="890" rx="500" ry="20" fill="#ff3b42" opacity=".15" filter="url(#blur20)"/>
<!-- planters -->
<g><rect x="80" y="790" width="90" height="90" fill="#141416"/><circle cx="105" cy="770" r="40" fill="#2f4a2a"/><circle cx="145" cy="760" r="36" fill="#38582f"/></g>
<g><rect x="1430" y="790" width="90" height="90" fill="#141416"/><circle cx="1455" cy="765" r="38" fill="#2f4a2a"/><circle cx="1495" cy="772" r="34" fill="#38582f"/></g>
'''
scenes['portfolio-shopfront-signage']=s

# 4 EVENTS
s='''
<linearGradient id="skyE" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7fb4e6"/><stop offset="1" stop-color="#e3f0fb"/></linearGradient>
<linearGradient id="grass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6e9a45"/><stop offset="1" stop-color="#3c6626"/></linearGradient>
<linearGradient id="canL" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff4048"/><stop offset="1" stop-color="#d0161e"/></linearGradient>
<linearGradient id="canR" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b8121a"/><stop offset="1" stop-color="#8c0d14"/></linearGradient>
<rect width="1600" height="1000" fill="url(#skyE)"/>
<g fill="#fff" opacity=".7"><ellipse cx="300" cy="150" rx="120" ry="30"/><ellipse cx="380" cy="135" rx="80" ry="30"/><ellipse cx="1250" cy="110" rx="140" ry="28"/></g>
<g fill="#4f7a3a"><ellipse cx="150" cy="700" rx="200" ry="90"/><ellipse cx="420" cy="690" rx="180" ry="70"/><ellipse cx="1200" cy="690" rx="220" ry="80"/><ellipse cx="1480" cy="700" rx="200" ry="90"/></g>
<rect y="700" width="1600" height="300" fill="url(#grass)"/>
<ellipse cx="800" cy="830" rx="420" ry="40" fill="#000" opacity=".25" filter="url(#blur20)"/>
<!-- back wall -->
<rect x="520" y="480" width="560" height="320" fill="#141416"/>
''' + img(FW,620,515,360,F) + '''
<!-- legs -->
<g fill="#b9bcc1"><rect x="500" y="470" width="12" height="350"/><rect x="1088" y="470" width="12" height="350"/></g>
<!-- canopy -->
<polygon points="800,240 480,420 800,420" fill="url(#canL)"/>
<polygon points="800,240 1120,420 800,420" fill="url(#canR)"/>
<rect x="480" y="418" width="640" height="72" fill="#D71920"/>
<rect x="480" y="486" width="640" height="6" fill="#000" opacity=".2"/>
''' + img(CW,700,420,200,C) + '''
<!-- table -->
<rect x="620" y="700" width="360" height="120" fill="#D71920"/>
<rect x="620" y="700" width="360" height="14" fill="#a5121a"/>
''' + img(MWW,760,730,80,M) + '''
<!-- pull-up banners -->
<g><rect x="290" y="390" width="140" height="420" fill="#141416"/>''' + img(PWW,318,410,84,P) + '''<rect x="290" y="720" width="140" height="90" fill="#D71920"/><text x="360" y="772" text-anchor="middle" font-family="SG" font-size="14" letter-spacing="2" fill="#fff">073 156 0260</text><rect x="280" y="808" width="160" height="14" rx="4" fill="#c9ccd1"/></g>
<g><rect x="1170" y="390" width="140" height="420" fill="#fff"/>''' + img(MB,1195,420,90,M) + '''<text x="1240" y="560" text-anchor="middle" font-family="SG" font-weight="700" font-size="20" fill="#141416">BRANDING</text><text x="1240" y="588" text-anchor="middle" font-family="SG" font-weight="700" font-size="20" fill="#141416">SIGNAGE</text><text x="1240" y="616" text-anchor="middle" font-family="SG" font-weight="700" font-size="20" fill="#D71920">PRINTING</text><rect x="1170" y="720" width="140" height="90" fill="#141416"/><rect x="1160" y="808" width="160" height="14" rx="4" fill="#c9ccd1"/></g>
<!-- feather flags -->
<g><line x1="150" y1="230" x2="150" y2="840" stroke="#999" stroke-width="6"/><path d="M152 240 C270 250 300 450 250 720 L152 720 Z" fill="#D71920"/><g transform="translate(205 520) rotate(-90)">''' + img(MWW,-55,-41,110,M) + '''</g></g>
<g><line x1="1450" y1="230" x2="1450" y2="840" stroke="#999" stroke-width="6"/><path d="M1452 240 C1570 250 1600 450 1550 720 L1452 720 Z" fill="#141416"/>''' + img(PW,1480,330,64,P) + '''</g>
'''
scenes['portfolio-event-branding']=s

# 6 BILLBOARD
s='''
<linearGradient id="sunset" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2038"/><stop offset=".55" stop-color="#7a3a52"/><stop offset=".85" stop-color="#e47b52"/><stop offset="1" stop-color="#f5ad6a"/></linearGradient>
<radialGradient id="adglow" cx=".8" cy=".3" r=".7"><stop offset="0" stop-color="#D71920" stop-opacity=".75"/><stop offset="1" stop-color="#D71920" stop-opacity="0"/></radialGradient>
<linearGradient id="beam" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6e0" stop-opacity=".2"/><stop offset="1" stop-color="#fff6e0" stop-opacity="0"/></linearGradient>
<rect width="1600" height="1000" fill="url(#sunset)"/>
<circle cx="1250" cy="790" r="90" fill="#ffd08a" opacity=".8" filter="url(#blur20)"/>
<g fill="#16151c"><rect x="0" y="760" width="90" height="240"/><rect x="90" y="720" width="70" height="280"/><rect x="160" y="780" width="120" height="220"/><rect x="1320" y="740" width="80" height="260"/><rect x="1400" y="700" width="60" height="300"/><rect x="1460" y="770" width="140" height="230"/><rect x="0" y="860" width="1600" height="140"/></g>
<!-- supports -->
<rect x="560" y="560" width="34" height="380" fill="#2a2a2e"/><rect x="1006" y="560" width="34" height="380" fill="#2a2a2e"/>
<rect x="240" y="560" width="1120" height="16" fill="#2a2a2e"/>
<g stroke="#2a2a2e" stroke-width="4"><line x1="240" y1="600" x2="1360" y2="600"/></g><g stroke="#2a2a2e" stroke-width="3">''' + ''.join(f'<line x1="{x}" y1="576" x2="{x}" y2="600"/>' for x in range(260,1360,50)) + '''</g>
<!-- panel -->
<rect x="250" y="130" width="1100" height="440" fill="#232326"/>
<rect x="270" y="150" width="1060" height="400" fill="#0b0b0c"/>
<rect x="270" y="150" width="1060" height="400" fill="url(#adglow)"/>
<text x="320" y="310" font-family="SG" font-weight="700" font-size="76" fill="#fff" letter-spacing="-2">Make your brand</text>
<text x="320" y="410" font-family="SG" font-weight="700" font-size="100" fill="#ff3b42" letter-spacing="-3">unmissable.</text>
<text x="322" y="500" font-family="SG" font-weight="500" font-size="26" fill="#c9ccd1" letter-spacing="2">073 156 0260 · Pietermaritzburg</text>
''' + img(CW,930,370,360,C) + '''
<!-- lamps -->
<g>''' + ''.join(f'<rect x="{x-4}" y="96" width="8" height="40" fill="#2a2a2e"/><rect x="{x-22}" y="90" width="44" height="12" rx="4" fill="#3a3a3f"/><polygon points="{x-20},102 {x+20},102 {x+90},420 {x-90},420" fill="url(#beam)"/>' for x in (420,800,1180)) + '''</g>
<!-- telescopic banner -->
<g><rect x="1420" y="360" width="90" height="520" fill="#141416"/><rect x="1420" y="800" width="90" height="80" fill="#D71920"/><line x1="1416" y1="350" x2="1416" y2="900" stroke="#aaa" stroke-width="6"/>''' + img(PWW,1430,390,72,P) + '''''' + img(MWW,1440,812,50,M) + '''</g>
'''
scenes['portfolio-large-format']=s

for k,v in scenes.items():
    open(f'{OUT}/{k}.html','w').write(HEAD+v+TAIL)
print(list(scenes))
