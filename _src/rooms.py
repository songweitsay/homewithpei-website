"""Line drawings for Redesign A, in the logo's hand: blue round-capped strokes,
an orange grown-up, a yellow child, a red heart balloon marked 陪. viewBox 0 0 180 120, floor at y=112."""


def fig(x, y, c, s=1.0, arms="M-5-26-19-42M5-26 19-42", legs="M-5 4-8 28M5 4 8 28"):
    return (f'<g transform="translate({x} {y}) scale({s})" stroke="{c}" fill="none" stroke-linecap="round">'
            f'<circle cy="-50" r="11.5" fill="{c}" stroke="none"/><path d="M0-27V2" stroke-width="19"/>'
            f'<path d="{arms}" stroke-width="7.5"/><path d="{legs}" stroke-width="8.5"/></g>')


O, Y, B, S, R, G = "#f08a24", "#f9c22e", "#1f448f", "#e6eef9", "#c8202b", "#7a9a2b"
DOWN = "M-5-26-15-6M5-26 15-6"
REACH = "M-5-26-15-6M5-24 24-20"
SIT = "M-4 4 16 6 17 28M4 4 22 8 23 28"


def svg(inner, cls="room-art"):
    return (f'<svg class="{cls}" viewBox="0 0 180 120" aria-hidden="true" focusable="false">'
            f'<g fill="none" stroke="{B}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">{inner}</g></svg>')


def heart(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 14C-22 0-18-18-7-16-3-15 0-11 0-9 0-11 3-15 7-16 18-18 22 0 0 14Z" fill="{R}" stroke="none"/>'
            f'<text y="3" text-anchor="middle" font-size="13" font-weight="700" fill="#fff" stroke="none" font-family="Noto Sans TC,sans-serif">陪</text></g>')


