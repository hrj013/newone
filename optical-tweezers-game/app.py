"""반짝반짝 광집게 탐사대 - 환경기초시설 계획 모드 (프로토타입)"""
import random
import time

import altair as alt
import numpy as np
import pandas as pd
import streamlit as st

import pixel
from data import DATA_NOTE, ENV_BY_ID, ENVIRONMENTS, TAG_LABEL
from scoring import PROCESSES, clues, corner_frequency, evaluate, rank_and_grade

st.set_page_config(page_title="반짝반짝 광집게 탐사대", page_icon="🔬", layout="centered")

# ---------------------------------------------------------------- 스타일
_rng = random.Random(7)
STARS = ",".join(
    f"{_rng.randint(1, 99)}vw {_rng.randint(1, 99)}vh 0 {_rng.choice([0, 0, 1])}px "
    f"{_rng.choice(['#ffffff', '#ffd166', '#bcc8ff'])}"
    for _ in range(60)
)

CSS = """
<style>
@import url('https://cdn.jsdelivr.net/npm/galmuri@latest/dist/galmuri.css');
header[data-testid="stHeader"], footer {display:none;}
.stApp {background: linear-gradient(#0e1330 0%, #1b2350 60%, #2d3a7c 100%);}
.block-container {max-width: 900px; padding-top: 1.5rem; position: relative; z-index: 1;}
.stApp .stMarkdown, .stApp .stMarkdown *, .stApp button, .stApp button * {
  font-family: 'Galmuri11','Galmuri9',sans-serif !important;}
.stars {position: fixed; top:0; left:0; width:3px; height:3px; z-index:0; pointer-events:none;
  box-shadow: __STARS__; animation: tw 2.4s steps(2) infinite;}
@keyframes tw {0%,100%{opacity:1} 50%{opacity:.4}}
.center {text-align:center;}
.logo {font-size: 40px; line-height:1.25; color:#ffd166; text-shadow: 4px 4px 0 #6b4de6; margin: 8px 0 6px;}
.sub {color:#cfd6ff; font-size:15px; margin-bottom: 14px;}
.trap {position:relative; width:150px; height:170px; margin: 8px auto;}
.beam {position:absolute; inset:0; background: linear-gradient(rgba(255,107,139,.65), rgba(255,107,139,.18));
  clip-path: polygon(0 0,100% 0,56% 50%,100% 100%,0 100%,44% 50%);}
.bead {position:absolute; left:50%; top:50%; transform: translate(-50%,-50%); animation: bob 1s steps(2) infinite;}
@keyframes bob {0%{margin-top:-3px} 100%{margin-top:3px}}
.pxbox {background:#1b2350; border:3px solid #8fa3ff; box-shadow: 0 5px 0 #0b1030; padding: 12px 14px;
  margin-bottom: 14px; color:#eef1ff;}
.card {background:#1b2350; border:3px solid #8fa3ff; box-shadow:0 5px 0 #0b1030; padding:8px; text-align:center;
  margin-bottom:8px; min-height: 250px;}
.island {background: linear-gradient(#2a4a8a,#1d3770); padding:8px 0 0; margin-bottom:8px;}
.cname {color:#ffd166; font-size:16px; margin-bottom:4px;}
.cdesc {color:#cfd6ff; font-size:12px; line-height:1.5;}
.h {color:#ffd166; font-size:20px; margin: 4px 0 8px;}
.t {width:100%; border-collapse:collapse; font-size:13px;}
.t td {padding:6px 8px; border-bottom:2px dashed #34408a; vertical-align:top;}
.t td:first-child {color:#9fb0ff; white-space:nowrap;}
.t td:nth-child(2) {color:#fff; white-space:nowrap;}
.t td:last-child {color:#cfd6ff;}
.grade {text-align:center; font-size:30px; padding:14px; border:3px solid #fff; margin-bottom:14px;
  box-shadow:0 5px 0 #0b1030;}
.g-best {background:#2f9e6b;} .g-mid {background:#c9a227;} .g-bad {background:#c2455f;}
.bar {display:flex; align-items:center; gap:8px; margin:6px 0; font-size:13px;}
.bar .lab {width:170px; color:#eef1ff;}
.bar .track {flex:1; background:#0e1330; border:2px solid #34408a; height:18px;}
.bar .fill {height:100%; background:#8fa3ff;}
.bar .fill.best {background:#ffd166;} .bar .fill.mine {background:#ff8fa3;}
.bar .sc {width:48px; text-align:right; color:#ffd166;}
.pos {color:#7be0c3;} .neg {color:#ff8fa3;}
.reason {font-size:13px; line-height:1.7; color:#dfe4ff;}
.stApp button {border-radius:0 !important; border:3px solid #fff !important; background:#ff6b8b !important;
  color:#fff !important; box-shadow:0 4px 0 #a63a56; font-size:15px !important;}
.stApp button:hover {background:#ff8fa3 !important; transform: translateY(1px);}
@media (prefers-reduced-motion: reduce) {.stars,.bead{animation:none;}}
</style>
""".replace("__STARS__", STARS)


