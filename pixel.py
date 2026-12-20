"""일러스트 모음: 깔끔한 플랫 2D 벡터 (사무실 배경, 마스코트, 마을 아이콘, 공정 아이콘)."""
import base64

INK = "#5a4636"
S = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
S2 = f'stroke="{INK}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"'
EYE = "#4a3a2d"


def svg(w, h, body, style="width:100%;height:auto;display:block"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" '
            f'style="{style}">{body}</svg>')


def face(cx, cy, s=1.0, blush=True, eye=EYE):
    g = f'<g transform="translate({cx},{cy}) scale({s})">'
    g += f'<ellipse cx="-9" cy="0" rx="3.6" ry="4.6" fill="{eye}"/><ellipse cx="9" cy="0" rx="3.6" ry="4.6" fill="{eye}"/>'
    g += '<circle cx="-8" cy="-1.8" r="1.3" fill="#fff"/><circle cx="10" cy="-1.8" r="1.3" fill="#fff"/>'
    if blush:
        g += ('<ellipse cx="-18" cy="7" rx="5" ry="3" fill="#ff8aa0" opacity=".55"/>'
              '<ellipse cx="18" cy="7" rx="5" ry="3" fill="#ff8aa0" opacity=".55"/>')
    g += f'<path d="M-4.5 7 Q0 12.5 4.5 7" fill="none" stroke="{eye}" stroke-width="2.6" stroke-linecap="round"/></g>'
    return g


# ------------------------------------------------------------------ 마스코트 "광이"
def mascot(x=0, y=0, s=1.0, wave=False):
    g = f'<g transform="translate({x},{y}) scale({s})">'
    g += '<ellipse cx="0" cy="2" rx="38" ry="7" fill="#000" opacity=".12"/>'
    g += f'<ellipse cx="-17" cy="-5" rx="13" ry="8" fill="#ff8aa0" {S}/>'
    g += f'<ellipse cx="17" cy="-5" rx="13" ry="8" fill="#ff8aa0" {S}/>'
    g += f'<circle cx="-47" cy="-40" r="10" fill="#ff8aa0" {S}/>'
    if wave:
        g += f'<circle cx="49" cy="-82" r="10" fill="#ff8aa0" {S}/>'
    else:
        g += f'<circle cx="47" cy="-40" r="10" fill="#ff8aa0" {S}/>'
    g += f'<path d="M0 -98 L0 -108" {S}/>'
    g += f'<path d="M0 -122 L4 -112 L14 -108 L4 -104 L0 -94 L-4 -104 L-14 -108 L-4 -112 Z" fill="#ffd35c" {S2}/>'
    g += f'<circle cx="0" cy="-52" r="46" fill="#ffa7b8" {S}/>'
    g += '<ellipse cx="-17" cy="-78" rx="13" ry="7" fill="#fff" opacity=".6" transform="rotate(-28 -17 -78)"/>'
    g += face(0, -50, 1.25)
    g += '</g>'
    return g


def mascot_avatar():
    body = mascot(60, 112, 1.0)
    return svg(120, 124, f'<g transform="translate(0,4)">{body}</g>', "width:100%;height:auto;display:block")


