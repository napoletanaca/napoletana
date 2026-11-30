"""Illustrations SVG du site Napoletana (vignettes d'ingrédients et fours).

Chaque élément de contenu peut porter une clé "icon" qui correspond à une des
fonctions ci-dessous. build.py appelle vignette(icon, défaut) et oven(id).
"""

SH = '<ellipse cx="60" cy="99" rx="34" ry="6" fill="#000" opacity=".13"/>'


def _wrap(body):
    return f'<svg class="ill" viewBox="0 0 120 120" aria-hidden="true" focusable="false"><circle class="ill-bg" cx="60" cy="60" r="58"/>{SH}{body}</svg>'


def _tomato(cx, cy, rx, ry, c="#d8321f", d="#a8231a", leaf="#2e8b3a", rot=0):
    return (f'<g transform="rotate({rot} {cx} {cy})"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{c}"/>'
            f'<path d="M{cx} {cy-ry}A{rx} {ry} 0 0 1 {cx} {cy+ry}A{rx*.55:.1f} {ry} 0 0 0 {cx} {cy-ry}Z" fill="{d}" opacity=".55"/>'
            f'<ellipse cx="{cx-rx*.38:.1f}" cy="{cy-ry*.35:.1f}" rx="{rx*.22:.1f}" ry="{ry*.16:.1f}" fill="#fff" opacity=".45"/>'
            f'<path d="M{cx} {cy-ry+2}l-7-3 5 5-7 2 8 1 1 5 1-5 8-1-7-2 5-5Z" fill="{leaf}"/></g>')


def _can(x, y, w, h, label="#c8281e"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#c9ccd1"/>'
            f'<rect x="{x}" y="{y+10}" width="{w}" height="{h-20}" fill="{label}"/>'
            f'<rect x="{x}" y="{y+10}" width="{w*.3:.1f}" height="{h-20}" fill="#fff" opacity=".12"/>'
            f'<ellipse cx="{x+w/2}" cy="{y}" rx="{w/2}" ry="6" fill="#e2e5e9" stroke="#a9adb3" stroke-width="2"/>'
            f'<path d="M{x} {y+h}a{w/2} 6 0 0 0 {w} 0" fill="#a9adb3"/>')


def _sack(fill, band, mark, dark):
    return (f'<path d="M34 34Q60 26 86 34L92 92Q60 100 28 92Z" fill="{fill}"/>'
            f'<path d="M34 34Q60 26 86 34L84 40Q60 33 36 40Z" fill="{dark}"/>'
            f'<path d="M86 34L92 92Q80 96 70 97L74 36Z" fill="#000" opacity=".07"/>'
            f'<rect x="40" y="54" width="40" height="26" rx="4" fill="{band}"/>{mark}')


def _wheat(x, y, c="#c9963c", s=1):
    g = f'<g transform="translate({x} {y}) scale({s})"><path d="M0 18V-14" stroke="{c}" stroke-width="2"/>'
    for i in range(4):
        yy = -12 + i * 7
        g += f'<ellipse cx="-4" cy="{yy}" rx="3" ry="5" transform="rotate(-25 -4 {yy})" fill="{c}"/><ellipse cx="4" cy="{yy}" rx="3" ry="5" transform="rotate(25 4 {yy})" fill="{c}"/>'
    return g + "</g>"


def _maple(x, y, c="#d8321f", s=1):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0-10l2 4 3-1-1 5 4-2 1 3 3 0-3 3 1 3-5-1 0 6h-2l0-6-5 1 1-3-3-3 3 0 1-3 4 2-1-5 3 1Z" fill="{c}"/></g>')


def _wedge(face, rind, extra=""):
    return (f'<path d="M24 86L60 40L98 70V90L24 90Z" fill="{rind}"/>'
            f'<path d="M24 86L60 40L98 70L60 92Z" fill="{face}"/>'
            f'<path d="M60 92L98 70V90L62 100Z" fill="{rind}"/>{extra}')


def _ball(cx, cy, r, c="#fbf7ef", s="#e8dfd0"):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"/>'
            f'<path d="M{cx+r*.2:.1f} {cy-r:.1f}A{r} {r} 0 0 1 {cx+r*.2:.1f} {cy+r:.1f}A{r*.7:.1f} {r} 0 0 0 {cx+r*.2:.1f} {cy-r:.1f}Z" fill="{s}"/>'
            f'<ellipse cx="{cx-r*.4:.1f}" cy="{cy-r*.4:.1f}" rx="{r*.25:.1f}" ry="{r*.15:.1f}" fill="#fff"/>')


# --- tomates -----------------------------------------------------------
def san_marzano():
    return _wrap(_can(36, 30, 48, 66) + _tomato(60, 63, 9, 15, rot=12)
                 + '<text x="60" y="88" text-anchor="middle" font-family="Georgia,serif" font-size="8" font-weight="700" fill="#fff">DOP</text>')


def pelati():
    return _wrap('<rect x="30" y="50" width="60" height="44" rx="4" fill="#c8281e"/><rect x="30" y="50" width="18" height="44" fill="#fff" opacity=".12"/>'
                 '<path d="M30 94a30 6 0 0 0 60 0" fill="#a9adb3"/><ellipse cx="60" cy="50" rx="30" ry="8" fill="#9e1c14" stroke="#c9ccd1" stroke-width="3"/>'
                 + _tomato(50, 46, 9, 7, leaf="#9e1c14") + _tomato(68, 45, 9, 7, leaf="#9e1c14") + _tomato(59, 40, 8, 6, leaf="#9e1c14")
                 + '<path d="M84 44q12-10 4-22" stroke="#c9ccd1" stroke-width="3" fill="none"/>')


