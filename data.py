"""환경 6종 데이터 (연구 근거를 찾을 수 있는 환경만 남겼어요).

주의: 입자 크기, 표면전하(ζ), 부착력, 트랩 강성 같은 구체적인 수치는 아직 '교육용 대표값'입니다.
공정 선택의 방향과 근거는 EVIDENCE의 문헌에서 가져왔어요. 수치를 논문 값으로 바꿀 때는
각 환경의 "source"와 EVIDENCE를 함께 갱신해 주세요.
"""

DATA_NOTE = (
    "입자 수치는 학습용 대표값이에요. 실제 시설 계획에는 현장 시료 측정, 문헌 검토, 파일럿 테스트가 꼭 필요해요."
)

ENVIRONMENTS = [
    {'id': 'market', 'name': '시장·식당가', 'blurb': '기름과 음식물이 넘치는 먹자골목', 'scale': '소규모', 'goal': '유분과 부유물 제거', 'pollutants': '식용유, 음식물 찌꺼기', 'particle': {'type': '유분 방울', 'size_um': 15, 'zeta_mV': -35, 'adhesion_pN': 40, 'density': 'lighter', 'raman': None}, 'trap_k_pN_um': 30, 'biodegradability': 0.5, 'tags': ['oil'], 'note': '기름이 굳어 관을 막기도 해요.', 'source': '문헌 근거 일부 반영 (수치는 교육용 대표값)', 'bg': '#fff0d6'},
    {'id': 'laundry', 'name': '세탁소 거리', 'blurb': '빨래에서 보송한 섬유가 떨어지는 곳', 'scale': '소규모', 'goal': '미세섬유(미세플라스틱) 유출 줄이기', 'pollutants': '합성섬유 조각, 세제', 'particle': {'type': '합성 미세섬유', 'size_um': 50, 'zeta_mV': -15, 'adhesion_pN': 12, 'density': 'similar', 'raman': '폴리에스터(PET) 확인'}, 'trap_k_pN_um': 20, 'biodegradability': 0.1, 'tags': ['fiber'], 'note': '라만 분석으로 재질을 확인했어요. 실제 섬유 길이는 100 µm가 넘는 경우가 많아요.', 'source': '문헌 근거 일부 반영 (수치는 교육용 대표값)', 'bg': '#e4f4fc'},
    {'id': 'port', 'name': '항구 마을', 'blurb': '바닷물과 기름이 섞이는 어촌', 'scale': '소규모', 'goal': '유분 제거와 염분 대응', 'pollutants': '선박 유류, 수산물 세척수, 염분', 'particle': {'type': '유분 방울(염분 환경)', 'size_um': 10, 'zeta_mV': -25, 'adhesion_pN': 30, 'density': 'lighter', 'raman': None}, 'trap_k_pN_um': 28, 'biodegradability': 0.3, 'tags': ['oil', 'salt'], 'note': '염분이 높아 미생물이 힘들어해요.', 'source': '문헌 근거 일부 반영 (수치는 교육용 대표값)', 'bg': '#dff3fb'},
    {'id': 'road', 'name': '큰 도로 옆', 'blurb': '비 오면 도로 먼지가 쓸려 오는 곳', 'scale': '대규모', 'goal': '우수(빗물) 속 부유물과 타이어 마모 입자 제거', 'pollutants': '타이어 마모 입자, 도로 먼지', 'particle': {'type': '타이어 마모 입자(광집게로 포획 가능한 작은 입자)', 'size_um': 5, 'zeta_mV': -8, 'adhesion_pN': 35, 'density': 'heavier', 'raman': '합성고무 성분 확인'}, 'trap_k_pN_um': 18, 'biodegradability': 0.1, 'tags': [], 'note': '비가 올 때만 한꺼번에 몰려와요. 굵은 입자(100 µm 이상)는 질량의 대부분이지만 광집게는 작은 입자를 봐요.', 'source': '문헌 근거 일부 반영 (수치는 교육용 대표값)', 'bg': '#eceff3'},
    {'id': 'hospital', 'name': '큰 병원 옆 동네', 'blurb': '약 성분이 섞여 나오는 곳', 'scale': '중규모', 'goal': '미량 의약물질 줄이기', 'pollutants': '항생제·진통제 등 의약물질, 소독제', 'particle': {'type': '아주 작은 콜로이드', 'size_um': 0.5, 'zeta_mV': -15, 'adhesion_pN': 10, 'density': 'similar', 'raman': None}, 'trap_k_pN_um': 35, 'biodegradability': 0.4, 'tags': ['pharma'], 'note': '입자보다 녹아 있는 물질이 문제예요.', 'source': '문헌 근거 일부 반영 (수치는 교육용 대표값)', 'bg': '#e6f7f3'},
    {'id': 'dye', 'name': '염색 단지', 'blurb': '알록달록 물감이 흘러나오는 곳', 'scale': '중규모', 'goal': '색도와 난분해성 유기물 제거', 'pollutants': '합성 염료, 조제 약품', 'particle': {'type': '염료 응집체', 'size_um': 0.8, 'zeta_mV': -18, 'adhesion_pN': 15, 'density': 'similar', 'raman': None}, 'trap_k_pN_um': 40, 'biodegradability': 0.2, 'tags': ['dye'], 'note': '색이 진해 햇빛이 물속에 안 들어가요.', 'source': '문헌 근거 일부 반영 (수치는 교육용 대표값)', 'bg': '#efe6fb'},
]

