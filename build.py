#!/usr/bin/env python3
"""Fill src/theme.json with each accent from palette.json, and write the themes and their package.json entries."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent

# The kinds of token a language server reports. No two may look the same, except structs, which look like classes on purpose,
# and operators, which read as plain text.
KINDS = """namespace class enum interface typeParameter type parameter variable property enumMember decorator event
function method macro label comment string keyword modifier number regexp""".split()

# Backgrounds that code can sit on, and the least WCAG contrast every kind of token must keep there.
BACKGROUNDS = {
    "editor.background": 4.5,
    "editor.lineHighlightBackground": 4.5,
    "diffEditor.insertedLineBackground": 4.5,
    "diffEditor.removedLineBackground": 4.5,
    "diffEditor.insertedTextBackground": 4,
    "diffEditor.removedTextBackground": 4,
    "editor.selectionBackground": 4,
    "editor.findMatchBackground": 3.5,
    "editor.findMatchHighlightBackground": 4,
}


def blend(hex_color, page):
    """The color seen when a hex, possibly with transparency, lies over the page."""
    channels = [int(hex_color[i : i + 2], 16) / 255 for i in range(1, len(hex_color), 2)]
    alpha = channels.pop() if len(channels) == 4 else 1
    return [c * alpha + p * (1 - alpha) for c, p in zip(channels, page)]


def contrast(a, b):
    def luminance(rgb):
        r, g, b = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    low, high = sorted((luminance(a), luminance(b)))
    return (high + 0.05) / (low + 0.05)


def check(name, theme):
    page = blend(theme["colors"]["editor.background"], [0, 0, 0])
    looks = {}
    for kind in KINDS:
        look = theme["semanticTokenColors"][kind]
        twin = looks.setdefault(json.dumps(look), kind)
        if twin != kind:
            raise SystemExit(f"{name}: {kind} looks the same as {twin}")
        for background, least in BACKGROUNDS.items():
            ratio = contrast(blend(look["foreground"], page), blend(theme["colors"][background], page))
            if ratio < least:
                raise SystemExit(f"{name}: {kind} is only {ratio:.2f}:1 on {background}, below {least}")


palette = json.loads((ROOT / "palette.json").read_text())
roles = json.loads((ROOT / "src/roles.json").read_text())
template = (ROOT / "src/theme.json").read_text()
grays = {f"gray-{step}": color["hex"] for step, color in palette["gray"].items()}
(ROOT / "themes").mkdir(exist_ok=True)

themes = []
for accent, modes in palette["accent"].items():
    for mode, shades in modes.items():
        colors = grays | {name: color["hex"] for name, color in shades.items()}
        colors |= {name: color[mode]["hex"] for name, color in palette["signal"].items()}
        colors["highlight"] = palette["highlight"][mode]["hex"]
        # A role names another color, or is a hex of its own.
        colors |= {role: colors.get(value, value) for role, value in roles[mode].items()}
        name = f"Knurl {accent.title()} {mode.title()}"
        theme = json.loads(re.sub(r"\{([a-z0-9-]+)\}", lambda match: colors[match[1]], template))
        check(name, theme)
        path = f"themes/knurl-{accent}-{mode}.json"
        header = {"$schema": "vscode://schemas/color-theme", "name": name, "type": mode}
        (ROOT / path).write_text(json.dumps(header | theme, indent="\t") + "\n")
        themes.append({"label": name, "uiTheme": "vs" if mode == "light" else "vs-dark", "path": f"./{path}"})

package_path = ROOT / "package.json"
package = json.loads(package_path.read_text())
package["contributes"] = {"themes": themes}
package_path.write_text(json.dumps(package, indent="\t", ensure_ascii=False) + "\n")
print(f"{len(themes)} themes")