def piennolo():
    g = '<path d="M60 18C56 30 64 40 58 52" stroke="#6b4a2f" stroke-width="3" fill="none"/><path d="M52 20h16" stroke="#c9963c" stroke-width="4" stroke-linecap="round"/>'
    for x, y in ((46, 52), (62, 50), (76, 60), (40, 68), (56, 68), (70, 76), (48, 84), (64, 88)):
        g += f'<path d="M58 50L{x} {y-6}" stroke="#4f7a3a" stroke-width="1.5"/>' + _tomato(x, y, 8, 8, c="#e0441f", leaf="#3d6b30")
    return _wrap(g)


def datterini():
    g = ""
    for x, y, c, d, r in ((42, 82, "#f2b21a", "#c98a10", -20), (60, 86, "#d8321f", "#a8231a", 10), (78, 82, "#d8321f", "#a8231a", 25),
                          (50, 68, "#d8321f", "#a8231a", -10), (70, 68, "#f2b21a", "#c98a10", 15), (60, 54, "#d8321f", "#a8231a", 0)):
        g += _tomato(x, y, 9, 12, c=c, d=d, rot=r)
    return _wrap(g)


def passata():
    return _wrap('<path d="M50 20h20v12q10 6 10 18v40q0 6-6 6H46q-6 0-6-6V50q0-12 10-18Z" fill="#cfe3e0" opacity=".7"/>'
                 '<path d="M42 54h36v36q0 4-4 4H46q-4 0-4-4Z" fill="#b5241a"/><rect x="48" y="14" width="24" height="10" rx="2" fill="#d6a43a"/>'
                 '<rect x="42" y="62" width="36" height="18" fill="#fbf4e6"/>' + _tomato(60, 71, 6, 6))


def tomate_fraiche():
    g = _tomato(48, 66, 24, 22)
    g += ('<circle cx="84" cy="80" r="16" fill="#d8321f"/><circle cx="84" cy="80" r="13" fill="#f06a4f"/>'
          '<path d="M84 67V93M71 80H97" stroke="#f9a08c" stroke-width="2.5"/>')
    for dx, dy in ((-5, -5), (5, -5), (-5, 5), (5, 5)):
        g += f'<ellipse cx="{84+dx}" cy="{80+dy}" rx="2" ry="3" fill="#ffe7a8"/>'
    return _wrap(g)


# --- fromages ----------------------------------------------------------
def fior_di_latte():
    return _wrap('<ellipse cx="60" cy="92" rx="36" ry="8" fill="#e9e4da"/>' + _ball(60, 64, 26) + '<path d="M54 40q6-8 12 0q-6 3-12 0Z" fill="#eee5d6"/>')


def bufala():
    return _wrap('<path d="M22 66h76q-4 30-38 30T22 66Z" fill="#3c6e9e"/><ellipse cx="60" cy="66" rx="38" ry="10" fill="#e3eef7"/>'
                 + _ball(60, 58, 22) + '<path d="M22 66h76q-1 6-4 10H26q-3-4-4-10Z" fill="#fff" opacity=".25"/>')


def mozza_bloc():
    return _wrap('<path d="M26 54L60 40L96 52V84L62 98L26 86Z" fill="#e8d08f"/><path d="M26 54L60 40L96 52L62 66Z" fill="#f6e4ad"/>'
                 '<path d="M62 66V98L96 84V52Z" fill="#dcc07a"/>'
                 '<g fill="#fbefc6">' + "".join(f'<rect x="{x}" y="{y}" width="3" height="10" rx="1.5" transform="rotate(20 {x} {y})"/>' for x, y in ((30, 92), (38, 96), (46, 94), (24, 98))) + '</g>')


def provola():
    return _wrap('<path d="M60 30q-8 0-8 8 0 6 4 10-26 8-26 30 0 20 30 20t30-20q0-22-26-30 4-4 4-10 0-8-8-8Z" fill="#c98a3e"/>'
                 '<path d="M60 48q26 8 26 30 0 20-26 20 16-8 16-26 0-16-16-24Z" fill="#a86d2b"/>'
                 '<ellipse cx="46" cy="66" rx="6" ry="10" fill="#e3aa5e" opacity=".7"/><path d="M50 40h20" stroke="#efe2c8" stroke-width="4" stroke-linecap="round"/><path d="M60 22v12" stroke="#efe2c8" stroke-width="3"/>')


def parmigiano():
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="1.3" fill="#d9b25a"/>' for x, y in ((48, 64), (56, 72), (66, 62), (72, 76), (58, 82), (44, 78), (80, 70)))
    return _wrap(_wedge("#f2d58a", "#c9963c", dots))


def pecorino():
    return _wrap(_wedge("#f3ead7", "#2f2a26", '<circle cx="54" cy="70" r="1.5" fill="#ddd2bb"/><circle cx="70" cy="74" r="1.5" fill="#ddd2bb"/>'))


def ricotta():
    weave = "".join(f'<path d="M{x} 58l-4 36" stroke="#c9a46a" stroke-width="2"/>' for x in range(36, 92, 8))
    return _wrap('<path d="M28 58h64l-8 38H36Z" fill="#e2c48e"/>' + weave + '<path d="M30 72h60M32 84h56" stroke="#c9a46a" stroke-width="2"/>'
                 '<path d="M28 58q4-24 32-24t32 24Z" fill="#fbf7ef"/><ellipse cx="50" cy="44" rx="8" ry="4" fill="#fff"/>')


