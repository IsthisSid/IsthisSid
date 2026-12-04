import random, pathlib
out = pathlib.Path(__file__).resolve().parent.parent / 'assets'
SERIF = "'Cormorant Garamond',Garamond,Georgia,serif"
SANS = "Jost,'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,'Cascadia Mono',SFMono-Regular,Menlo,Consolas,monospace"

def spark(x, y, r, fill='#EDE5F5', cls=''):
    k = r * .18
    c = f' class="{cls}"' if cls else ''
    return (f'<path{c} fill="{fill}" d="M{x} {y-r}C{x+k} {y-k} {x+k} {y-k} {x+r} {y}C{x+k} {y+k} {x+k} {y+k} {x} {y+r}'
            f'C{x-k} {y+k} {x-k} {y+k} {x-r} {y}C{x-k} {y-k} {x-k} {y-k} {x} {y-r}Z"/>')

def stars(w, h, n, seed):
    r = random.Random(seed)
    return ''.join(f'<circle cx="{r.randint(14,w-14)}" cy="{r.randint(14,h-14)}" r="{r.choice([.7,.9,1.3])}" fill="#EDE5F5" opacity="{r.choice([.25,.4,.6])}"/>' for _ in range(n))

STYLE = '''<style>
.tw{animation:tw 4s ease-in-out infinite}.tw2{animation:tw 5.5s ease-in-out 1.5s infinite}
.cur{animation:blink 1.2s steps(1) infinite}
@keyframes tw{50%{opacity:.35}}@keyframes blink{50%{opacity:0}}
@media (prefers-reduced-motion:reduce){.tw,.tw2,.cur{animation:none}}
</style>'''

def defs(w):
    return f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#191322"/><stop offset=".55" stop-color="#09080F"/><stop offset="1" stop-color="#0d1420"/></linearGradient>
<radialGradient id="glow"><stop stop-color="#9F76D5" stop-opacity=".28"/><stop offset="1" stop-color="#9F76D5" stop-opacity="0"/></radialGradient>
<linearGradient id="iris" gradientUnits="userSpaceOnUse" x1="{w*.25}" y1="0" x2="{w*.78}" y2="0"><stop stop-color="#C4A5EE"/><stop offset=".45" stop-color="#F0C4DE"/><stop offset=".75" stop-color="#EDE5F5"/><stop offset="1" stop-color="#A9DCE0"/></linearGradient>
</defs>'''

# Media queries inside an SVG image follow its rendered width, so one file serves phones too.
NARROW = '''<style>@media (max-width:500px){.kick{display:none}.word{font-size:140px;transform:translateY(-10px)}.sub{font-size:27px;letter-spacing:1px;transform:translateY(18px)}.term{font-size:24px;transform:translateY(6px)}}</style>'''

def banner(w, h):
    cx = w/2
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="isthissid. Developer. Creator. Curious human. reality.exe is running...">', STYLE, NARROW, defs(w),
         f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="16" fill="url(#bg)" stroke="#9F76D5" stroke-opacity=".45"/>',
         f'<ellipse cx="{cx}" cy="{h*.45}" rx="{w*.42}" ry="{h*.55}" fill="url(#glow)"/>', stars(w, h, 80, 7)]
    for a in (-8, 8):
        s.append(f'<ellipse cx="{cx}" cy="{h*.48}" rx="{w*.40}" ry="{h*.28}" transform="rotate({a} {cx} {h*.48})" fill="none" stroke="#9F76D5" stroke-opacity=".28"/>')
    s.append(f'<circle cx="{cx+w*.396}" cy="{h*.48+w*.055}" r="3.5" fill="#DCA0C8"/>')
    # pixel trail
    for i in range(7):
        s.append(f'<rect x="{24+i*13}" y="{h-34-(i*i)*1.6:.0f}" width="5" height="5" fill="#9F76D5" opacity="{.15+i*.09:.2f}"/>')
    s.append(spark(w*.11, h*.30, 15, cls='tw'))
    s.append(spark(w*.89, h*.66, 14, '#DCA0C8', 'tw2'))
    s.append(spark(w*.84, h*.19, 6, cls='tw2'))
    ky = h*.13
    s.append(f'<text class="kick" x="{cx}" y="{ky:.0f}" text-anchor="middle" font-family="{SANS}" font-size="13" letter-spacing="5" fill="#B99BE0">CONNECTED TO THE MULTIVERSE</text>')
    ty = h*.50
    s.append(f'<text class="word" x="{cx}" y="{ty:.0f}" text-anchor="middle" font-family="{SERIF}" font-style="italic" font-weight="500" font-size="112" fill="url(#iris)">isthissid<tspan class="cur" font-style="normal" fill="#A9DCE0">_</tspan></text>')
    s.append(f'<text class="sub" x="{cx}" y="{h*.66:.0f}" text-anchor="middle" font-family="{SANS}" font-size="17" letter-spacing="4" fill="#EDE5F5">DEVELOPER. CREATOR. CURIOUS HUMAN.</text>')
    s.append(f'<text class="term" x="{cx}" y="{h*.88:.0f}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#A9E0CF">✧ reality.exe is running...</text></svg>')
    return '\n'.join(x for x in s if x)

(out/'banner.svg').write_text(banner(840, 270), encoding='utf-8')

def card(name, title, line, cta, accent, label):
    w, h = 390, 120
    s = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">
{defs(w)}
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="url(#bg)" stroke="#9F76D5" stroke-opacity=".55"/>
<ellipse cx="345" cy="30" rx="66" ry="22" transform="rotate(-14 345 30)" fill="none" stroke="#9F76D5" stroke-opacity=".3"/>
{spark(345, 30, 8, accent)}
<text x="22" y="42" font-family="{SERIF}" font-style="italic" font-weight="600" font-size="27" fill="{accent}">{title}</text>
<text x="22" y="72" font-family="{SANS}" font-size="15" fill="#EDE5F5">{line}</text>
<text x="22" y="99" font-family="{MONO}" font-size="13" fill="#A9DCE0">{cta} ↗</text>
</svg>'''
    (out/name).write_text(s, encoding='utf-8')

card('card-universe.svg', 'isthissid.com', 'Reality is optional.', 'Enter the universe', '#F0C4DE', 'isthissid.com: Reality is optional. Enter the universe.')
card('card-devlab.svg', 'The Dev Lab', 'Experiments, builds &amp; side quests.', 'Explore projects', '#C4A5EE', 'The Dev Lab: experiments, builds and side quests. Explore projects.')

# divider: readable on both light and dark pages
d = ['<svg xmlns="http://www.w3.org/2000/svg" width="840" height="24" viewBox="0 0 840 24" aria-hidden="true">',
     '<path d="M40 12H372M468 12H800" stroke="#9F76D5" stroke-opacity=".55"/>', spark(420, 12, 10, '#9F76D5')]
for x, o in ((382, .35), (394, .6), (406, .9)):
    for px in (x, 840 - x - 4):
        d.append(f'<rect x="{px}" y="10" width="4" height="4" fill="#9F76D5" opacity="{o}"/>')
(out/'divider.svg').write_text(''.join(d) + '</svg>', encoding='utf-8')