# ------------------------------------------------------------------ 사무실 장면
def office_scene(desk=True, with_mascot=True, W=900, H=430):
    fy = 330
    b = ""
    b += f'<rect width="{W}" height="{fy}" fill="#fff3dc"/>'
    for x in range(0, W, 60):
        b += f'<rect x="{x}" y="0" width="30" height="{fy}" fill="#ffedcc"/>'
    b += f'<rect y="{fy - 70}" width="{W}" height="70" fill="#fbe7c2"/><rect y="{fy - 74}" width="{W}" height="6" fill="#e9cf9c"/>'
    b += f'<rect y="{fy - 12}" width="{W}" height="12" fill="#e5c68f"/>'
    b += f'<rect y="{fy}" width="{W}" height="{H - fy}" fill="#ecc994"/>'
    for yy in (fy + 28, fy + 62):
        b += f'<rect y="{yy}" width="{W}" height="3" fill="#dfb87c"/>'
    for x in range(30, W, 120):
        b += f'<rect x="{x}" y="{fy}" width="3" height="28" fill="#dfb87c"/><rect x="{x + 60}" y="{fy + 31}" width="3" height="31" fill="#dfb87c"/>'
    b += f'<ellipse cx="{W / 2}" cy="{H - 18}" rx="330" ry="30" fill="#bfe3d0" opacity=".75"/>'

    # 창문
    b += f'<rect x="60" y="40" width="220" height="190" rx="16" fill="#fff" {S}/>'
    b += '<rect x="74" y="54" width="192" height="162" rx="8" fill="#bfe9f7"/>'
    b += '<circle cx="228" cy="92" r="20" fill="#ffe27a"/>'
    b += '<ellipse cx="120" cy="96" rx="26" ry="11" fill="#fff"/><ellipse cx="140" cy="88" rx="20" ry="11" fill="#fff"/><ellipse cx="104" cy="90" rx="14" ry="8" fill="#fff"/>'
    for i, (bx, bh) in enumerate([(84, 40), (110, 62), (134, 46), (214, 54), (238, 36)]):
        b += f'<rect x="{bx}" y="{200 - bh}" width="22" height="{bh}" fill="#a9d8ea"/>'
    b += '<path d="M74 216 Q130 170 190 200 Q230 180 266 206 L266 216 Z" fill="#9ad98f"/>'
    b += f'<rect x="165" y="54" width="8" height="162" fill="#fff" {S2}/><rect x="74" y="131" width="192" height="8" fill="#fff" {S2}/>'
    b += f'<rect x="48" y="226" width="244" height="16" rx="7" fill="#f0d3a0" {S}/>'
    b += f'<path d="M52 36 Q70 30 86 40 L86 200 Q70 214 52 204 Z" fill="#ffc4cf" {S2}/>'
    b += f'<path d="M288 36 Q270 30 254 40 L254 200 Q270 214 288 204 Z" fill="#ffc4cf" {S2}/>'
    # 화분 (창턱)
    b += f'<path d="M96 226 L132 226 L128 200 L100 200 Z" fill="#ff9f80" {S2}/>'
    b += f'<ellipse cx="106" cy="190" rx="9" ry="16" fill="#6cc08b" {S2} transform="rotate(-25 106 190)"/><ellipse cx="124" cy="190" rx="9" ry="16" fill="#7fd29b" {S2} transform="rotate(25 124 190)"/><ellipse cx="115" cy="184" rx="9" ry="18" fill="#5cb97f" {S2}/>'

    # 시계
    b += f'<circle cx="372" cy="100" r="38" fill="#fff" {S}/>'
    for (tx, ty) in ((372, 70), (402, 100), (372, 130), (342, 100)):
        b += f'<circle cx="{tx}" cy="{ty}" r="2.6" fill="{INK}"/>'
    b += f'<path d="M372 100 L372 80 M372 100 L388 108" {S}/><circle cx="372" cy="100" r="4" fill="#ff8f7a"/>'

    # 광집게 포스터
    b += f'<rect x="440" y="36" width="116" height="150" rx="10" fill="#fffdf5" {S}/>'
    b += '<polygon points="462,54 534,54 506,100 534,146 462,146 490,100" fill="#ffa7b8" opacity=".7"/>'
    b += f'<circle cx="498" cy="100" r="13" fill="#ffa7b8" {S2}/>' + face(498, 101, 0.45, blush=False)
    b += '<rect x="462" y="156" width="72" height="6" rx="3" fill="#d9c9a8"/><rect x="474" y="168" width="48" height="6" rx="3" fill="#e6d9bd"/>'

    # 게시판(그래프)
    b += f'<rect x="590" y="62" width="86" height="64" rx="8" fill="#fff" {S}/>'
    b += '<path d="M600 112 L618 94 L634 104 L660 78" fill="none" stroke="#38b2a6" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'

    # 책장
    for sy in (130, 214):
        b += f'<rect x="690" y="{sy}" width="190" height="12" rx="4" fill="#d9a46f" {S2}/>'
    cols = ["#ff8f7a", "#ffd35c", "#38b2a6", "#8ea8ff", "#ff9fb0", "#9ad98f"]
    x = 698
    for i, h in enumerate([44, 56, 38, 50, 40]):
        b += f'<rect x="{x}" y="{130 - h}" width="16" height="{h}" rx="3" fill="{cols[i % 6]}" {S2}/>'
        x += 19
    b += f'<path d="M804 130 L832 130 L828 108 L808 108 Z" fill="#ff9f80" {S2}/><ellipse cx="812" cy="98" rx="7" ry="14" fill="#6cc08b" {S2}/><ellipse cx="826" cy="98" rx="7" ry="14" fill="#7fd29b" {S2}/>'
    b += f'<circle cx="858" cy="108" r="20" fill="#8fd3f4" {S2}/><path d="M840 108 Q858 120 876 108" fill="none" {S2}/>'
    x = 700
    for i, h in enumerate([34, 28, 38]):
        b += f'<rect x="{x}" y="{214 - h}" width="30" height="{h}" rx="4" fill="{cols[(i + 2) % 6]}" {S2}/>'
        x += 34
    b += f'<rect x="808" y="182" width="48" height="32" rx="6" fill="#fff" {S2}/><path d="M816 206 L828 194 L838 202 L850 190" fill="none" stroke="#ff8f7a" stroke-width="3" stroke-linecap="round"/>'

    # 바닥 화분
    b += f'<path d="M24 334 L74 334 L68 288 L30 288 Z" fill="#ff9f80" {S}/>'
    for (ex, ey, rot, c) in ((38, 266, -30, "#5cb97f"), (62, 266, 30, "#6cc08b"), (50, 254, 0, "#7fd29b")):
        b += f'<ellipse cx="{ex}" cy="{ey}" rx="11" ry="26" fill="{c}" {S2} transform="rotate({rot} {ex} {ey})"/>'

    if desk:
        # 책상
        b += f'<rect x="250" y="288" width="420" height="26" rx="10" fill="#e0ab74" {S}/>'
        b += f'<rect x="264" y="314" width="392" height="86" rx="8" fill="#cf9560" {S}/>'
        b += f'<rect x="280" y="326" width="170" height="62" rx="8" fill="#e0ab74" {S2}/><rect x="470" y="326" width="170" height="62" rx="8" fill="#e0ab74" {S2}/>'
        b += f'<circle cx="365" cy="357" r="5" fill="{INK}"/><circle cx="555" cy="357" r="5" fill="{INK}"/>'
        # 모니터
        b += f'<rect x="370" y="184" width="160" height="96" rx="12" fill="#67788a" {S}/>'
        b += '<rect x="380" y="194" width="140" height="70" rx="6" fill="#a8e6d6"/>'
        b += '<path d="M392 250 L416 226 L440 238 L472 212 L506 224" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
        b += f'<rect x="438" y="280" width="24" height="10" fill="#67788a" {S2}/>'
        b += f'<rect x="402" y="284" width="96" height="8" rx="4" fill="#67788a" {S2}/>'
        b += f'<rect x="402" y="296" width="96" height="12" rx="5" fill="#fff" {S2}/>'
        # 머그컵, 서류
        b += f'<rect x="596" y="262" width="28" height="26" rx="6" fill="#ffd35c" {S2}/><path d="M624 268 Q636 270 624 282" fill="none" {S2}/>'
        b += '<path d="M604 256 Q600 248 606 242 M614 256 Q610 248 616 240" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round" opacity=".9"/>'
        b += f'<rect x="270" y="274" width="64" height="12" rx="3" fill="#fff" {S2}/><rect x="274" y="264" width="56" height="12" rx="3" fill="#cfeefb" {S2}/>'
    if with_mascot:
        b += mascot(168, 412, 1.45, wave=True)
    return svg(W, H, b)