def html(s):
    st.markdown(s, unsafe_allow_html=True)


html(CSS)
html('<div class="stars"></div>')

# ---------------------------------------------------------------- 상태
ss = st.session_state
ss.setdefault("scene", "title")
ss.setdefault("options", [])
ss.setdefault("env", None)
ss.setdefault("choice", None)


def go(scene):
    ss.scene = scene


def new_round():
    ss.options = random.sample([e["id"] for e in ENVIRONMENTS], 4)
    ss.env = None
    ss.choice = None
    go("select")


def pick_env(eid):
    ss.env = eid
    go("sampling")


def pick_process(pid):
    ss.choice = pid
    go("result")


def trap_art():
    return f'<div class="trap"><div class="beam"></div><div class="bead">{pixel.bead(6)}</div></div>'


# ---------------------------------------------------------------- 장면
def scene_title():
    html(
        '<div class="center">'
        '<div class="logo">반짝반짝<br>광집게 탐사대</div>'
        '<div class="sub">작은 입자의 비밀을 읽고, 알맞은 하수처리 공정을 골라요</div>'
        f'{trap_art()}'
        f'<div>{pixel.scientist(8)}</div>'
        '</div>'
    )
    _, mid, _ = st.columns([1, 1, 1])
    with mid:
        st.button("▶ 시작하기", on_click=new_round, width="stretch")


def scene_select():
    html('<div class="center"><div class="h">어느 곳을 탐사할까요?</div>'
         '<div class="sub">네 곳 중 한 곳을 골라 물을 떠 와요</div></div>')
    cols = st.columns(4)
    for col, eid in zip(cols, ss.options):
        e = ENV_BY_ID[eid]
        with col:
            html(
                f'<div class="card"><div class="island">{pixel.island(e["emblem"], e["grass"], e["accent"])}</div>'
                f'<div class="cname">{e["name"]}</div><div class="cdesc">{e["blurb"]}</div></div>'
            )
            st.button("상륙!", key=f"env_{eid}", on_click=pick_env, args=(eid,), width="stretch")


def scene_sampling():
    e = ENV_BY_ID[ss.env]
    html(
        f'<div class="center"><div class="h">{e["name"]}에 도착!</div>'
        '<div class="sub">물을 한 컵 떠서 광집게에 넣어 볼까요?</div>'
        f'{trap_art()}</div>'
    )
    _, mid, _ = st.columns([1, 1, 1])
    with mid:
        go_btn = st.button("레이저 켜기", width="stretch")
    if go_btn:
        msgs = ["시료를 슬라이드에 올리는 중...", "레이저를 한 점에 모으는 중...",
                "입자 포획 성공! 위치를 기록해요", "힘과 전하를 계산하는 중..."]
        bar = st.progress(0)
        note = st.empty()
        for i, m in enumerate(msgs, 1):
            note.markdown(f'<div class="center sub">{m}</div>', unsafe_allow_html=True)
            bar.progress(int(i / len(msgs) * 100))
            time.sleep(0.6)
        go("report")
        st.rerun()


def psd_chart(env):
    fc = corner_frequency(env)
    f = np.logspace(0, 5, 120)
    s = 1 / (1 + (f / fc) ** 2)
    df = pd.DataFrame({"주파수 (Hz)": f, "파워 (상대값)": s})
    line = alt.Chart(df).mark_line(color="#ffd166", strokeWidth=3).encode(
        x=alt.X("주파수 (Hz)", scale=alt.Scale(type="log")),
        y=alt.Y("파워 (상대값)", scale=alt.Scale(type="log")),
    )
    rule = alt.Chart(pd.DataFrame({"x": [fc]})).mark_rule(color="#ff8fa3", strokeDash=[4, 4]).encode(
        x=alt.X("x:Q", scale=alt.Scale(type="log"))
    )
    st.altair_chart((line + rule).properties(height=210), width="stretch")
    return fc