ENV_BY_ID = {e["id"]: e for e in ENVIRONMENTS}

DENSITY_LABEL = {"lighter": "물보다 가벼움", "similar": "물과 비슷함", "heavier": "물보다 무거움"}
TAG_LABEL = {
    "oil": "유분", "salt": "높은 염분", "heavy_metal": "중금속",
    "dye": "염료", "pharma": "의약물질", "fiber": "섬유상 입자",
}

# 문헌 근거 (직접 풀어 쓴 요약입니다. 원문 수치는 반드시 원문에서 다시 확인하세요.)
EVIDENCE = {
    'laundry': [
        ('폴리에스터 미세섬유(길이 약 105~1325 µm)는 명반 응집·침전으로 pH 7에서 99% 이상 제거됐고, pH가 높아지면 제거율이 떨어졌어요.',
         'Abi Farraj 외, 2024, Cambridge Open Engage 프리프린트 (Lapointe 외 선행연구 인용)'),
        ('세탁 폐수에서 응집과 한외여과(UF)를 함께 쓰면 미세플라스틱 제거에 시너지가 있었고, 염화철 응집제로 최대 98.3% 제거됐어요.',
         'Membranes 2024, 14 (세탁 폐수 응집+막 병행 실험)'),
        ('광집게와 라만 분광을 결합하면 20 µm 이하 작은 미세플라스틱의 재질을 하나씩 확인할 수 있어요.',
         'Gillibert 외, Raman Tweezers for small microplastics and nanoplastics in seawater (Preprints.org)'),
    ],
    'road': [
        ('타이어·도로 마모 입자(TRWP)는 타이어 고무와 다른 입자가 엉긴 덩어리이며, 질량 기준으로는 100 µm가 넘는 굵은 입자가 대부분이에요.',
         'Water Research 2020, 185:116262'),
        ('광집게+라만으로 타이어 마모 입자 하나를 붙잡아 수 µm에서 약 500 nm 크기까지 분석한 연구가 있어요.',
         'Environ. Sci.: Nano 2021, DOI 10.1039/d1en00553g'),
        ('TRWP는 대부분의 다른 미세플라스틱보다 밀도가 높아요.',
         'Wilkinson 외, Front. Environ. Sci. 2023, 10.3389/fenvs.2023.1258922'),
    ],
    'market': [
        ('유화된 기름방울은 pH 5~10에서 음전하를 띠고, 알루미늄염 응집제로 전하 크기를 줄여 불안정하게 만든 뒤 부상시키면 분리가 잘돼요.',
         'Al-Shamrani 외, 2002, DAF 유화 폐수 연구 (서지 정보는 원문 확인 필요)'),
        ('미세기포는 기름방울과 충돌 효율이 높고 한 번 붙으면 잘 떨어지지 않아 유화액 분리에 유리했어요.',
         'Yasuda & Haneda, J. Chem. Eng. Japan 48(3)'),
    ],
    'port': [
        ('기름방울-기포 부착은 염분, pH, 계면활성제에 따라 달라지고 부상 효율을 좌우해요.',
         'Separations 2025, 12, 174'),
    ],
    'hospital': [
        ('병원 폐수는 MBR 뒤에 분말활성탄이나 오존을 붙이면 대부분의 의약성분이 제거됐어요. 활성탄 조합이 가장 효율적, 오존 조합이 가장 경제적이었어요.',
         'Nielsen 외, Water Sci. Technol. 67(4):854-862, 2013'),
    ],
    'dye': [
        ('응집으로 전처리한 화학공장 폐수는 분말활성탄 흡착이 오존·펜톤 등 산화법보다 COD·색도 제거가 좋았어요.',
         'Güneş 외, 흡착·오존·고도산화 비교 연구 (PMC8326475)'),
        ('염료 폐수는 한 가지 공정만으로 부족해 응집·흡착·막 등을 조합한 하이브리드 처리가 널리 연구돼요.',
         'Comparison of dye wastewater treatment methods: A review (GSCARR, 2022)'),
    ],
}
for _e in ENVIRONMENTS:
    _e["evidence"] = EVIDENCE.get(_e["id"], [])
    _e["source"] = "문헌 근거 일부 반영 (입자 수치는 교육용 대표값)"