ART = {
    "door": svg(f'<path d="M112 112V34a6 6 0 0 1 6-6h34a6 6 0 0 1 6 6v78" fill="#fff"/><circle cx="148" cy="74" r="2.6" fill="{B}" stroke="none"/>'
                f'<path d="M122 42h26v20h-26z" fill="{S}"/>' + fig(38, 84, O, .95, "M-5-26-15-4M5-26 20-2") + fig(78, 94, Y, .64, "M-5-26-20-18M5-26 14-6")
                + f'<path d="M84 72h9v16h-9z" fill="{R}" stroke="none"/><path d="M168 112V92M168 100c-9-2-10-9-10-9s9 0 10 9ZM168 96c8-2 9-9 9-9s-8 0-9 9Z" stroke="{G}"/>'),
    "kitchen": svg(f'<path d="M90 0v16M72 34c2-12 9-18 18-18s16 6 18 18z" fill="{Y}"/>' + fig(90, 78, Y, .7, "M-5-26-22-14M5-26 22-14", "M0 0")
                   + f'<path d="M34 80h112v6H34z" fill="#fff"/><path d="M46 86v26M134 86v26"/><path d="M48 68h28c0 8-6 12-14 12s-14-4-14-12Z" fill="{R}" stroke="{R}"/><path d="M58 64l18-18M63 65l20-15"/>'
                   f'<path d="M108 68h26c0 8-5 12-13 12s-13-4-13-12Z" fill="{S}"/><path d="M115 62c0-4 4-4 4-8M125 62c0-4 4-4 4-8" stroke-width="2.5"/>'),
    "bath": svg(fig(92, 92, Y, .72, "M-5-26-20-40M5-26 20-40", "M0 0")
                + f'<path d="M36 70h112c0 22-8 34-24 34H60c-16 0-24-12-24-34Z" fill="#fff"/><path d="M30 70h124M58 104l-4 8M126 104l4 8M44 70V42c0-8 12-8 12 0"/>'
                f'<g fill="{S}" stroke-width="2.5"><circle cx="72" cy="64" r="7"/><circle cx="116" cy="62" r="9"/><circle cx="130" cy="66" r="5"/><circle cx="62" cy="68" r="5"/><circle cx="138" cy="40" r="4"/></g>'),
    "bedroom": svg(f'<path d="M118 12h38v34h-38z" fill="{S}"/><path d="M143 20a9 9 0 1 0 6 14 10 10 0 0 1-6-14Z" fill="{Y}" stroke="none"/>'
                   f'<path d="M22 112V56M22 90h136M158 112V78" /><rect x="28" y="70" width="36" height="20" rx="8" fill="#fff"/><circle cx="56" cy="68" r="11" fill="{Y}" stroke="none"/>'
                   f'<path d="M64 90V80c0-6 5-10 12-10h72c6 0 10 4 10 10v10Z" fill="{R}" stroke="{R}"/><path d="M84 70v20M108 70v20M132 70v20" stroke="#fff" stroke-width="2.5"/>'),
    "desk": svg(fig(56, 86, Y, .74, "M-5-26-14-8M5-26 32-14", SIT) + f'<path d="M34 92h44M40 92v20M72 92v20"/><path d="M74 74h92v6H74z" fill="#fff"/><path d="M84 80v32M156 80v32"/>'
                f'<path d="M150 74V44l-16-12" /><path d="M122 38l14-12 6 12z" fill="{Y}"/><path d="M92 12h22v30H92zM118 12h0" fill="#fff" stroke-width="2.5"/>'
                f'<g stroke="none" fill="{B}" font-weight="700" text-anchor="middle"><text x="103" y="25" font-size="12" font-family="Andika,sans-serif">Aa</text><text x="103" y="39" font-size="12" font-family="Noto Sans TC,sans-serif">家</text></g>'
                f'<path d="M94 72l34-1" stroke="{S}" stroke-width="5"/><path d="M82 72l8-16" stroke="{O}" stroke-width="4"/>'),
    "play": svg(fig(62, 84, Y, .86) + f'<circle cx="62" cy="14" r="0"/><circle cx="106" cy="38" r="13" fill="{O}" stroke="none"/><path d="M93 38h26M106 25c6 8 6 18 0 26" stroke="#fff" stroke-width="2.5"/>'
                f'<path d="M116 92h20v20h-20z" fill="{R}" stroke="none"/><path d="M138 92h20v20h-20z" fill="{Y}" stroke="none"/><path d="M127 70h20v20h-20z" fill="{B}" stroke="none"/>'),
    "living": svg(f'<path d="M24 112V74c0-8 10-8 12 0v12h92V74c2-8 12-8 12 0v38Z" fill="{S}"/><path d="M36 86V62c0-6 4-10 10-10h72c6 0 10 4 10 10v24" fill="#fff"/><path d="M24 104h116"/>'
                  + fig(68, 88, O, .84, "M-5-26-16-8M5-26 26-14", "M-4 4-5 20M5 4 6 20") + fig(104, 92, Y, .62, "M-5-26-14-8M5-26 24-44", "M-4 4-5 18M5 4 6 18")
                  + f'<path d="M119 64c6-10 22-12 26-26" stroke-width="2"/>' + heart(146, 24, 1.15)),
    "teen": svg(f'<path d="M14 16h44v36H14zM14 26h44M28 16v36M43 16v36M14 39h44" fill="#fff" stroke-width="2.5"/><path d="M30 28h11v9H30z" fill="{R}" stroke="none"/>'
                f'<circle cx="152" cy="30" r="15" fill="#fff"/><path d="M152 20v10l7 5" stroke-width="2.5"/>' + fig(92, 82, G, 1.0, "M-5-26-16-4M5-26 18-18")
                + f'<path d="M72 54c-9 2-10 8-10 26h12z" fill="{B}" stroke="none"/><rect x="106" y="54" width="10" height="15" rx="2" fill="{Y}" stroke-width="2.5"/><path d="M130 82h32l4 30h-40z" fill="#fff"/><path d="M139 88V78c0-9 14-9 14 0v10"/>'),
}