def gorgonzola():
    veins = ('<path d="M44 72q6-4 10 2t10-2M54 60q6 2 8-4M64 82q4-6 12-4M70 66q4 4 10 2" stroke="#4f8a7a" stroke-width="2.4" fill="none" stroke-linecap="round"/>'
             '<circle cx="50" cy="80" r="2" fill="#4f8a7a"/><circle cx="76" cy="72" r="2" fill="#4f8a7a"/>')
    return _wrap(_wedge("#f4ecd2", "#e0d2a8", veins))


def burrata():
    return _wrap('<ellipse cx="60" cy="92" rx="36" ry="8" fill="#e9e4da"/>' + _ball(60, 66, 26)
                 + '<path d="M50 40q10 6 20 0l-4 6q-6 3-12 0Z" fill="#efe6d6"/><path d="M56 34q4-6 8 0" stroke="#efe6d6" stroke-width="5" fill="none"/>'
                 '<path d="M76 70q8 2 10 10" stroke="#fff" stroke-width="5" stroke-linecap="round"/>'
                 '<g transform="translate(36 84) rotate(-30)"><path d="M0-9C6-5 6 5 0 9C-6 5-6-5 0-9Z" fill="#2e8b3a"/></g>')


def cheddar():
    return _wrap('<path d="M26 56L60 42L96 54V84L62 98L26 86Z" fill="#e08a1e"/><path d="M26 56L60 42L96 54L62 68Z" fill="#f3a73a"/><path d="M62 68V98L96 84V54Z" fill="#c9761a"/>'
                 '<circle cx="40" cy="74" r="2" fill="#f7c36b"/><circle cx="50" cy="84" r="1.5" fill="#f7c36b"/>')


# --- farines -----------------------------------------------------------
def farine_00():
    return _wrap(_sack("#f6f1e7", "#c8281e", '<text x="60" y="74" text-anchor="middle" font-family="Georgia,serif" font-size="17" font-weight="700" fill="#fff">00</text>', "#e3dccd"))


def farine_0():
    return _wrap(_sack("#f6f1e7", "#2f5b9a", '<text x="60" y="74" text-anchor="middle" font-family="Georgia,serif" font-size="17" font-weight="700" fill="#fff">0</text>', "#e3dccd"))


def farine_pain():
    return _wrap(_sack("#d9b27a", "#f6efe2", _wheat(54, 67, "#c9963c", .8) + _maple(70, 68, "#d8321f", .8), "#c49a62"))


def farine_tout_usage():
    return _wrap(_sack("#f6f1e7", "#f6f1e7", '<rect x="40" y="54" width="40" height="26" rx="4" fill="none" stroke="#d8321f" stroke-width="2"/>' + _maple(60, 68, "#d8321f", 1.1), "#e3dccd"))


def semoule():
    pile = '<path d="M22 96q20-22 40 0Z" fill="#e9c15a"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="1.2" fill="#c99a2a"/>' for x, y in ((32, 92), (40, 88), (46, 93), (52, 90), (36, 95)))
    return _wrap(_sack("#f3d77a", "#fff3c8", _wheat(60, 67, "#b5821e", .8), "#ddbd5c") + pile)


def farine_entiere():
    specks = "".join(f'<circle cx="{x}" cy="{y}" r="1.2" fill="#7a5130"/>' for x, y in ((40, 44), (78, 48), (44, 88), (80, 86), (36, 70), (84, 66)))
    return _wrap(_sack("#b98b5a", "#ead8bd", _wheat(60, 67, "#8a5a2b", .8), "#a27648") + specks)


# --- levures -----------------------------------------------------------
def levure_fraiche():
    return _wrap('<path d="M26 74L56 60L94 70V86L62 98L26 88Z" fill="#c9ccd1"/>'
                 '<path d="M36 70L60 58L86 66V80L62 90L36 82Z" fill="#d8c08f"/><path d="M36 70L60 58L86 66L62 74Z" fill="#e8d4a8"/><path d="M62 74V90L86 80V66Z" fill="#c4a874"/>'
                 '<path d="M26 74L36 70V82L26 88Z" fill="#dfe2e6"/><path d="M80 52l14 18" stroke="#c9ccd1" stroke-width="3"/>')


def levure_active():
    grains = "".join(f'<circle cx="{x}" cy="{y}" r="1.6" fill="#b58a4a"/>' for x, y in ((46, 70), (52, 76), (58, 70), (64, 78), (70, 72), (50, 84), (60, 86), (72, 84), (44, 78)))
    return _wrap('<rect x="38" y="40" width="44" height="56" rx="8" fill="#e6eef0" opacity=".85"/><path d="M38 62h44v26q0 8-8 8H46q-8 0-8-8Z" fill="#d9b57a"/>' + grains
                 + '<rect x="36" y="32" width="48" height="12" rx="3" fill="#c8281e"/>')


def levure_instantanee():
    grains = "".join(f'<circle cx="{x}" cy="{y}" r="1.5" fill="#c99a52"/>' for x, y in ((74, 90), (80, 92), (86, 89), (78, 86), (84, 95), (90, 93)))
    return _wrap('<path d="M30 30h52l-2 6 2 6-2 6 2 6v34H30Z" fill="#f2c14e"/><path d="M30 30h52v8H30Z" fill="#e0a82a"/>'
                 '<circle cx="54" cy="64" r="12" fill="#fff3d0"/><path d="M48 64q6-8 12 0q-6 8-12 0Z" fill="#c99a52"/>' + grains)


