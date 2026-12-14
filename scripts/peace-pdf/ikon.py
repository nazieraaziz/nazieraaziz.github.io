"""Simple line icons (64x64, stroke = currentColor) for the P.E.A.C.E. printable cards."""

def svg(body, size=None):
    s = f' width="{size}" height="{size}"' if size else ''
    return (f'<svg viewBox="0 0 64 64"{s} fill="none" stroke="currentColor" stroke-width="3" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')

DOT = 'fill="currentColor" stroke="none"'

# Emotion faces
WAJAH = {
    'gembira':  f'<circle cx="32" cy="32" r="26"/><circle cx="23" cy="27" r="2.6" {DOT}/><circle cx="41" cy="27" r="2.6" {DOT}/><path d="M21 38q11 11 22 0"/>',
    'sedih':    f'<circle cx="32" cy="32" r="26"/><circle cx="23" cy="28" r="2.6" {DOT}/><circle cx="41" cy="28" r="2.6" {DOT}/><path d="M22 46q10-8 20 0"/><path d="M18 22l7-3M46 22l-7-3"/><path d="M42 33q-2 4 0 6q2-2 0-6z"/>',
    'marah':    f'<circle cx="32" cy="32" r="26"/><path d="M17 20l10 5M47 20l-10 5"/><circle cx="23" cy="30" r="2.6" {DOT}/><circle cx="41" cy="30" r="2.6" {DOT}/><path d="M22 45h20"/>',
    'takut':    f'<circle cx="32" cy="32" r="26"/><path d="M18 21l7 2M46 21l-7 2"/><circle cx="23" cy="29" r="3.6"/><circle cx="41" cy="29" r="3.6"/><path d="M24 44q2-4 4 0t4 0t4 0t4 0"/>',
    'terkejut': f'<circle cx="32" cy="32" r="26"/><path d="M18 18q5-3 10 0M36 18q5-3 10 0"/><circle cx="23" cy="27" r="3.6"/><circle cx="41" cy="27" r="3.6"/><ellipse cx="32" cy="43" rx="5" ry="6"/>',
    'penat':    f'<circle cx="32" cy="32" r="26"/><path d="M18 29h10M36 29h10"/><path d="M26 43q6-3 12 0"/><path d="M45 13h6l-6 6h6"/>',
    'risau':    f'<circle cx="32" cy="32" r="26"/><path d="M18 22l8-2M46 22l-8-2"/><circle cx="23" cy="29" r="2.6" {DOT}/><circle cx="41" cy="29" r="2.6" {DOT}/><path d="M22 44q5-4 10 0t10 0"/>',
    'tenang':   f'<circle cx="32" cy="32" r="26"/><path d="M19 29q4 4 8 0M37 29q4 4 8 0"/><path d="M25 40q7 5 14 0"/>',
}

# Calm and movement activities
AKTIVITI = {
    'lompat':   '<circle cx="32" cy="12" r="5"/><path d="M32 17v18M32 22l-10-6M32 22l10-6M32 35l-8 10M32 35l8 10"/><path d="M14 56h36" stroke-dasharray="3 5"/>',
    'peluk':    '<rect x="14" y="22" width="36" height="24" rx="10"/><path d="M22 46v6M42 46v6"/><path d="M8 30q6 6 6 0M56 30q-6 6-6 0"/>',
    'buih':     '<circle cx="24" cy="26" r="10"/><circle cx="44" cy="18" r="6"/><circle cx="46" cy="38" r="8"/><path d="M14 54l8-12"/><circle cx="24" cy="38" r="3"/><path d="M20 23q2-4 6-4"/>',
    'buku':     '<path d="M8 16q12-6 24 2q12-8 24-2v34q-12-6-24 2q-12-8-24-2z"/><path d="M32 18v34"/>',
    'muzik':    '<path d="M24 46V16l24-6v30"/><circle cx="18" cy="46" r="6"/><circle cx="42" cy="40" r="6"/>',
    'sudut':    '<path d="M8 54V14l20 10v30M28 54h28"/><rect x="32" y="40" width="20" height="10" rx="4"/><circle cx="18" cy="32" r="2"/>',
    'tolak':    '<path d="M52 8v48"/><circle cx="22" cy="14" r="5"/><path d="M24 20l6 14-8 20M30 34l-14 4M26 26l20 0"/>',
    'jalan':    '<circle cx="30" cy="10" r="5"/><path d="M30 16l-4 18 8 20M28 24l-10 8M28 24l10 6M26 34l-8 20"/>',
    'picit':    '<circle cx="34" cy="30" r="12"/><path d="M12 40q4-14 16-18M18 46q14 6 28-2"/><path d="M28 26h.01M38 34h.01M36 24h.01"/>',
    'fonkepala':'<path d="M12 40V32a20 20 0 0 1 40 0v8"/><rect x="8" y="36" width="10" height="16" rx="4"/><rect x="46" y="36" width="10" height="16" rx="4"/>',
    'minum':    '<path d="M18 10h28l-4 44H22z"/><path d="M20 26h24"/><path d="M38 4l-4 22"/>',
    'rehat':    '<circle cx="32" cy="32" r="24"/><path d="M32 18v14l9 6"/>',
}

# Daily routine
RUTIN = {
    'bangun':   '<path d="M6 44h52M10 44V28h44v16M10 52v-8M54 52v-8"/><circle cx="20" cy="22" r="5"/><path d="M44 8l4 4M50 6v5M54 12h-5"/>',
    'tandas':   '<path d="M18 10h20v16H18z"/><path d="M12 26h34q0 14-12 18v10H24V44q-12-4-12-18z"/>',
    'mandi':    '<path d="M8 32h48v6a12 12 0 0 1-12 12H20A12 12 0 0 1 8 38z"/><path d="M14 32V14a6 6 0 0 1 12 0"/><path d="M30 18v2M34 22v2M30 26v2"/><path d="M18 50l-2 6M46 50l2 6"/>',
    'gigi':     '<path d="M10 40l30-30 6 6-30 30z"/><path d="M36 14l6 6M32 18l6 6M28 22l6 6"/><path d="M14 54h12"/>',
    'baju':     '<path d="M22 8l-14 8 6 12 6-4v32h24V24l6 4 6-12-14-8q-4 6-10 6t-10-6z"/>',
    'makan':    '<circle cx="32" cy="34" r="16"/><circle cx="32" cy="34" r="9"/><path d="M8 12v16M8 20h4M12 12v16M10 28v24"/><path d="M56 12q-6 6-6 16h6v24"/>',
    'tadika':   '<path d="M8 28L32 10l24 18"/><path d="M14 24v30h36V24"/><path d="M26 54V40h12v14"/><path d="M32 18v6"/>',
    'main':     '<rect x="10" y="34" width="18" height="18" rx="3"/><rect x="36" y="34" width="18" height="18" rx="3"/><rect x="23" y="14" width="18" height="18" rx="3"/>',
    'kereta':   '<path d="M8 40V30l8-12h28l10 12h2v10z"/><circle cx="20" cy="42" r="6"/><circle cx="46" cy="42" r="6"/><path d="M18 30h32"/>',
    'kedai':    '<path d="M8 12h8l6 30h28l6-20H18"/><circle cx="26" cy="50" r="4"/><circle cx="46" cy="50" r="4"/>',
    'tidur':    '<path d="M44 8a22 22 0 1 0 12 36A18 18 0 0 1 44 8z"/><path d="M18 14h8l-8 8h8"/>',
    'rehat':    AKTIVITI['rehat'],
}