def office_bg_css():
    """페이지 전체 배경용 data URI (사무실)."""
    raw = office_scene(desk=False, with_mascot=False, H=430)
    raw = raw.replace('style="width:100%;height:auto;display:block"', 'preserveAspectRatio="xMidYMid slice" width="900" height="430"')
    b64 = base64.b64encode(raw.encode("utf-8")).decode()
    return f"data:image/svg+xml;base64,{b64}"


# ------------------------------------------------------------------ 광집게 덫 (레이저 + 구슬)
def trap_art():
    b = ""
    b += '<polygon points="22,6 178,6 110,104 90,104" fill="#ffa7b8" opacity=".5"/>'
    b += '<polygon points="90,104 110,104 178,202 22,202" fill="#ffa7b8" opacity=".3"/>'
    b += '<g class="bob">'
    b += f'<circle cx="100" cy="104" r="30" fill="#ffa7b8" {S}/>'
    b += '<ellipse cx="90" cy="92" rx="9" ry="5" fill="#fff" opacity=".65" transform="rotate(-30 90 92)"/>'
    b += face(100, 106, 1.05) + '</g>'
    b += '<path d="M30 40 l3 -9 l3 9 l9 3 l-9 3 l-3 9 l-3 -9 l-9 -3 z" fill="#ffd35c"/>'
    b += '<path d="M160 160 l2.5 -7 l2.5 7 l7 2.5 l-7 2.5 l-2.5 7 l-2.5 -7 l-7 -2.5 z" fill="#ffd35c"/>'
    return svg(200, 208, b, "width:100%;max-width:260px;height:auto;display:block;margin:auto")