def scene_report():
    e = ENV_BY_ID[ss.env]
    tags = "、".join(TAG_LABEL[t] for t in e["tags"]) or "뚜렷한 용존 오염물질 없음"
    html(f'<div class="h">{e["name"]} 탐사 노트</div>')
    html(
        '<div class="pxbox"><div class="cname">환경 정보</div><table class="t">'
        f'<tr><td>처리 목표</td><td>{e["goal"]}</td></tr>'
        f'<tr><td>주요 오염원</td><td>{e["pollutants"]}</td></tr>'
        f'<tr><td>시설 규모</td><td>{e["scale"]}</td></tr>'
        f'<tr><td>녹아 있는 물질</td><td>{tags}</td></tr>'
        f'<tr><td>분해 가능 유기물</td><td>약 {int(e["biodegradability"] * 100)}%</td></tr>'
        f'<tr><td>현장 메모</td><td>{e["note"]}</td></tr>'
        '</table></div>'
    )
    rows = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in clues(e))
    html(f'<div class="pxbox"><div class="cname">광집게 측정 결과</div><table class="t">{rows}</table></div>')
    html('<div class="pxbox"><div class="cname">붙잡은 입자의 떨림 (파워 스펙트럼)</div>'
         '<div class="reason">레이저 덫 안에서 입자가 떨리는 정도를 주파수별로 나타낸 그래프예요. '
         '꺾이는 지점(코너 주파수)으로 덫이 얼마나 단단한지(트랩 강성)를 알 수 있어요.</div></div>')
    fc = psd_chart(e)
    html(f'<div class="reason">트랩 강성 약 {e["trap_k_pN_um"]} pN/µm → 코너 주파수 약 {fc:,.0f} Hz '
         '(물 25℃, 입자 크기로 계산한 학습용 근사)</div>')
    html("<br>")
    _, mid, _ = st.columns([1, 1, 1])
    with mid:
        st.button("공정 고르러 가기", on_click=go, args=("choose",), width="stretch")


def scene_choose():
    e = ENV_BY_ID[ss.env]
    html(f'<div class="center"><div class="h">{e["name"]}에 알맞은 공정은?</div>'
         '<div class="sub">탐사 노트를 떠올리며 하나를 골라요</div></div>')
    ids = list(PROCESSES)
    for i in range(0, len(ids), 3):
        cols = st.columns(3)
        for col, pid in zip(cols, ids[i:i + 3]):
            with col:
                html(f'<div class="card" style="min-height:140px"><div class="cname">{PROCESSES[pid]["name"]}</div>'
                     f'<div class="cdesc">{PROCESSES[pid]["desc"]}</div></div>')
                st.button("이 공정으로!", key=f"pick_{pid}", on_click=pick_process, args=(pid,),
                          width="stretch")
    st.button("탐사 노트 다시 보기", on_click=go, args=("report",))


def reasons_html(items):
    if not items:
        return '<div class="reason">이 공정에 특별히 유리하거나 불리한 단서가 없었어요.</div>'
    lines = []
    for d, t in sorted(items, key=lambda x: -x[0]):
        cls = "pos" if d > 0 else "neg"
        lines.append(f'<div class="reason"><span class="{cls}">{d:+d}</span> {t}</div>')
    return "".join(lines)


def scene_result():
    e = ENV_BY_ID[ss.env]
    res = evaluate(e)
    ordered, grade = rank_and_grade(res, ss.choice)
    best = ordered[0]
    cls = {"최적": "g-best", "차선": "g-mid", "부적합": "g-bad"}[grade]
    msg = {"최적": "정답이에요! 가장 알맞은 공정을 골랐어요.",
           "차선": "나쁘지 않아요! 하지만 더 알맞은 공정이 있어요.",
           "부적합": "아쉬워요. 이 환경에는 맞지 않는 공정이에요."}[grade]
    html(f'<div class="grade {cls}">{grade}<div style="font-size:14px;margin-top:6px">{msg}</div></div>')

    bars = []
    for pid in ordered:
        sc = res[pid]["score"]
        mark = "best" if pid == best else ("mine" if pid == ss.choice else "")
        tag = " ★" if pid == best else (" ◀ 내 선택" if pid == ss.choice else "")
        bars.append(f'<div class="bar"><div class="lab">{PROCESSES[pid]["name"]}{tag}</div>'
                    f'<div class="track"><div class="fill {mark}" style="width:{sc}%"></div></div>'
                    f'<div class="sc">{sc}</div></div>')
    html(f'<div class="pxbox"><div class="cname">공정별 적합도 점수</div>{"".join(bars)}</div>')

    html(f'<div class="pxbox"><div class="cname">가장 알맞은 공정: {PROCESSES[best]["name"]}</div>'
         f'{reasons_html(res[best]["reasons"])}</div>')
    if ss.choice != best:
        html(f'<div class="pxbox"><div class="cname">내가 고른 공정: {PROCESSES[ss.choice]["name"]}</div>'
             f'{reasons_html(res[ss.choice]["reasons"])}</div>')

    summary = " / ".join(f"{a} {b}" for a, b, _ in clues(e)[1:5])
    html(f'<div class="pxbox"><div class="cname">핵심 단서 요약</div><div class="reason">{summary}</div></div>')
    html(f'<div class="reason" style="opacity:.8">{DATA_NOTE} (출처: {e["source"]})</div><br>')

    c1, c2 = st.columns(2)
    with c1:
        st.button("다시 탐사하기", on_click=new_round, width="stretch")
    with c2:
        st.button("처음으로", on_click=go, args=("title",), width="stretch")


SCENES = dict(title=scene_title, select=scene_select, sampling=scene_sampling,
              report=scene_report, choose=scene_choose, result=scene_result)
SCENES[ss.scene]()