def levain():
    bubbles = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#e8dcc4" stroke-width="1.5"/>' for x, y, r in ((48, 70, 3), (60, 64, 2), (70, 76, 3.5), (54, 84, 2.5), (66, 88, 2), (46, 56, 2)))
    return _wrap('<rect x="36" y="34" width="48" height="62" rx="8" fill="#e6eef0" opacity=".85"/><path d="M36 50h48v38q0 8-8 8H44q-8 0-8-8Z" fill="#f4ead6"/>' + bubbles
                 + '<rect x="34" y="28" width="52" height="10" rx="3" fill="#a9adb3"/><path d="M36 62h48" stroke="#c8281e" stroke-width="2.5"/>')


# --- autres ingrédients ------------------------------------------------
def huile():
    return _wrap('<path d="M54 18h12v16q12 8 12 24v32q0 6-6 6H48q-6 0-6-6V58q0-16 12-24Z" fill="#7a8f2a"/><path d="M42 64h36v22H42Z" fill="#f4ecd2"/>'
                 '<ellipse cx="60" cy="75" rx="7" ry="5" fill="#556b1f"/><path d="M52 14h16v6H52Z" fill="#c9a24a"/><path d="M48 40q-4 10-2 24" stroke="#c8d86a" stroke-width="3" fill="none" opacity=".6"/>'
                 '<path d="M84 74q2 8 0 12q-3-4 0-12Z" fill="#c8b43a"/>')


def basilic():
    g = '<path d="M60 98C60 80 58 60 62 30" stroke="#3d6b30" stroke-width="3" fill="none"/>'
    for x, y, r, s in ((48, 78, -50, 1.1), (73, 70, 50, 1.1), (47, 56, -40, 1), (74, 50, 45, 1), (56, 36, -15, .9), (68, 30, 20, .8)):
        g += f'<g transform="translate({x} {y}) rotate({r}) scale({s})"><path d="M0-16C11-10 11 8 0 16C-11 8-11-10 0-16Z" fill="#2e8b3a"/><path d="M0-16C11-10 11 8 0 16Z" fill="#3fa34a"/><path d="M0-12V13" stroke="#8fd08f" stroke-width="1.2"/></g>'
    return _wrap(g)


def charcuterie():
    g = '<path d="M24 60q14-14 34-4t36 0q-6 18-30 16T24 60Z" fill="#e7948c"/><path d="M30 60q14-8 30 0t30-2" stroke="#fbe1dc" stroke-width="4" fill="none"/>'
    for x, y in ((40, 84), (60, 88), (80, 82), (50, 74), (72, 72)):
        g += f'<ellipse cx="{x}" cy="{y}" rx="11" ry="8" fill="#b5241a"/><ellipse cx="{x}" cy="{y-1}" rx="8" ry="5" fill="#c9392b"/>'
        g += f'<circle cx="{x-3}" cy="{y-2}" r="1.3" fill="#f3c2b0"/><circle cx="{x+3}" cy="{y}" r="1" fill="#f3c2b0"/>'
    return _wrap(g)


def sel():
    crystals = "".join(f'<rect x="{x}" y="{y}" width="5" height="5" fill="#fff" transform="rotate({r} {x} {y})"/>' for x, y, r in ((46, 54, 20), (56, 50, -10), (66, 54, 35), (52, 58, 5), (62, 58, -25), (72, 58, 10)))
    return _wrap('<path d="M28 62h64q-4 32-32 32T28 62Z" fill="#6b8fb3"/><ellipse cx="60" cy="62" rx="32" ry="8" fill="#8fb0cf"/>'
                 '<path d="M34 62q26-18 52 0Z" fill="#f4f1ea"/>' + crystals)


# --- grandes illustrations des fours (300 x 200) ------------------------
def _big(body):
    return f'<svg class="bill" viewBox="0 0 300 200" aria-hidden="true" focusable="false"><rect class="ill-bg" width="300" height="200" rx="14"/>{body}</svg>'


def oven_wood():
    bricks = "".join(f'<rect x="{x}" y="{y}" width="22" height="9" rx="2" fill="#8f3f2b" opacity=".6"/>' for x, y in ((70, 70), (110, 56), (160, 58), (200, 74), (86, 100), (190, 104), (140, 46)))
    return _big('<ellipse cx="150" cy="178" rx="130" ry="10" fill="#000" opacity=".12"/>'
                '<rect x="164" y="10" width="22" height="40" fill="#8f3f2b"/><rect x="160" y="6" width="30" height="8" rx="2" fill="#7a3524"/>'
                '<circle cx="178" cy="-4" r="0" fill="none"/>'
                '<path d="M40 176V120A110 96 0 0 1 260 120V176Z" fill="#b5553a"/><path d="M44 120A106 92 0 0 1 256 120" fill="none" stroke="#cf6e4c" stroke-width="5"/>' + bricks
                + '<rect x="164" y="10" width="22" height="20" fill="#8f3f2b"/><circle cx="182" cy="-2" r="0"/>'
                + '<path d="M104 176V140A46 40 0 0 1 196 140V176Z" fill="#8f3f2b"/><path d="M112 176V142A38 34 0 0 1 188 142V176Z" fill="#2a120c"/>'
                '<ellipse cx="150" cy="164" rx="34" ry="14" fill="#ff8a2a" opacity=".35"/>'
                '<path d="M128 176c-4-18 8-24 6-40c12 14 14 26 10 40Z" fill="#f6a23a"/><path d="M142 176c-2-24 12-32 10-52c16 24 16 38 10 52Z" fill="#ff7f2a"/><path d="M160 176c0-14 8-20 8-32c10 14 10 24 6 32Z" fill="#ffd36b"/>'
                '<rect x="124" y="170" width="44" height="7" rx="3" fill="#5a2a14"/>'
                
                '<path d="M262 178L240 70" stroke="#8a5232" stroke-width="5" stroke-linecap="round"/><ellipse cx="238" cy="58" rx="14" ry="18" fill="#a8693f" transform="rotate(-12 238 58)"/>'
                + "".join(f'<rect x="{x}" y="{y}" width="40" height="13" rx="6" fill="#6b3a22"/><circle cx="{x}" cy="{y+6.5}" r="6.5" fill="#c9884f"/>' for x, y in ((18, 164), (26, 150), (34, 164))))