# ------------------------------------------------------------------ 마을 아이콘 (viewBox 200x176)
def _platform(top, side):
    return (f'<ellipse cx="100" cy="146" rx="88" ry="24" fill="{side}" {S}/>'
            f'<ellipse cx="100" cy="138" rx="88" ry="24" fill="{top}" {S}/>')


def _bubble(x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" opacity=".75" stroke="#8fd3f4" stroke-width="2.5"/>'


def _icon_laundry():
    b = _platform("#a8e0a0", "#7cc57f")
    # 빨랫줄
    b += f'<path d="M150 128 L150 66 M188 128 L188 66" {S}/><path d="M150 70 Q169 80 188 70" fill="none" {S2}/>'
    b += f'<path d="M158 76 L166 72 Q169 78 172 72 L180 76 L177 88 L173 86 L173 104 L165 104 L165 86 L161 88 Z" fill="#ff8f7a" {S2}/>'
    # 세탁기
    b += f'<rect x="38" y="52" width="92" height="86" rx="16" fill="#fff" {S}/>'
    b += f'<path d="M38 70 L38 68 Q38 52 54 52 L114 52 Q130 52 130 68 L130 70 Z" fill="#bfe3f5" {S}/>'
    b += f'<circle cx="54" cy="62" r="4" fill="#ff8aa0"/><circle cx="68" cy="62" r="4" fill="#ffd35c"/><rect x="92" y="58" width="26" height="8" rx="4" fill="#fff"/>'
    b += f'<circle cx="84" cy="104" r="28" fill="#e8f6fd" {S}/><circle cx="84" cy="104" r="22" fill="#8fd3f4"/>'
    b += '<path d="M64 100 Q74 94 84 100 T104 100" fill="none" stroke="#fff" stroke-width="3" opacity=".8" stroke-linecap="round"/>'
    b += face(84, 108, 0.85)
    b += _bubble(58, 36, 8) + _bubble(92, 28, 6) + _bubble(118, 38, 10) + _bubble(138, 22, 5)
    return b


def _icon_road():
    b = _platform("#a8e0a0", "#7cc57f")
    b += f'<path d="M12 132 Q100 100 188 132 L180 152 Q100 124 20 152 Z" fill="#8a96a3" {S}/>'
    b += '<path d="M30 141 Q100 113 170 141" fill="none" stroke="#fff" stroke-width="3.5" stroke-dasharray="9 8" stroke-linecap="round"/>'
    # 타이어 가루 구름
    b += '<circle cx="40" cy="110" r="10" fill="#e3e7ec" stroke="#5a4636" stroke-width="2.5"/><circle cx="28" cy="118" r="7" fill="#e3e7ec" stroke="#5a4636" stroke-width="2.5"/>'
    b += '<circle cx="50" cy="98" r="3.5" fill="#4a4a55"/><circle cx="30" cy="100" r="2.8" fill="#4a4a55"/><circle cx="58" cy="112" r="2.6" fill="#4a4a55"/>'
    # 자동차
    b += f'<path d="M74 92 Q82 62 104 62 Q126 62 134 92 Z" fill="#ffd35c" {S}/>'
    b += f'<path d="M86 90 Q92 72 104 72 Q116 72 122 90 Z" fill="#d6f0fb" {S2}/>'
    b += f'<rect x="58" y="88" width="94" height="36" rx="18" fill="#ffd35c" {S}/>'
    b += f'<circle cx="82" cy="126" r="13" fill="#4a4a55" {S}/><circle cx="82" cy="126" r="5" fill="#cfd5de"/>'
    b += f'<circle cx="130" cy="126" r="13" fill="#4a4a55" {S}/><circle cx="130" cy="126" r="5" fill="#cfd5de"/>'
    b += face(106, 106, 0.85)
    b += '<circle cx="152" cy="104" r="4" fill="#fff6c4"/>'
    return b


def _icon_market():
    b = _platform("#f7dba6", "#e2b972")
    cols = ["#ff8f7a", "#fff", "#ff8f7a", "#fff"]
    b += f'<path d="M44 74 L44 112 M156 74 L156 112" {S}/>'
    # 기름방울 캐릭터 (카운터 뒤)
    b += f'<path d="M100 74 C93 88 84 94 84 104 A16 16 0 0 0 116 104 C116 94 107 88 100 74 Z" fill="#ffd35c" {S}/>'
    b += '<ellipse cx="93" cy="100" rx="3.5" ry="6" fill="#fff" opacity=".7"/>' + face(101, 106, 0.7)
    # 카운터
    b += f'<rect x="42" y="112" width="116" height="30" rx="8" fill="#e0ab74" {S}/>'
    b += f'<rect x="54" y="120" width="40" height="14" rx="5" fill="#cf9560"/><rect x="106" y="120" width="40" height="14" rx="5" fill="#cf9560"/>'
    # 차양
    for i, c in enumerate(cols):
        x = 38 + 31 * i
        b += f'<rect x="{x}" y="34" width="31" height="26" fill="{c}" {S2}/><circle cx="{x + 15.5}" cy="60" r="15.5" fill="{c}" {S2}/>'
    b += f'<path d="M34 34 L166 34" {S}/>'
    b += '<circle cx="168" cy="92" r="8" fill="#ff8f7a" stroke="#5a4636" stroke-width="2.5"/><path d="M168 84 L168 78" stroke="#5a4636" stroke-width="2.5"/>'
    return b


def _icon_port():
    b = _platform("#9fdcf6", "#62b9e2")
    b += '<path d="M24 142 q6 -6 12 0 t12 0 t12 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
    b += '<path d="M116 150 q6 -6 12 0 t12 0 t12 0" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
    # 부두
    b += f'<rect x="112" y="116" width="72" height="14" rx="5" fill="#e0ab74" {S2}/><path d="M122 130 L122 142 M174 130 L174 142" {S}/>'
    # 등대
    b += f'<path d="M138 112 L146 56 L166 56 L174 112 Z" fill="#fff" {S}/>'
    b += '<path d="M141 92 L172 92 L174 112 L138 112 Z" fill="#ff8f7a" stroke="#5a4636" stroke-width="2.5" stroke-linejoin="round"/>'
    b += '<path d="M144 68 L168 68 L166 56 L146 56 Z" fill="#ff8f7a" stroke="#5a4636" stroke-width="2.5" stroke-linejoin="round"/>'
    b += f'<rect x="146" y="40" width="20" height="16" rx="4" fill="#ffe27a" {S2}/>'
    b += f'<path d="M142 40 L156 24 L170 40 Z" fill="#ff8f7a" {S2}/>'
    b += face(156, 80, 0.6)
    # 배
    b += f'<path d="M28 112 L100 112 L88 134 L40 134 Z" fill="#ff8f7a" {S}/>'
    b += f'<rect x="48" y="86" width="34" height="26" rx="6" fill="#fff" {S}/>'
    b += f'<path d="M65 86 L65 62" {S}/><path d="M65 62 L84 68 L65 74 Z" fill="#ffd35c" {S2}/>'
    b += face(65, 100, 0.6)
    return b


def _icon_hospital():
    b = _platform("#a8e0a0", "#7cc57f")
    b += f'<rect x="46" y="62" width="108" height="78" rx="14" fill="#fff" {S}/>'
    b += f'<rect x="38" y="54" width="124" height="16" rx="8" fill="#9be3d7" {S}/>'
    b += f'<circle cx="100" cy="30" r="19" fill="#ff8a8a" {S}/><rect x="93" y="19" width="14" height="22" rx="3" fill="#fff"/><rect x="89" y="23" width="22" height="14" rx="3" fill="#fff"/>'
    b += f'<rect x="56" y="78" width="20" height="20" rx="6" fill="#cfeefb" {S2}/><rect x="124" y="78" width="20" height="20" rx="6" fill="#cfeefb" {S2}/>'
    b += f'<rect x="86" y="108" width="28" height="32" rx="12" fill="#bfe3f5" {S2}/>'
    b += face(100, 90, 0.8)
    # 알약
    b += f'<g transform="rotate(35 170 76)"><rect x="156" y="66" width="28" height="14" rx="7" fill="#fff" {S2}/><path d="M170 66 L177 66 Q184 66 184 73 Q184 80 177 80 L170 80 Z" fill="#ff8aa0" {S2}/></g>'
    b += '<path d="M24 78 c-8 -8 -4 -16 2 -16 c4 0 5 3 5 3 c0 0 1 -3 5 -3 c6 0 10 8 2 16 l-7 7 Z" fill="#ff8aa0" stroke="#5a4636" stroke-width="2.4" stroke-linejoin="round" transform="scale(.9) translate(6 6)"/>'
    return b


def _icon_dye():
    b = _platform("#dccbf7", "#b9a2e8")
    b += f'<path d="M36 126 L36 44 M164 126 L164 44" {S}/><path d="M36 48 L164 48" {S}/>'
    for x, c in ((46, "#ff8fb1"), (74, "#ffd35c"), (102, "#38b2a6"), (130, "#9a8cf0")):
        b += f'<path d="M{x} 49 L{x + 24} 49 L{x + 24} 92 Q{x + 18} 99 {x + 12} 92 Q{x + 6} 85 {x} 92 Z" fill="{c}" {S2}/>'
    # 솥
    b += f'<path d="M54 106 Q54 144 100 144 Q146 144 146 106 Z" fill="#9fb3c8" {S}/>'
    b += f'<ellipse cx="100" cy="106" rx="46" ry="13" fill="#ff8fb1" {S}/>'
    b += '<path d="M72 106 Q86 100 100 106 T128 106" fill="none" stroke="#fff" stroke-width="3" opacity=".7" stroke-linecap="round"/>'
    b += face(100, 126, 0.85)
    b += f'<path d="M66 142 L62 152 M134 142 L138 152" {S}/>'
    for (x, y, c) in ((112, 84, "#38b2a6"), (86, 78, "#ffd35c")):
        b += f'<path d="M{x} {y - 8} C{x - 5} {y} {x - 7} {y + 3} {x - 7} {y + 6} A7 7 0 0 0 {x + 7} {y + 6} C{x + 7} {y + 3} {x + 5} {y} {x} {y - 8} Z" fill="{c}" {S2}/>'
    return b


_PLACE = {"laundry": _icon_laundry, "road": _icon_road, "market": _icon_market,
          "port": _icon_port, "hospital": _icon_hospital, "dye": _icon_dye}


def place_icon(key):
    return svg(200, 176, _PLACE[key]())


# ------------------------------------------------------------------ 공정 아이콘 (64x64)
def process_icon(pid):
    tile = {"coag": "#ffe3b0", "daf": "#cfeefb", "filter": "#ead9b8", "membrane": "#dbe6ff",
            "bio": "#d5f2d0", "carbon": "#d4dae3", "aop": "#f1d8ff"}[pid]
    b = f'<rect x="3" y="3" width="58" height="58" rx="16" fill="{tile}" {S}/>'
    if pid == "coag":
        for (x, y, r, c) in ((24, 36, 9, "#e8a25a"), (38, 38, 10, "#d98f45"), (31, 26, 8, "#f0b26a"), (30, 42, 8, "#d98f45"), (42, 28, 6, "#f0b26a")):
            b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {S2}/>'
    elif pid == "daf":
        for (x, y, r) in ((22, 44, 6), (36, 34, 8), (44, 48, 5), (28, 22, 5), (46, 22, 4)):
            b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="#5aa9d6" stroke-width="2.5"/>'
        b += '<path d="M50 54 L50 40 M44 46 L50 40 L56 46" fill="none" stroke="#5aa9d6" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    elif pid == "filter":
        for i, c in enumerate(("#f3d58e", "#e0b66a", "#c99a52")):
            b += f'<rect x="12" y="{30 + i * 9}" width="40" height="8" rx="3" fill="{c}" {S2}/>'
        for (x, y) in ((20, 14), (32, 10), (44, 16), (26, 22), (38, 24)):
            b += f'<circle cx="{x}" cy="{y}" r="3" fill="#8a6a4a"/>'
    elif pid == "membrane":
        for x in (18, 32, 46):
            b += f'<rect x="{x - 4}" y="14" width="8" height="36" rx="4" fill="#fff" {S2}/>'
            b += f'<circle cx="{x}" cy="24" r="1.6" fill="#5aa9d6"/><circle cx="{x}" cy="34" r="1.6" fill="#5aa9d6"/><circle cx="{x}" cy="44" r="1.6" fill="#5aa9d6"/>'
    elif pid == "bio":
        b += f'<ellipse cx="32" cy="34" rx="16" ry="11" fill="#8fd78a" {S2} transform="rotate(-20 32 34)"/>'
        b += '<path d="M16 24 q-6 -6 -2 -12 M22 18 q-2 -8 4 -10" fill="none" stroke="#5a4636" stroke-width="2" stroke-linecap="round"/>'
        b += '<circle cx="28" cy="32" r="2" fill="#4a3a2d"/><circle cx="37" cy="30" r="2" fill="#4a3a2d"/><path d="M29 38 Q33 41 37 37" fill="none" stroke="#4a3a2d" stroke-width="2" stroke-linecap="round"/>'
    elif pid == "carbon":
        for (x, y, r) in ((22, 24, 9), (40, 28, 10), (28, 42, 10), (46, 46, 6)):
            b += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#4a5360" {S2}/>'
            b += f'<circle cx="{x - 3}" cy="{y - 2}" r="1.8" fill="#8d97a6"/><circle cx="{x + 3}" cy="{y + 3}" r="1.4" fill="#8d97a6"/>'
    elif pid == "aop":
        b += f'<path d="M36 10 L20 36 L31 36 L26 54 L46 26 L34 26 Z" fill="#ffd35c" {S2}/>'
        b += '<path d="M48 14 l2 -6 l2 6 l6 2 l-6 2 l-2 6 l-2 -6 l-6 -2 z" fill="#fff" stroke="#5a4636" stroke-width="1.8" stroke-linejoin="round"/>'
    return svg(64, 64, b, "width:64px;height:64px;display:block;margin:auto")
