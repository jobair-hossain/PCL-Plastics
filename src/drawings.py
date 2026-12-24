"""Dimension drawings of the PCL fittings, redrawn from the printed catalogue. Lines take the text colour of the page."""
def _t(x, y, s): return f'<text x="{x}" y="{y}">{s}</text>'
def dim(x1, y1, x2, y2, lab, dash=False):
    return f'<path class="d" d="M{x1} {y1}L{x2} {y2}"/><circle cx="{x1}" cy="{y1}" r="3.2"/><circle cx="{x2}" cy="{y2}" r="3.2"/>' + _t((x1+x2)/2, (y1+y2)/2+5, lab)
def sv(cx, y, s):      # vertical socket: mouth at y, s = 1 opens upwards, -1 downwards
    a, b = sorted((y, y+46*s)); r = "".join(f'<rect x="{cx-41}" y="{min(y+k*s, y+(k+6)*s)}" width="82" height="6"/>' for k in (0, 11))
    return f'<rect x="{cx-36}" y="{a}" width="72" height="46"/>{r}'
def sh(x, cy, s):      # horizontal socket: mouth at x, s = -1 opens to the right, 1 to the left
    a = min(x, x+46*s); r = "".join(f'<rect x="{min(x+k*s, x+(k+6)*s)}" y="{cy-41}" width="6" height="82"/>' for k in (0, 11))
    return f'<rect x="{a}" y="{cy-36}" width="46" height="72"/>{r}'
def _bend(a, b, door=""):
    o = '<path d="M79 204A165 145 0 0 1 244 59V121A103 83 0 0 0 141 204Z"/>'
    if door == "back": o = '<g transform="translate(127 101) rotate(-45)"><rect x="-32" y="-30" width="64" height="40"/><rect x="-39" y="-42" width="78" height="13"/></g>' + o
    if door == "side": o += '<circle class="o" cx="149" cy="123" r="37"/><circle class="o" cx="149" cy="123" r="31"/>'
    return o + sv(110, 250, -1) + sh(290, 90, -1) + '<path class="c" d="M110 14V258M30 90H300"/>' + dim(110, 20, 290, 20, a) + dim(34, 90, 34, 250, b) + dim(124, 204, 124, 250, "H1") + dim(244, 104, 290, 104, "H1")
def _tee(left="", door=False):
    c = 170; o = f'<rect x="{c-31}" y="70" width="62" height="134"/><path d="M201 76Q206 97 236 97V159Q206 160 201 196"/>'
    if left == "door": o += '<rect x="117" y="96" width="22" height="64"/><rect x="106" y="88" width="12" height="80"/>'
    if left == "socket": o += '<path d="M139 76Q134 97 104 97V159Q134 160 139 196"/>' + sh(58, 128, 1)
    if door: o += f'<circle class="o" cx="{c}" cy="128" r="39"/><circle class="o" cx="{c}" cy="128" r="33"/>' + "".join(f'<circle class="o" cx="{c+x}" cy="{128+y}" r="3"/>' for x in (-18, 18) for y in (-18, 18))
    return o + sv(c, 24, 1) + sv(c, 250, -1) + sh(282, 128, -1) + f'<path class="c" d="M{c} 14V260M30 128H296"/>' + dim(14, 24, 14, 250, "L1") + dim(38, 128, 38, 250, "L2") + dim(c, 146, 282, 146, "L3") + dim(188, 24, 188, 70, "H1") + dim(188, 204, 188, 250, "H1") + dim(236, 110, 282, 110, "H1")
def _y():
    b = '<g transform="translate(130 180) rotate(-45)"><path d="M16 28H111V-28H72"/><rect x="111" y="-36" width="46" height="72"/><rect x="151" y="-41" width="6" height="82"/><rect x="140" y="-41" width="6" height="82"/><path class="c" d="M0 0H166"/><path class="d" d="M111 14H157"/><circle cx="111" cy="14" r="3.2"/><circle cx="157" cy="14" r="3.2"/><text x="134" y="19">H1</text></g>'
    return b + '<rect x="99" y="70" width="62" height="134"/><circle class="o" cx="130" cy="135" r="20"/><circle class="o" cx="130" cy="135" r="15"/>' + sv(130, 24, 1) + sv(130, 250, -1) + '<path class="c" d="M130 14V260M40 135H112M62 180H150M241 69H306"/>' + dim(12, 24, 12, 250, "L1") + dim(42, 135, 42, 250, "S3") + dim(68, 180, 68, 250, "S2") + dim(300, 69, 300, 250, "S1") + dim(147, 24, 147, 70, "H1") + dim(147, 204, 147, 250, "H1")
DRAW = {"plain-bend": lambda: _bend("L2", "L1"), "door-bend": lambda: _bend("S1", "S2", "back"), "side-door-bend": lambda: _bend("L2", "L1", "side"),
        "door-tee": lambda: _tee("door"), "side-door-tee": lambda: _tee("", True), "cross-door-tee": lambda: _tee("socket", True), "y-junction": _y}
def drawing(k, label): return f'<svg class="draw" viewBox="0 0 320 268" role="img" aria-label="{label}">{DRAW[k]()}</svg>'
