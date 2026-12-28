"""The shop's icon set, drawn in the same ink outline as Happy the cat.

One 24-unit grid, one stroke, round joins. `stroke` follows the text colour and
the bodies are filled with `--icon-fill` (white unless a rule says otherwise),
so an icon works on any of the category colours. Emoji were here before: they
look different on every phone and match nothing else on the page.

`Category.glyph` stores one of the first eight names; see `Category.Icon`.
"""

_DOT = 'fill="currentColor" stroke="none"'

ICONS = {
    # shelves
    "blocks": '<rect x="8" y="3" width="8" height="8" rx="1.5"/><rect x="3" y="13" width="8" height="8" rx="1.5"/><rect x="13" y="13" width="8" height="8" rx="1.5"/>',
    "car": '<path d="M2.5 17v-4l3-1.5L8 6.5h7l3.5 5 3 1.5v4z"/><path d="M6 11.5h12"/><circle cx="7.5" cy="17" r="2.5"/><circle cx="16.5" cy="17" r="2.5"/>',
    "bear": f'<circle cx="6" cy="7" r="3"/><circle cx="18" cy="7" r="3"/><circle cx="12" cy="13" r="8"/><ellipse cx="12" cy="16" rx="3" ry="2.2"/><circle cx="9" cy="11.5" r="1.2" {_DOT}/><circle cx="15" cy="11.5" r="1.2" {_DOT}/>',
    "kite": '<path d="M12 2l7 8-7 8-7-8z"/><path d="M12 2v16M5 10h14"/><path d="M12 18c0 3 4 1 4 4" fill="none"/>',
    "puzzle": '<path d="M4 8h4a2.5 2.5 0 1 1 5 0h4v4a2.5 2.5 0 1 1 0 5v4H4z"/>',
    "ball": '<circle cx="12" cy="12" r="9"/><path d="M12 3c-5 5-5 13 0 18M12 3c5 5 5 13 0 18" fill="none"/>',
    "train": '<path d="M3 17V6h7v5h8a3 3 0 0 1 3 3v3z"/><path d="M14 11V7h3v4"/><circle cx="7" cy="18" r="2.5"/><circle cx="16" cy="18" r="2.5"/>',
    "crayon": '<path d="M4 20l1-5L16 4l4 4L9 19z"/><path d="M13 7l4 4"/>',
    # everything else
    "box": '<path d="M3 8l9-4 9 4v9l-9 4-9-4z"/><path d="M3 8l9 4 9-4M12 12v9" fill="none"/>',
    "truck": '<path d="M2 6h11v11H2z"/><path d="M13 10h5l4 4v3h-9z"/><circle cx="7" cy="18" r="2.2"/><circle cx="17" cy="18" r="2.2"/>',
    "shelves": '<path d="M4 3v18M20 3v18M4 10h16M4 18h16"/><rect x="7" y="5" width="5" height="5"/><circle cx="15" cy="15.5" r="2.5"/>',
    "person": '<circle cx="12" cy="8" r="4"/><path d="M4 21c0-5 4-7 8-7s8 2 8 7z"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5" fill="none"/>',
}
FALLBACK = "box"
