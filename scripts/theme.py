"""Light twins of the dark SVG files, in the light colours of melik.dev.

Everything is drawn once, in the dark colours. write() saves that as name.svg and
the same drawing in light colours as name-light.svg; the README picks one of them
with <picture> and prefers-color-scheme.
"""

import re

LIGHT = {
    "#111113": "#FCFCFD",  # page
    "#18191B": "#F4F5F8",  # surface
    "#1B1E22": "#E8E9EE",  # monitor
    "#22262B": "#E0E2E8",  # bezel
    "#272A2E": "#E4E7F5",  # shadow
    "#363A3F": "#D9D9E0",  # line
    "#43484E": "#B9BBC6",  # desk
    "#59616B": "#A3A6B1",
    "#EDEEF0": "#1C2024",  # text
    "#D5DAE0": "#363A3F",
    "#B0B4BA": "#60646C",  # muted text
    "#A5ADB8": "#8B8D98",
    "#89939F": "#6F7480",
    "#7E8792": "#A9ACB8",
    "#9EB1FF": "#3A5BC7",  # accent
    "#B6C8EC": "#7C95E8",
    "#D0DDF2": "#DCE5FA",
    "#7292BC": "#5B7DB1",
    "#6F9FAF": "#3F8399",
    "#9DBAA5": "#3F7D58",
}


def light(svg):
    def swap(match):
        colour = match.group(0).upper()
        if colour not in LIGHT:
            raise ValueError(f"{colour} has no light colour yet; add it to LIGHT")
        return LIGHT[colour]
    return re.sub(r"#[0-9A-Fa-f]{6}\b", swap, svg)


def write(path, svg):
    """Save both versions. Each file is replaced in one step, so a failure leaves the old one."""
    for target, content in ((path, svg), (path.with_name(f"{path.stem}-light.svg"), light(svg))):
        temporary = target.with_suffix(".tmp")
        temporary.write_text(content, encoding="utf-8")
        temporary.replace(target)
