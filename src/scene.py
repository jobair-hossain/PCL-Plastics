"""The homestead cross-section used by the 'What are you working on?' finder."""
def route(key, d, w=9, water="#38a9e6", pipe="#9aa8b0"):
    return "".join(f'<path class="rp" d="{x}" stroke="{pipe}" stroke-width="{w}"/><path class="rw" d="{x}" stroke="{water}" stroke-width="{w*.45:.1f}"/>' for x in d)
def scene():
    rice = "".join(f'<g transform="translate({x} 352)"><path class="rice" style="animation-delay:-{i*.37:.2f}s" d="M0 0C-1-14-6-22-12-27M0 0C0-16 0-26 1-36M0 0C1-14 7-22 13-26" /></g>' for i, x in enumerate(range(800, 985, 23)))
    slots = "".join(f'<path d="M{x-4} {y}h8"/>' for x in (130, 706) for y in range(486, 536, 8))
    return f'''<svg class="scene" viewBox="0 0 1000 560" role="img" aria-label="" preserveAspectRatio="xMidYMid slice">
<rect width="1000" height="352" fill="#dcebf2"/><circle cx="880" cy="84" r="34" fill="#ffd25e"/>
<path d="M0 300c90-34 170-22 240-6s120-30 230-8 150-26 270-10 180-12 260 2v80H0z" fill="#bcd9c4"/>
<path d="M0 352h1000v80H0z" fill="#b08d63"/><path d="M0 420c160-14 300 14 500 2s330-12 500 2v60H0z" fill="#cdb183"/><path d="M0 474c200 10 340-10 520 0s320 8 480-2v88H0z" fill="#8fcdea"/>
<g fill="#6db8dd"><circle cx="40" cy="512" r="3"/><circle cx="210" cy="530" r="3"/><circle cx="330" cy="506" r="3"/><circle cx="470" cy="536" r="3"/><circle cx="590" cy="512" r="3"/><circle cx="820" cy="528" r="3"/><circle cx="940" cy="506" r="3"/></g>
<path d="M786 342h214v10H786z" fill="#7cc4e4"/><path d="M0 346h786v7H0z" fill="#6a9b57"/>{'<g stroke="#4d9a45" stroke-width="4" fill="none" stroke-linecap="round">'+rice+'</g>'}
<g><path d="M278 128h292v220H278z" fill="#fbf7ee"/><path d="M262 114h324v16H262z" fill="#c9573f"/><path d="M278 232h292v8H278zM430 130h7v102h-7z" fill="#cfc7b6"/>
<path d="M278 128v220M570 128v220" stroke="#cfc7b6" stroke-width="6"/>
<path d="M470 74h72v40h-72z" fill="#1f2f3a"/><path d="M466 68h80v9h-80z" fill="#33485a"/>
<path d="M296 208h70v14c0 8-6 10-14 10h-42c-8 0-14-3-14-10z" fill="#fff" stroke="#b9c4ca" stroke-width="3"/>
<path d="M456 196h40v10c0 7-6 10-20 10s-20-3-20-10z" fill="#fff" stroke="#b9c4ca" stroke-width="3"/><path d="M471 216h10v16h-10z" fill="#e3e8ea"/>
<path d="M298 296h96v52h-96z" fill="#d9a866"/><path d="M292 290h108v8H292z" fill="#8b9aa3"/><path d="M322 298h40v14h-40z" fill="#6f7f88"/>
<path d="M500 270h42v78h-42z" fill="#8a4a35"/><circle cx="534" cy="312" r="3" fill="#f1d9a0"/>
<rect x="384" y="146" width="32" height="42" rx="7" fill="#fff" stroke="#b9c4ca" stroke-width="3"/><circle cx="400" cy="176" r="3.5" fill="#d3151e"/></g>
<g class="route" data-r="supply">{route('supply', ['M506 114V146H446V268H350V284', 'M446 176H476V190', 'M446 146H424'])}<path class="drops" d="M350 288v8M476 192v4"/></g>
<g class="route" data-r="hot">{route('hot', ['M392 190V200H372V150H322V162'], 8, '#ef7b3a', '#e6d3a6')}<path class="drops hot" d="M314 168l-4 34M322 168v34M330 168l4 34"/></g>
<g class="route" data-r="drain">{route('drain', ['M332 234V252H290V388H640', 'M476 232V252H584V388', 'M342 312V388'], 13, '#7fb4c9')}<path d="M632 366h48v46h-48z" fill="#8b9aa3"/><path d="M626 360h60v9h-60z" fill="#6f7f88"/></g>
<g class="route" data-r="well">{route('well', ['M130 334V482'], 11)}<path class="flt" d="M130 480V538"/><g transform="translate(130 340)"><path d="M-9-62H9V8H-9zM9-46H40v14H31v-4H9z" fill="#1566b7"/><path d="M-15-68h30v8h-30zM-17 2h34v9h-34z" fill="#0d4d90"/><path class="hnd" d="M10-92-10-84-30-26" stroke="#1566b7" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M-12-66-10-84M8-90V-66" stroke="#0d4d90" stroke-width="4"/><path class="drops" d="M36-30V4"/><path d="M22 4h28l-4 0-2 0z"/><path d="M23-8h27l-4 20H27z" fill="#c8d2d7"/></g></g>
<g class="route" data-r="field">{route('field', ['M706 330V482', 'M724 312H770V338H800'], 11)}<path class="flt" d="M706 480V538"/><path d="M676 340h66v10h-66z" fill="#6f7f88"/><circle cx="706" cy="314" r="22" fill="#1566b7"/><g class="imp"><path d="M706 299v30M691 314h30M696 304l20 20M716 304l-20 20" stroke="#9fd6f3" stroke-width="3"/></g><circle cx="706" cy="314" r="6" fill="#d3151e"/><path d="M644 304h42v20h-42z" fill="#0d4d90"/><path class="drops" d="M802 340l14 6"/></g>
<g stroke="#0b5c31" stroke-width="2">{slots}</g></svg>'''
