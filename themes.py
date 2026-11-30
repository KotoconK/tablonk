"""Temas de TablonK Advance: Claro, Crepusculo (intermedio), Terracota y Oscuro.

Cada paleta define los mismos colores. 'dark' indica si el fondo es oscuro
(se usa para mezclar colores) y 'on_accent' el color del texto sobre el
color de acento.
"""

THEME_ORDER = ("light", "terracotta", "dusk", "dark")

PALETTES = {
    "light": {
        "label": "Claro",
        "dark": False,
        "app_bg": "#F5F0E8",
        "titlebar_bg": "#EDE6DB",
        "toolbar_bg": "#F0E9DF",
        "board_bg": "#EEE7DC",
        "canvas_bg": "#FBF8F3",
        "grid": "#EDE5D9",
        "text": "#3A312B",
        "muted_text": "#85766A",
        "button_bg": "#FFFCF7",
        "button_hover": "#E9E0D3",
        "accent": "#5F8069",
        "on_accent": "#FFFFFF",
        "border": "#E0D5C6",
        "close_hover": "#D9534F",
        "danger": "#B5543C",
    },
    "terracotta": {
        "label": "Terracota",
        "dark": False,
        "app_bg": "#F2E2D3",
        "titlebar_bg": "#E8D0BC",
        "toolbar_bg": "#EDD9C7",
        "board_bg": "#EFDCCB",
        "canvas_bg": "#F8EDE2",
        "grid": "#EBD5C2",
        "text": "#4B2A1D",
        "muted_text": "#8E5F4B",
        "button_bg": "#FBF2E9",
        "button_hover": "#E7CBB4",
        "accent": "#B4552F",
        "on_accent": "#FFF8F2",
        "border": "#DDBEA6",
        "close_hover": "#C0392B",
        "danger": "#A3361F",
    },
    "dusk": {
        "label": "Crepúsculo",
        "dark": True,
        "app_bg": "#4A4451",
        "titlebar_bg": "#413B47",
        "toolbar_bg": "#46404D",
        "board_bg": "#3F3945",
        "canvas_bg": "#443E4A",
        "grid": "#4D4654",
        "text": "#F4EDF1",
        "muted_text": "#C2B6C4",
        "button_bg": "#5A5361",
        "button_hover": "#685F70",
        "accent": "#F2AE8A",
        "on_accent": "#33262E",
        "border": "#5F5767",
        "close_hover": "#E0606C",
        "danger": "#F49A8C",
    },
    "dark": {
        "label": "Oscuro",
        "dark": True,
        "app_bg": "#1E1B19",
        "titlebar_bg": "#191715",
        "toolbar_bg": "#24201E",
        "board_bg": "#191716",
        "canvas_bg": "#201D1B",
        "grid": "#2B2623",
        "text": "#EFE6DC",
        "muted_text": "#A3968A",
        "button_bg": "#2E2926",
        "button_hover": "#3B3431",
        "accent": "#A98DEB",
        "on_accent": "#1E1630",
        "border": "#38312D",
        "close_hover": "#E05260",
        "danger": "#E8897C",
    },
}


def valid(theme):
    return theme if theme in PALETTES else "light"
