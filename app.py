"""광집게 탐사 사무소 - 환경기초시설 계획 모드 (프로토타입)"""
import random
import time

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

import art
from data import DATA_NOTE, ENV_BY_ID, ENVIRONMENTS, TAG_LABEL
from scoring import PROCESSES, clues, corner_frequency, evaluate, rank_and_grade

st.set_page_config(page_title="광집게 탐사 사무소", page_icon="🔬", layout="wide")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Jua&family=Gowun+Dodum&display=swap');
header[data-testid="stHeader"], footer, #MainMenu {display:none;}
.stApp {background-color:#fff3dc; background-image:url("__BG__"); background-size:cover;
  background-position:center bottom; background-attachment:fixed;}
.block-container {max-width:1100px; padding-top:1.2rem; padding-bottom:3rem;}
.stApp .stMarkdown, .stApp .stMarkdown p, .stApp .stMarkdown div, .stApp .stMarkdown td,
.stApp .stMarkdown b {font-family:'Gowun Dodum','Noto Sans KR',sans-serif; color:#3a4a55;}
.stApp .jua, .stApp .jua * {font-family:'Jua','Gowun Dodum',sans-serif !important;}

.logo {font-family:'Jua',sans-serif !important; font-size:58px; line-height:1.15; text-align:center;
  color:#2f6f6a !important; text-shadow:0 4px 0 #fff, 0 8px 0 #ffd35c; margin:6px 0 4px;}
.sub {text-align:center; font-size:19px; margin-bottom:14px;}
.frame {background:#fff; border:4px solid #fff; border-radius:28px; box-shadow:0 8px 0 #ecd9b0, 0 0 0 4px #ead7b0;
  overflow:hidden; max-width:900px; margin:0 auto 22px;}

.panel {background:#fff; border:3px solid #ead7b0; border-radius:22px; padding:16px 20px;
  box-shadow:0 5px 0 #ecd9b0; margin-bottom:18px;}
.panel h3 {font-family:'Jua',sans-serif !important; font-size:24px; margin:0 0 10px; color:#2f6f6a !important;}
.hd {font-family:'Jua',sans-serif !important; font-size:30px; color:#2f6f6a !important; margin:4px 0 8px; text-align:center;
  text-shadow:0 3px 0 #fff;}

.dlg {display:flex; gap:14px; align-items:flex-end; margin:6px 0 20px;}
.dlg .av {width:96px; flex:none;}
.dlg .bd {position:relative; flex:1; background:#fff; border:4px solid #7fd1a8; border-radius:26px;
  padding:24px 26px 18px; box-shadow:0 5px 0 #bfe6d1;}
.dlg .tag {position:absolute; top:-17px; left:24px; background:#38b2a6; color:#fff !important; padding:3px 18px;
  border-radius:999px; font-size:17px; border:3px solid #fff; font-family:'Jua',sans-serif !important;}
.dlg .tx {font-size:20px; line-height:1.65;}
.dlg .tx b {color:#2f6f6a !important;}
.dlg .dn {position:absolute; right:22px; bottom:8px; color:#38b2a6 !important; animation:nod 1s ease-in-out infinite;}
@keyframes nod {0%,100%{transform:translateY(0)} 50%{transform:translateY(4px)}}
.bob {animation:bobup 2.2s ease-in-out infinite;}
@keyframes bobup {0%,100%{transform:translateY(-4px)} 50%{transform:translateY(5px)}}

.card {background:#fff; border:3px solid #ead7b0; border-radius:24px; padding:12px 14px 14px; text-align:center;
  box-shadow:0 6px 0 #ecd9b0; margin-bottom:12px;}
.card .ico {border-radius:18px; padding:8px 6px 2px; margin-bottom:10px;}
.card .nm {font-family:'Jua',sans-serif !important; font-size:24px; margin-bottom:6px; color:#2f6f6a !important;}
.card .ds {font-size:16px; line-height:1.55; text-align:left;}
.card .ds + .ds {margin-top:4px;}
.card .sm {font-size:14px; color:#7b6c55 !important;}
.card .pi {margin-bottom:6px;}

.grid {display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:12px;}
.tile {background:#fffaf0; border:2px solid #ead7b0; border-radius:16px; padding:10px 14px;}
.tile .lb {font-size:14px; color:#8a7a62 !important;}
.tile .vl {font-family:'Jua',sans-serif !important; font-size:23px; color:#2f6f6a !important; margin:2px 0;}
.tile .ms {font-size:15px; line-height:1.5;}

.stamp {flex:none; width:150px; height:150px; border-radius:50%; display:flex; align-items:center; justify-content:center;
  font-family:'Jua',sans-serif !important; font-size:38px; transform:rotate(-8deg); border:7px double; background:#fff;}
.s-best {color:#2f9e6b !important; border-color:#2f9e6b;} .s-mid {color:#d79a00 !important; border-color:#d79a00;}
.s-bad {color:#e0544e !important; border-color:#e0544e;}
.row {display:flex; gap:18px; align-items:center; margin-bottom:6px;}

.bar {display:flex; align-items:center; gap:12px; margin:9px 0; font-size:17px;}
.bar .lab {width:230px;} .bar .track {flex:1; background:#f3e7cc; border-radius:999px; height:22px; overflow:hidden;}
.bar .fill {height:100%; background:#8fd3cc; border-radius:999px;}
.bar .fill.best {background:#ffcf4a;} .bar .fill.mine {background:#ff9a86;}
.bar .sc {width:42px; text-align:right; font-family:'Jua',sans-serif !important; color:#2f6f6a !important;}
.pos {color:#2f9e6b !important; font-weight:bold;} .neg {color:#e0544e !important; font-weight:bold;}
.reason {font-size:17px; line-height:1.7; margin:4px 0;}
.src {font-size:14px; color:#7b6c55 !important;}

.stApp .stButton>button {font-family:'Jua',sans-serif; background:#5cc58a; color:#fff; border:none;
  border-bottom:5px solid #3ea56d; border-radius:999px; padding:.5rem 1.2rem; min-height:3rem;}
.stApp .stButton>button p {font-family:'Jua',sans-serif !important; font-size:21px; color:#fff !important;}
.stApp .stButton>button:hover {background:#6ed099; color:#fff; border-bottom-color:#3ea56d;}
.stApp .stButton>button:active {transform:translateY(3px); border-bottom-width:2px;}
.stApp .stButton>button:focus-visible {outline:3px solid #ffd35c; outline-offset:2px;}
[data-testid="stVerticalBlockBorderWrapper"] {background:#fff; border:3px solid #ead7b0 !important; border-radius:22px;
  box-shadow:0 5px 0 #ecd9b0;}
@media (prefers-reduced-motion: reduce) {.bob,.dn{animation:none;}}
</style>
""".replace("__BG__", art.office_bg_css())


def html(s):
    st.markdown(s, unsafe_allow_html=True)


html(CSS)

# ---------------------------------------------------------------- 상태
ss = st.session_state
ss.setdefault("scene", "title")
ss.setdefault("options", [])
ss.setdefault("env", None)
ss.setdefault("choice", None)


def go(scene):
    ss.scene = scene


def new_round():
    ss.options = random.sample([e["id"] for e in ENVIRONMENTS], min(4, len(ENVIRONMENTS)))
    ss.env = None
    ss.choice = None
    go("select")


def pick_env(eid):
    ss.env = eid
    go("sampling")


def pick_process(pid):
    ss.choice = pid
    go("result")


def dialog(text):
    html(f'<div class="dlg"><div class="av">{art.mascot_avatar()}</div>'
         f'<div class="bd"><div class="tag">광이</div><div class="tx">{text}</div><div class="dn">▼</div></div></div>')


def center_button(label, **kw):
    _, mid, _ = st.columns([1, 1, 1])
    with mid:
        return st.button(label, width="stretch", **kw)


# ---------------------------------------------------------------- 장면
def scene_title():
    html('<div class="logo">광집게 탐사 사무소</div>'
         '<div class="sub">작은 입자의 비밀을 읽고, 알맞은 하수처리 공정을 찾아요</div>'
         f'<div class="frame">{art.office_scene()}</div>')
    center_button("출근하기", on_click=new_round, key="start")


def scene_select():
    dialog("어서 오세요! 오늘 들어온 <b>의뢰는 4건</b>이에요. 어느 곳부터 살펴볼까요?")
    cols = st.columns(len(ss.options))
    for col, eid in zip(cols, ss.options):
        e = ENV_BY_ID[eid]
        with col:
            html(f'<div class="card"><div class="ico" style="background:{e["bg"]}">{art.place_icon(eid)}</div>'
                 f'<div class="nm">{e["name"]}</div>'
                 f'<div class="ds"><b>의뢰</b> {e["goal"]}</div>'
                 f'<div class="ds sm">{e["blurb"]}</div></div>')
            st.button("의뢰 받기", key=f"env_{eid}", on_click=pick_env, args=(eid,), width="stretch")


def scene_sampling():
    e = ENV_BY_ID[ss.env]
    dialog(f"<b>{e['name']}</b>에 도착했어요! 물을 한 컵 떠서 광집게에 넣어 볼게요. "
           "레이저를 한 점에 모으면 작은 입자 하나를 붙잡을 수 있어요.")
    c1, c2 = st.columns(2)
    with c1:
        html(f'<div class="card"><div class="ico" style="background:{e["bg"]}">{art.place_icon(e["id"])}</div>'
             f'<div class="nm">{e["name"]}</div></div>')
    with c2:
        html(f'<div class="card"><div class="ico" style="background:#fff1f3">{art.trap_art()}</div>'
             '<div class="nm">광집게</div><div class="ds sm">붉은 빛이 모이는 한 점에 입자가 붙잡혀요.</div></div>')
    if center_button("레이저 켜기", key="laser"):
        msgs = ["시료를 슬라이드에 올리는 중...", "레이저를 한 점에 모으는 중...",
                "입자 포획 성공! 위치를 기록해요", "힘과 전하를 계산하는 중..."]
        bar = st.progress(0)
        note = st.empty()
        for i, m in enumerate(msgs, 1):
            note.markdown(f'<div class="sub">{m}</div>', unsafe_allow_html=True)
            bar.progress(int(i / len(msgs) * 100))
            time.sleep(0.6)
        go("report")
        st.rerun()


def psd_chart(env):
    fc = corner_frequency(env)
    f = np.logspace(0, 5, 120)
    s = 1 / (1 + (f / fc) ** 2)
    df = pd.DataFrame({"주파수 (Hz)": f, "파워 (상대값)": s})
    line = alt.Chart(df).mark_line(color="#2bb3a4", strokeWidth=4).encode(
        x=alt.X("주파수 (Hz)", scale=alt.Scale(type="log")),
        y=alt.Y("파워 (상대값)", scale=alt.Scale(type="log")),
    )
    rule = alt.Chart(pd.DataFrame({"x": [fc]})).mark_rule(color="#ff8f7a", strokeDash=[6, 5], strokeWidth=3).encode(
        x=alt.X("x:Q", scale=alt.Scale(type="log"))
    )
    chart = (line + rule).properties(height=230, background="#ffffff").configure_axis(
        labelFontSize=13, titleFontSize=14, labelColor="#3a4a55", titleColor="#3a4a55")
    st.altair_chart(chart, width="stretch")
    return fc


def scene_report():
    e = ENV_BY_ID[ss.env]
    p = e["particle"]
    dialog(f"탐사 노트를 정리했어요! 이곳의 대표 입자는 <b>{p['type']}</b>이고 크기는 약 <b>{p['size_um']} µm</b>예요. "
           "아래 단서를 읽고 알맞은 공정을 골라 볼까요?")
    tags = "、".join(TAG_LABEL[t] for t in e["tags"]) or "뚜렷한 용존 오염물질 없음"
    tiles = [("처리 목표", e["goal"]), ("주요 오염원", e["pollutants"]), ("시설 규모", e["scale"]),
             ("녹아 있는 물질", tags), ("분해 가능한 유기물", f"약 {int(e['biodegradability'] * 100)}%"),
             ("현장 메모", e["note"])]
    t = "".join(f'<div class="tile"><div class="lb">{a}</div><div class="vl" style="font-size:19px">{b}</div></div>'
                for a, b in tiles)
    html(f'<div class="panel"><h3>{e["name"]} 환경 정보</h3><div class="grid">{t}</div></div>')
    t = "".join(f'<div class="tile"><div class="lb">{a}</div><div class="vl">{b}</div><div class="ms">{c}</div></div>'
                for a, b, c in clues(e))
    html(f'<div class="panel"><h3>광집게 측정 결과</h3><div class="grid">{t}</div></div>')
    with st.container(border=True):
        html('<h3 class="jua" style="margin:0 0 6px;color:#2f6f6a">붙잡은 입자의 떨림 (파워 스펙트럼)</h3>'
             '<div class="reason">레이저 덫 안에서 입자가 떨리는 정도를 주파수별로 그린 그래프예요. '
             '꺾이는 지점(코너 주파수)으로 덫이 얼마나 단단한지(트랩 강성)를 알 수 있어요.</div>')
        fc = psd_chart(e)
        html(f'<div class="src">트랩 강성 약 {e["trap_k_pN_um"]} pN/µm → 코너 주파수 약 {fc:,.0f} Hz '
             '(물 25℃, 입자 크기로 계산한 학습용 근사)</div>')
    html("<br>")
    center_button("공정 고르러 가기", on_click=go, args=("choose",), key="to_choose")


def scene_choose():
    e = ENV_BY_ID[ss.env]
    dialog(f"<b>{e['name']}</b>에 알맞은 공정은 무엇일까요? 탐사 노트를 떠올리며 하나만 골라 주세요.")
    ids = list(PROCESSES)
    for i in range(0, len(ids), 4):
        cols = st.columns(4)
        for col, pid in zip(cols, ids[i:i + 4]):
            with col:
                html(f'<div class="card"><div class="pi">{art.process_icon(pid)}</div>'
                     f'<div class="nm" style="font-size:21px">{PROCESSES[pid]["name"]}</div>'
                     f'<div class="ds sm">{PROCESSES[pid]["desc"]}</div></div>')
                st.button("이걸로 할래요", key=f"pick_{pid}", on_click=pick_process, args=(pid,), width="stretch")
    st.button("탐사 노트 다시 보기", on_click=go, args=("report",), key="back_report")


def reasons_html(items):
    if not items:
        return '<div class="reason">이 공정에 특별히 유리하거나 불리한 단서가 없었어요.</div>'
    lines = []
    for d, t in sorted(items, key=lambda x: -x[0]):
        if d == 0:
            lines.append(f'<div class="reason"><b style="color:#d79a00">참고</b> {t}</div>')
            continue
        cls = "pos" if d > 0 else "neg"
        lines.append(f'<div class="reason"><span class="{cls}">{d:+d}</span> {t}</div>')
    return "".join(lines)


def scene_result():
    e = ENV_BY_ID[ss.env]
    res = evaluate(e)
    ordered, grade = rank_and_grade(res, ss.choice)
    best = ordered[0]
    cls = {"최적": "s-best", "차선": "s-mid", "부적합": "s-bad"}[grade]
    msg = {"최적": "정답이에요! 이 환경에 가장 알맞은 공정을 골랐어요.",
           "차선": "나쁘지 않아요! 하지만 더 알맞은 공정이 있어요.",
           "부적합": "아쉬워요. 이 환경에는 맞지 않는 공정이에요."}[grade]
    html(f'<div class="row"><div class="stamp {cls}">{grade}</div>'
         f'<div style="flex:1"><div class="dlg" style="margin:0"><div class="av">{art.mascot_avatar()}</div>'
         f'<div class="bd"><div class="tag">광이</div><div class="tx">{msg}<br>'
         f'가장 알맞은 공정은 <b>{PROCESSES[best]["name"]}</b>이었어요.</div></div></div></div></div><br>')

    bars = []
    for pid in ordered:
        sc = res[pid]["score"]
        mark = "best" if pid == best else ("mine" if pid == ss.choice else "")
        tag = " ★" if pid == best else (" ◀ 내 선택" if pid == ss.choice else "")
        bars.append(f'<div class="bar"><div class="lab">{PROCESSES[pid]["name"]}{tag}</div>'
                    f'<div class="track"><div class="fill {mark}" style="width:{sc}%"></div></div>'
                    f'<div class="sc">{sc}</div></div>')
    html(f'<div class="panel"><h3>공정별 적합도 점수</h3>{"".join(bars)}</div>')

    html(f'<div class="panel"><h3>왜 {PROCESSES[best]["name"]}일까요?</h3>{reasons_html(res[best]["reasons"])}</div>')
    if ss.choice != best:
        html(f'<div class="panel"><h3>내가 고른 {PROCESSES[ss.choice]["name"]}은요?</h3>'
             f'{reasons_html(res[ss.choice]["reasons"])}</div>')

    if e.get("evidence"):
        ev = "".join(f'<div class="reason">• {t}<div class="src">출처: {c}</div></div>' for t, c in e["evidence"])
        html(f'<div class="panel"><h3>연구 근거</h3>{ev}</div>')

    summary = " / ".join(f"{a} {b}" for a, b, _ in clues(e)[1:5])
    html(f'<div class="panel"><h3>핵심 단서 요약</h3><div class="reason">{summary}</div></div>')
    html(f'<div class="src" style="text-align:center">{DATA_NOTE}</div><br>')

    c1, c2 = st.columns(2)
    with c1:
        st.button("다음 의뢰 받기", on_click=new_round, width="stretch", key="again")
    with c2:
        st.button("처음으로", on_click=go, args=("title",), width="stretch", key="home")


SCENES = dict(title=scene_title, select=scene_select, sampling=scene_sampling,
              report=scene_report, choose=scene_choose, result=scene_result)
SCENES[ss.scene]()