def oven_electric():
    return _big('<ellipse cx="150" cy="182" rx="110" ry="8" fill="#000" opacity=".12"/>'
                '<rect x="54" y="20" width="192" height="160" rx="10" fill="#d9dde2"/><rect x="54" y="20" width="192" height="30" rx="10" fill="#2f3338"/>'
                '<circle cx="84" cy="35" r="7" fill="#c9ccd1"/><circle cx="108" cy="35" r="7" fill="#c9ccd1"/><rect x="170" y="29" width="54" height="12" rx="3" fill="#0f1a12"/>'
                '<text x="197" y="39" text-anchor="middle" font-family="monospace" font-size="10" fill="#ff6a3a">290°</text>'
                '<rect x="72" y="62" width="156" height="98" rx="6" fill="#1c1e21"/><rect x="78" y="68" width="144" height="86" rx="4" fill="#3a1f12"/>'
                '<path d="M86 76h128" stroke="#ff6a2a" stroke-width="4" stroke-linecap="round"/><path d="M86 76h128" stroke="#ffb347" stroke-width="1.5" stroke-linecap="round"/>'
                '<rect x="92" y="124" width="116" height="8" rx="2" fill="#555a60"/>'
                '<ellipse cx="150" cy="120" rx="40" ry="7" fill="#e9b76a"/><ellipse cx="150" cy="119" rx="32" ry="5" fill="#c8392b"/>'
                '<circle cx="140" cy="118" r="3" fill="#fbf4e6"/><circle cx="158" cy="120" r="3" fill="#fbf4e6"/><circle cx="150" cy="117" r="2" fill="#2e8b3a"/>'
                '<rect x="78" y="68" width="40" height="86" fill="#fff" opacity=".06"/><rect x="92" y="160" width="116" height="8" rx="4" fill="#9aa0a6"/>')


def oven_gas():
    return _big('<ellipse cx="150" cy="184" rx="130" ry="8" fill="#000" opacity=".12"/>'
                '<rect x="20" y="150" width="200" height="12" rx="3" fill="#8a5232"/><rect x="30" y="162" width="8" height="22" fill="#6b3a22"/><rect x="200" y="162" width="8" height="22" fill="#6b3a22"/>'
                '<path d="M40 150V100Q40 52 110 52T180 100V150Z" fill="#2f3338"/><path d="M48 150V102Q48 62 110 62T172 102V150Z" fill="#3d4248"/>'
                '<path d="M76 150V118Q76 100 110 100T144 118V150Z" fill="#1a0c08"/>'
                '<path d="M136 148c-4-16 2-30-4-44c14 10 16 30 12 44Z" fill="#4a8cff" opacity=".9"/><path d="M128 148c-2-14 8-22 4-36c12 12 12 26 8 36Z" fill="#ff9a3a"/>'
                '<path d="M82 116q20-14 56-6" stroke="#ff7a2a" stroke-width="4" fill="none" opacity=".7"/>'
                '<ellipse cx="104" cy="144" rx="22" ry="4" fill="#e9b76a"/><ellipse cx="104" cy="143" rx="17" ry="3" fill="#c8392b"/>'
                '<rect x="176" y="120" width="16" height="10" rx="3" fill="#c9ccd1"/>'
                '<path d="M192 126q30 4 40 34" stroke="#2f3338" stroke-width="4" fill="none"/>'
                '<rect x="226" y="108" width="50" height="72" rx="20" fill="#e8ecef"/><rect x="226" y="126" width="50" height="10" fill="#c8281e"/>'
                '<rect x="240" y="96" width="22" height="14" rx="3" fill="#a9adb3"/><path d="M236 100h30" stroke="#a9adb3" stroke-width="4" stroke-linecap="round"/>'
                '<rect x="232" y="108" width="10" height="72" fill="#fff" opacity=".35"/>')


ICONS = {f.__name__.replace("_", "-"): f for f in (
    san_marzano, pelati, piennolo, datterini, passata, tomate_fraiche,
    fior_di_latte, bufala, mozza_bloc, provola, parmigiano, pecorino, ricotta, gorgonzola, burrata, cheddar,
    farine_00, farine_0, farine_pain, farine_tout_usage, semoule, farine_entiere,
    levure_fraiche, levure_active, levure_instantanee, levain,
    huile, basilic, charcuterie, sel)}
OVENS = {"bois": oven_wood, "wood": oven_wood, "electrique": oven_electric, "electric": oven_electric, "gaz": oven_gas, "gas": oven_gas}


def vignette(icon, default):
    f = ICONS.get(icon) or ICONS[default]
    return f()


def oven(oid):
    f = OVENS.get(oid)
    return f() if f else ""


# --- illustrations de recettes (1200 x 900, vue de dessus) ---------------
import random as _random

