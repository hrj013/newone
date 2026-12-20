"""도트 그래픽 도우미: 문자 격자를 SVG 픽셀아트로 바꿔 줍니다."""

PALETTE_BASE = {
    "S": "#f2d9a0",  # 모래
    "B": "#a9744f",  # 흙
    "W": "#fff7e0",  # 크림색
    "K": "#2b2d42",  # 진한 선
}

# 7x7 엠블럼 (A = 환경별 포인트 색)
EMBLEMS = {
    "house": ["...A...", "..AAA..", ".AAAAA.", "AAAAAAA", ".WWAWW.", ".WWAWW.", ".WWAWW."],
    "drop": ["...A...", "..AAA..", "..AAA..", ".AAAAA.", ".AWAAA.", ".AAAAA.", "..AAA.."],
    "shirt": ["AA...AA", "AAAAAAA", "AAAAAAA", ".AAAAA.", ".AAAAA.", ".AAAAA.", ".AAAAA."],
    "cross": ["..AAA..", "..AAA..", "AAAAAAA", "AAAAAAA", "AAAAAAA", "..AAA..", "..AAA.."],
    "gear": ["...A...", ".A.A.A.", "..AAA..", "AAA.AAA", "..AAA..", ".A.A.A.", "...A..."],
    "flask": ["..AAA..", "...A...", "...A...", "..AAA..", ".AAAAA.", "AAWAAAA", "AAAAAAA"],
    "cow": ["A.....A", "AA...AA", ".AAAAA.", ".AWAWA.", ".AAAAA.", "..AWA..", "..AAA.."],
    "anchor": ["...A...", "..AAA..", "...A...", "AAAAAAA", "...A...", "A..A..A", ".AAAAA."],
    "chip": [".A.A.A.", "AAAAAAA", ".AWWWA.", "AAWWWAA", ".AWWWA.", "AAAAAAA", ".A.A.A."],
    "car": ["..AAA..", ".AAAAA.", "AAAAAAA", "AWAAAWA", "AAAAAAA", ".K...K.", "......."],
    "sun": ["A..A..A", ".A.A.A.", "..AAA..", "AAAAAAA", "..AAA..", ".A.A.A.", "A..A..A"],
    "building": [".AAAAA.", ".AWAWA.", ".AAAAA.", ".AWAWA.", ".AAAAA.", ".AWAWA.", ".AAWAA."],
}

ISLAND = [
    "......GGGGGGGG......",
    "....GGGGGGGGGGGG....",
    "..SGGGGGGGGGGGGGGS..",
    ".SSGGGGGGGGGGGGGGSS.",
    "SSSSGGGGGGGGGGGGSSSS",
    ".SSSSSSSSSSSSSSSSSS.",
    "..BBBBBBBBBBBBBBBB..",
    "....BBBBBBBBBBBB....",
]

SCIENTIST = [
    "...HHHH...",
    "..HHHHHH..",
    "..HSSSSH..",
    "..SKSSKS..",
    "..SSSSSS..",
    "...SRRS...",
    "..WWWWWW..",
    ".WWWWWWWW.",
    ".WWBWWBWW.",
    "SWWWWWWWWS",
    "..WWWWWW..",
    "..WWWWWW..",
    "..PP..PP..",
    "..PP..PP..",
]
SCIENTIST_PAL = {"H": "#5b3a29", "S": "#ffd9b3", "K": "#2b2d42", "R": "#ff8fa3",
                 "W": "#f4f6ff", "B": "#7ea8ff", "P": "#3d4a7a"}

BEAD = [
    "...KKK...",
    "..KBBBK..",
    ".KBWBBBK.",
    ".KBWBBBK.",
    ".KBBBBBK.",
    ".KBBBBBK.",
    "..KBBBK..",
    "...KKK...",
]
BEAD_PAL = {"K": "#7a3b5a", "B": "#ff8fa3", "W": "#ffffff"}


def svg(rows, palette, scale=8):
    """문자 격자 -> 선명한 픽셀 SVG (가로로 같은 색은 한 줄로 합쳐서 가볍게)."""
    h = len(rows)
    w = max(len(r) for r in rows)
    rects = []
    for y, row in enumerate(rows):
        x = 0
        while x < len(row):
            c = row[x]
            if palette.get(c):
                x2 = x
                while x2 + 1 < len(row) and row[x2 + 1] == c:
                    x2 += 1
                rects.append(
                    f'<rect x="{x}" y="{y}" width="{x2 - x + 1}" height="1" fill="{palette[c]}"/>'
                )
                x = x2 + 1
            else:
                x += 1
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
        f'width="{w * scale}" height="{h * scale}" shape-rendering="crispEdges" '
        f'style="max-width:100%;height:auto">{"".join(rects)}</svg>'
    )


def island(emblem_key, grass, accent, scale=7):
    W, H, top = 20, 13, 5
    canvas = [["."] * W for _ in range(H)]
    for r, row in enumerate(ISLAND):
        for c, ch in enumerate(row):
            canvas[top + r][c] = ch
    for r, row in enumerate(EMBLEMS[emblem_key]):
        for c, ch in enumerate(row):
            if ch != ".":
                canvas[r][6 + c] = ch
    rows = ["".join(r) for r in canvas]
    pal = dict(PALETTE_BASE)
    pal["G"] = grass
    pal["A"] = accent
    return svg(rows, pal, scale)


def scientist(scale=8):
    return svg(SCIENTIST, SCIENTIST_PAL, scale)


def bead(scale=6):
    return svg(BEAD, BEAD_PAL, scale)
