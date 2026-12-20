"""환경 12종 데이터.

주의: 아래 수치는 '교육용 대표값'입니다. 실제 논문/보고서 값으로 교체하세요.
교체할 때는 각 환경의 "source" 칸에 출처(저자, 연도, 제목)를 적어 주세요.
- 광집게로 직접 측정된 값이 드문 항목(트랩 강성 등)은 물리식 환산값으로 표시하세요.
"""

DATA_NOTE = (
    "이 게임의 수치는 학습용 대표값이에요. 실제 시설 계획에는 현장 시료 측정, "
    "문헌 검토, 파일럿 테스트가 꼭 필요해요."
)

PLACEHOLDER_SOURCE = "출처 확인 필요 (교육용 대표값)"

# density: lighter(물보다 가벼움) / similar(비슷) / heavier(무거움)
# tags: oil, salt, heavy_metal, dye, pharma (녹아 있는 물질), fiber (섬유상 입자)
# biodegradability: 0~1 (미생물이 분해 가능한 유기물 비율 추정)
ENVIRONMENTS = [
    dict(id="residential", name="주택가 마을", emblem="house", grass="#7bd389", accent="#ff8fa3",
         blurb="평범한 가정 하수가 모이는 동네",
         scale="중규모", goal="BOD·SS를 방류 기준 이하로 처리",
         pollutants="음식물 찌꺼기, 세제, 생활 유기물",
         particle=dict(type="유기물 콜로이드", size_um=3, zeta_mV=-20, adhesion_pN=8, density="similar", raman=None),
         trap_k_pN_um=45, biodegradability=0.8, tags=[], note="유량이 아침·저녁에 크게 변해요.",
         source=PLACEHOLDER_SOURCE),
    dict(id="market", name="시장·식당가", emblem="drop", grass="#f4c95d", accent="#ffb347",
         blurb="기름과 음식물이 넘치는 먹자골목",
         scale="소규모", goal="유분과 부유물 제거",
         pollutants="식용유, 음식물 찌꺼기",
         particle=dict(type="유분 방울", size_um=15, zeta_mV=-35, adhesion_pN=40, density="lighter", raman=None),
         trap_k_pN_um=30, biodegradability=0.5, tags=["oil"], note="기름이 굳어 관을 막기도 해요.",
         source=PLACEHOLDER_SOURCE),
    dict(id="laundry", name="세탁소 거리", emblem="shirt", grass="#8ecae6", accent="#ffffff",
         blurb="빨래에서 보송한 섬유가 떨어지는 곳",
         scale="소규모", goal="미세섬유(미세플라스틱) 유출 줄이기",
         pollutants="합성섬유 조각, 세제",
         particle=dict(type="합성 미세섬유", size_um=50, zeta_mV=-15, adhesion_pN=12, density="similar", raman="폴리에스터(PET) 확인"),
         trap_k_pN_um=20, biodegradability=0.1, tags=["fiber"], note="라만 분석으로 재질을 확인했어요.",
         source=PLACEHOLDER_SOURCE),
    dict(id="hospital", name="큰 병원 옆 동네", emblem="cross", grass="#9be3d7", accent="#ff6b6b",
         blurb="약 성분이 섞여 나오는 곳",
         scale="중규모", goal="미량 의약물질 줄이기",
         pollutants="항생제·진통제 등 의약물질, 소독제",
         particle=dict(type="아주 작은 콜로이드", size_um=0.5, zeta_mV=-15, adhesion_pN=10, density="similar", raman=None),
         trap_k_pN_um=35, biodegradability=0.4, tags=["pharma"], note="입자보다 녹아 있는 물질이 문제예요.",
         source=PLACEHOLDER_SOURCE),
    dict(id="plating", name="도금 공단", emblem="gear", grass="#b0b8c8", accent="#c9a227",
         blurb="금속 이온이 녹아 있는 공장 지대",
         scale="중규모", goal="중금속 제거",
         pollutants="구리·니켈 등 중금속, 산성 폐액",
         particle=dict(type="금속 수산화물 입자", size_um=1, zeta_mV=28, adhesion_pN=10, density="heavier", raman=None),
         trap_k_pN_um=60, biodegradability=0.05, tags=["heavy_metal"], note="중금속은 미생물에게 독이 돼요.",
         source=PLACEHOLDER_SOURCE),
    dict(id="dye", name="염색 단지", emblem="flask", grass="#c3a6ff", accent="#ff5fa2",
         blurb="알록달록 물감이 흘러나오는 곳",
         scale="중규모", goal="색도와 난분해성 유기물 제거",
         pollutants="합성 염료, 조제 약품",
         particle=dict(type="염료 응집체", size_um=0.8, zeta_mV=-18, adhesion_pN=15, density="similar", raman=None),
         trap_k_pN_um=40, biodegradability=0.2, tags=["dye"], note="색이 진해 햇빛이 물속에 안 들어가요.",
         source=PLACEHOLDER_SOURCE),
    dict(id="livestock", name="축산 마을", emblem="cow", grass="#a8d672", accent="#d98c5f",
         blurb="진한 분뇨 폐수가 나오는 농장 동네",
         scale="소규모", goal="고농도 유기물·영양염류 처리",
         pollutants="가축 분뇨, 질소·인",
         particle=dict(type="분뇨 고형물", size_um=20, zeta_mV=-12, adhesion_pN=15, density="heavier", raman=None),
         trap_k_pN_um=25, biodegradability=0.9, tags=[], note="냄새와 질소·인 관리가 중요해요.",
         source=PLACEHOLDER_SOURCE),
    dict(id="port", name="항구 마을", emblem="anchor", grass="#6ec6ca", accent="#3a6ea5",
         blurb="바닷물과 기름이 섞이는 어촌",
         scale="소규모", goal="유분 제거와 염분 대응",
         pollutants="선박 유류, 수산물 세척수, 염분",
         particle=dict(type="유분 방울(염분 환경)", size_um=10, zeta_mV=-25, adhesion_pN=30, density="lighter", raman=None),
         trap_k_pN_um=28, biodegradability=0.3, tags=["oil", "salt"], note="염분이 높아 미생물이 힘들어해요.",
         source=PLACEHOLDER_SOURCE),
    dict(id="chip", name="반도체 단지", emblem="chip", grass="#9aa5ff", accent="#4cc9f0",
         blurb="나노 입자가 떠다니는 첨단 공단",
         scale="중규모", goal="나노 입자 제거와 재이용",
         pollutants="연마 슬러리(실리카 나노입자), 세정액",
         particle=dict(type="나노 실리카", size_um=0.1, zeta_mV=-40, adhesion_pN=5, density="similar", raman=None),
         trap_k_pN_um=30, biodegradability=0.0, tags=[], note="입자가 너무 작아 눈으로 보이지 않아요.",
         source=PLACEHOLDER_SOURCE),
    dict(id="road", name="큰 도로 옆", emblem="car", grass="#8d99ae", accent="#ef476f",
         blurb="비 오면 도로 먼지가 쓸려 오는 곳",
         scale="대규모", goal="우수(빗물) 속 부유물과 타이어 마모 입자 제거",
         pollutants="타이어 마모 입자, 도로 먼지",
         particle=dict(type="타이어 마모 입자", size_um=30, zeta_mV=-8, adhesion_pN=35, density="heavier", raman="합성고무 성분 확인"),
         trap_k_pN_um=18, biodegradability=0.1, tags=[], note="비가 올 때만 한꺼번에 몰려와요.",
         source=PLACEHOLDER_SOURCE),
    dict(id="tourist", name="관광지 해변 마을", emblem="sun", grass="#ffd97d", accent="#ff9f1c",
         blurb="성수기와 비수기 차이가 큰 휴양지",
         scale="중규모", goal="계절별 부하 변동에 대응",
         pollutants="숙박·음식점 하수, 선크림 성분",
         particle=dict(type="유기물 입자", size_um=5, zeta_mV=-18, adhesion_pN=10, density="similar", raman=None),
         trap_k_pN_um=32, biodegradability=0.75, tags=[], note="여름엔 하수가 몇 배로 늘어요.",
         source=PLACEHOLDER_SOURCE),
    dict(id="apartment", name="신도시 아파트", emblem="building", grass="#b7e4c7", accent="#74c69d",
         blurb="깔끔하고 일정한 도시 하수",
         scale="대규모", goal="안정적인 고도 처리와 방류수질 확보",
         pollutants="생활 유기물, 질소·인",
         particle=dict(type="미세 유기물 입자", size_um=2, zeta_mV=-15, adhesion_pN=6, density="similar", raman=None),
         trap_k_pN_um=50, biodegradability=0.85, tags=[], note="부지가 좁아 컴팩트한 시설이 필요해요.",
         source=PLACEHOLDER_SOURCE),
]

ENV_BY_ID = {e["id"]: e for e in ENVIRONMENTS}

DENSITY_LABEL = {"lighter": "물보다 가벼움", "similar": "물과 비슷함", "heavier": "물보다 무거움"}
TAG_LABEL = {
    "oil": "유분", "salt": "높은 염분", "heavy_metal": "중금속",
    "dye": "염료", "pharma": "의약물질", "fiber": "섬유상 입자",
}