TOPPINGS = ("mozzarella", "basilic", "courge", "sauge", "gorgonzola", "noisettes", "citron", "pommes-de-terre", "romarin",
            "stracciatella", "pepperoni", "sauce-bandes", "truite", "creme", "oignon-rouge", "capres", "aneth",
            "champignons", "olives", "saucisse", "roquette", "prosciutto", "piments", "poire", "miel")
BASES = ("round", "teglia", "detroit", "dough")


def _pts(rng, n, inside, tries=4000):
    out = []
    for _ in range(tries):
        if len(out) >= n:
            break
        p = inside(rng)
        if p:
            out.append(p)
    return out


def _topping(kind, rng, inside):
    g = ""
    if kind == "mozzarella":
        for x, y in _pts(rng, 11, inside):
            for k in range(4):
                g += f'<circle cx="{x+rng.uniform(-22,22):.0f}" cy="{y+rng.uniform(-18,18):.0f}" r="{rng.uniform(20,30):.0f}" fill="#fbf4e6"/>'
            g += f'<circle cx="{x+8:.0f}" cy="{y-8:.0f}" r="7" fill="#e8b46a" opacity=".6"/>'
    elif kind == "stracciatella" or kind == "creme":
        for x, y in _pts(rng, 9 if kind == "creme" else 7, inside):
            for k in range(5):
                g += f'<ellipse cx="{x+rng.uniform(-24,24):.0f}" cy="{y+rng.uniform(-16,16):.0f}" rx="{rng.uniform(16,26):.0f}" ry="{rng.uniform(12,20):.0f}" fill="#fffaf0"/>'
            g += f'<ellipse cx="{x-6:.0f}" cy="{y-6:.0f}" rx="10" ry="6" fill="#fff"/>'
    elif kind == "basilic":
        for x, y in _pts(rng, 8, inside):
            r = rng.uniform(0, 360)
            g += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f})"><path d="M0-34C24-20 24 18 0 34C-24 18-24-20 0-34Z" fill="#256b2a"/><path d="M0-34C24-20 24 18 0 34Z" fill="#2f8a34"/><path d="M0-28V30" stroke="#6fb872" stroke-width="3"/></g>'
    elif kind == "sauge":
        for x, y in _pts(rng, 10, inside):
            r = rng.uniform(0, 360)
            g += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f})"><ellipse rx="12" ry="30" fill="#6f8f5e"/><ellipse rx="12" ry="30" fill="#4f6b44" opacity=".55" transform="translate(4 0) scale(.5 1)"/><path d="M0-26V28" stroke="#a9c09a" stroke-width="2"/></g>'
    elif kind == "courge":
        for x, y in _pts(rng, 26, inside):
            r = rng.uniform(0, 90)
            g += f'<rect x="{x-14:.0f}" y="{y-14:.0f}" width="28" height="28" rx="7" fill="#f0922e" transform="rotate({r:.0f} {x:.0f} {y:.0f})"/><rect x="{x-14:.0f}" y="{y-14:.0f}" width="28" height="10" rx="5" fill="#b8551c" opacity=".55" transform="rotate({r:.0f} {x:.0f} {y:.0f})"/>'
    elif kind == "gorgonzola":
        for x, y in _pts(rng, 10, inside):
            g += f'<path d="M{x-22:.0f} {y+8:.0f}q8-26 26-24q20 4 18 24q-14 12-44 0Z" fill="#f4ecd2"/><circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="#4f8a7a"/><circle cx="{x+9:.0f}" cy="{y+6:.0f}" r="2.4" fill="#4f8a7a"/><circle cx="{x-9:.0f}" cy="{y+4:.0f}" r="2" fill="#4f8a7a"/>'
    elif kind == "noisettes":
        for x, y in _pts(rng, 18, inside):
            g += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="9" ry="7" fill="#a86b33" transform="rotate({rng.uniform(0,180):.0f} {x:.0f} {y:.0f})"/><ellipse cx="{x-2:.0f}" cy="{y-2:.0f}" rx="4" ry="3" fill="#d6a067"/>'
    elif kind == "citron":
        for x, y in _pts(rng, 30, inside):
            g += f'<rect x="{x:.0f}" y="{y:.0f}" width="12" height="3" rx="1.5" fill="#f2d23a" transform="rotate({rng.uniform(0,180):.0f} {x:.0f} {y:.0f})"/>'
    elif kind == "pommes-de-terre":
        for x, y in _pts(rng, 30, inside):
            g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="34" fill="#f3d98c" stroke="#c98a3e" stroke-width="5"/><path d="M{x-18:.0f} {y-12:.0f}a24 24 0 0 1 24-14" stroke="#fff3c6" stroke-width="4" fill="none"/>'
    elif kind == "romarin":
        for x, y in _pts(rng, 16, inside):
            r = rng.uniform(0, 180)
            g += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f})"><path d="M0-22V22" stroke="#4b6b3a" stroke-width="3"/>' + "".join(f'<path d="M0 {k}l9-6M0 {k}l-9-6" stroke="#3f7a44" stroke-width="3" stroke-linecap="round"/>' for k in range(-16, 20, 8)) + "</g>"
    elif kind == "pepperoni":
        for x, y in _pts(rng, 22, inside):
            g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="26" fill="#9e1c14"/><circle cx="{x:.0f}" cy="{y+2:.0f}" r="20" fill="#c9392b"/><circle cx="{x-6:.0f}" cy="{y-4:.0f}" r="3" fill="#f3c2b0"/><circle cx="{x+7:.0f}" cy="{y+5:.0f}" r="2.5" fill="#f3c2b0"/><path d="M{x-20:.0f} {y-14:.0f}a26 26 0 0 1 30-10" stroke="#5a0f0a" stroke-width="4" fill="none"/>'
    elif kind == "truite":
        for x, y in _pts(rng, 7, inside):
            r = rng.uniform(0, 180)
            g += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f}) scale(1.7)"><path d="M-40 0q20-18 40 0t40 0q-20 18-40 4t-40-4Z" fill="#f08a62"/><path d="M-30 -2q16-8 30 0t30 0" stroke="#ffc2a6" stroke-width="3" fill="none"/></g>'
    elif kind == "aneth":
        for x, y in _pts(rng, 22, inside):
            g += f'<path d="M{x:.0f} {y:.0f}l8-10M{x:.0f} {y:.0f}l-6-11M{x:.0f} {y:.0f}l11 2" stroke="#3f8f3f" stroke-width="2.5" stroke-linecap="round"/>'
    elif kind == "oignon-rouge":
        for x, y in _pts(rng, 14, inside):
            g += f'<path d="M{x-22:.0f} {y:.0f}a22 18 0 0 1 44 0" stroke="#8e3a8a" stroke-width="6" fill="none" transform="rotate({rng.uniform(0,360):.0f} {x:.0f} {y:.0f})"/>'
    elif kind == "capres":
        for x, y in _pts(rng, 24, inside):
            g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#6b7d2a"/><circle cx="{x-2:.0f}" cy="{y-2:.0f}" r="2.5" fill="#9fb04f"/>'
    elif kind == "champignons":
        for x, y in _pts(rng, 14, inside):
            g += f'<g transform="rotate({rng.uniform(0,360):.0f} {x:.0f} {y:.0f})"><path d="M{x-24:.0f} {y:.0f}a24 20 0 0 1 48 0Z" fill="#c9a57a"/><rect x="{x-7:.0f}" y="{y:.0f}" width="14" height="22" rx="5" fill="#e8d6b8"/></g>'
    elif kind == "olives":
        for x, y in _pts(rng, 18, inside):
            g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="12" fill="#2b2b2b"/><circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="#c9392b"/>'
    elif kind == "saucisse":
        for x, y in _pts(rng, 16, inside):
            g += f'<path d="M{x-18:.0f} {y:.0f}q4-18 20-16q18 4 14 18q-6 14-22 12q-14-2-12-14Z" fill="#8a4a2a"/><circle cx="{x-2:.0f}" cy="{y-2:.0f}" r="3" fill="#c07a4a"/>'
    elif kind == "roquette":
        for x, y in _pts(rng, 18, inside):
            r = rng.uniform(0, 360)
            g += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f})"><path d="M0 30C-6 10 -14 4 -10 -8C-4 -2 -2 -14 2 -26C6 -14 8 -4 12 -8C14 6 6 12 0 30Z" fill="#3f8f3a"/></g>'
    elif kind == "prosciutto":
        for x, y in _pts(rng, 8, inside):
            r = rng.uniform(0, 180)
            g += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f})"><path d="M-46 0q12-26 30-6t30-4q16 10 0 24q-20 10-34-2t-26-12Z" fill="#e7948c"/><path d="M-40 2q14-12 26 0t30-4" stroke="#fbe1dc" stroke-width="5" fill="none"/></g>'
    elif kind == "piments":
        for x, y in _pts(rng, 20, inside):
            g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#e0441f"/><circle cx="{x:.0f}" cy="{y:.0f}" r="3" fill="#ffd36b"/>'
    elif kind == "poire":
        for x, y in _pts(rng, 12, inside):
            r = rng.uniform(0, 360)
            g += f'<g transform="translate({x:.0f} {y:.0f}) rotate({r:.0f})"><path d="M0-34q14 6 14 22q10 8 8 18q-6 14-22 14t-22-14q-2-10 8-18q0-16 14-22Z" fill="#efe1a0" stroke="#c9b25a" stroke-width="3"/></g>'
    elif kind == "miel":
        for x, y in _pts(rng, 6, inside):
            g += f'<path d="M{x-60:.0f} {y:.0f}q30-30 60 0t60 0" stroke="#f2a81d" stroke-width="5" fill="none" opacity=".85"/>'
    return g


def recipe_art(art, seed_text="pizza"):
    art = art or {}
    base = art.get("base") if art.get("base") in BASES else "round"
    sauce = art.get("sauce", "tomato")
    tops = [t for t in art.get("toppings", ["mozzarella", "basilic"]) if t in TOPPINGS]
    rng = _random.Random(sum(ord(c) * (i + 1) for i, c in enumerate(seed_text)))
    W, H = 1200, 900
    g = '<rect width="1200" height="900" fill="#c8281e"/>'
    g += "".join(f'<path d="M0 {y}H1200" stroke="#b5231a" stroke-width="3"/>' for y in range(60, 900, 120))
    g += '<rect x="0" y="0" width="1200" height="900" fill="url(#vig)"/>'
    if base == "round":
        cx, cy, R = 600, 450, 360
        g += f'<ellipse cx="{cx+18}" cy="{cy+22}" rx="{R+20}" ry="{R+20}" fill="#000" opacity=".25"/>'
        g += f'<circle cx="{cx}" cy="{cy}" r="{R+18}" fill="#8a5a32"/><circle cx="{cx}" cy="{cy}" r="{R+18}" fill="none" stroke="#6b4426" stroke-width="6"/>'
        g += f'<circle cx="{cx}" cy="{cy}" r="{R-20}" fill="url(#crust)"/>'
        for _ in range(90):
            a, r = rng.uniform(0, 6.283), rng.uniform(R - 75, R - 26)
            import math
            x, y = cx + math.cos(a) * r, cy + math.sin(a) * r
            s = rng.uniform(5, 15)
            g += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{s:.0f}" ry="{s*.65:.0f}" fill="#3b2216" opacity="{rng.uniform(.4,.85):.2f}" transform="rotate({a*57:.0f} {x:.0f} {y:.0f})"/>'
        top_r = R - 80
        fill = {"tomato": "url(#sauce)", "white": "#f4e6c4", "none": "#e9c48a"}.get(sauce, "url(#sauce)")
        g += f'<circle cx="{cx}" cy="{cy}" r="{top_r}" fill="{fill}"/>'

        def inside(rng):
            import math
            a, r = rng.uniform(0, 6.283), top_r * math.sqrt(rng.uniform(0, 1)) * .92
            return (cx + math.cos(a) * r, cy + math.sin(a) * r)
    elif base in ("teglia", "detroit"):
        x0, y0, w, h = 170, 150, 860, 600
        g += f'<rect x="{x0+18}" y="{y0+24}" width="{w}" height="{h}" rx="22" fill="#000" opacity=".25"/>'
        if base == "detroit":
            g += f'<rect x="{x0-22}" y="{y0-22}" width="{w+44}" height="{h+44}" rx="26" fill="#2f3338"/><rect x="{x0-10}" y="{y0-10}" width="{w+20}" height="{h+20}" rx="18" fill="#7a4a1f"/>'
            g += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="12" fill="#f3d27a"/>'
            for _ in range(70):
                x, y = rng.uniform(x0 + 10, x0 + w - 10), rng.uniform(y0 + 10, y0 + h - 10)
                g += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rng.uniform(10,26):.0f}" fill="#f7e2a0" opacity=".8"/>'
            g += "".join(f'<circle cx="{rng.uniform(x0, x0+w):.0f}" cy="{y:.0f}" r="{rng.uniform(4,9):.0f}" fill="#c9761a"/>' for y in (y0 + 6, y0 + h - 6) for _ in range(20))
        else:
            g += f'<rect x="{x0-22}" y="{y0-22}" width="{w+44}" height="{h+44}" rx="20" fill="#6f747a"/>'
            g += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="16" fill="url(#crust)"/>'
            for _ in range(60):
                x, y = rng.uniform(x0 + 20, x0 + w - 20), rng.uniform(y0 + 20, y0 + h - 20)
                g += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{rng.uniform(8,22):.0f}" ry="{rng.uniform(6,16):.0f}" fill="#c98a3e" opacity=".55"/>'
            g += "".join(f'<path d="M{x} {y0-10}V{y0+h+10}" stroke="#fff" stroke-width="3" opacity=".25"/>' for x in (x0 + w // 3, x0 + 2 * w // 3))

        def inside(rng):
            return (rng.uniform(x0 + 50, x0 + w - 50), rng.uniform(y0 + 50, y0 + h - 50))
        if "sauce-bandes" in tops:
            for yy in (y0 + h * .33, y0 + h * .66):
                g += f'<path d="M{x0+30} {yy:.0f}C{x0+w*.3:.0f} {yy-30:.0f} {x0+w*.6:.0f} {yy+30:.0f} {x0+w-30} {yy:.0f}" stroke="#b5241a" stroke-width="58" stroke-linecap="round" fill="none"/>'
            tops = [t for t in tops if t != "sauce-bandes"]
    else:  # dough
        x0, y0, w, h = 160, 170, 880, 560
        g += f'<rect x="{x0+18}" y="{y0+24}" width="{w}" height="{h}" rx="22" fill="#000" opacity=".25"/>'
        g += f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="22" fill="#c9965a"/><rect x="{x0+16}" y="{y0+16}" width="{w-32}" height="{h-32}" rx="14" fill="#e3b97c"/>'
        for i in range(3):
            g += f'<path d="M{x0+16} {y0+120+i*150}H{x0+w-16}" stroke="#d2a265" stroke-width="3"/>'
        for r_ in range(2):
            for c in range(3):
                x, y = x0 + 170 + c * 270, y0 + 150 + r_ * 260
                g += f'<ellipse cx="{x+10}" cy="{y+18}" rx="112" ry="90" fill="#000" opacity=".12"/><ellipse cx="{x}" cy="{y}" rx="110" ry="92" fill="#f6e3bd"/><ellipse cx="{x-30}" cy="{y-28}" rx="40" ry="22" fill="#fff7e6"/>'
        for _ in range(140):
            g += f'<circle cx="{rng.uniform(x0+20, x0+w-20):.0f}" cy="{rng.uniform(y0+20, y0+h-20):.0f}" r="{rng.uniform(1.5,3.5):.1f}" fill="#fff" opacity=".7"/>'
        inside = None
        tops = []
    for t in tops:
        g += _topping(t, rng, inside)
    defs = ('<defs><radialGradient id="crust" cx="45%" cy="40%" r="65%"><stop offset="70%" stop-color="#f2c27c"/><stop offset="100%" stop-color="#c98a3e"/></radialGradient>'
            '<radialGradient id="sauce" cx="42%" cy="38%" r="70%"><stop offset="0" stop-color="#d9452c"/><stop offset="1" stop-color="#a82a18"/></radialGradient>'
            '<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".28"/></radialGradient></defs>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{defs}{g}</svg>'
