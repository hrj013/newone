"""공정 점수 계산: 광집게 측정값 + 수질 정보 -> 공정별 점수와 근거."""
import math

PROCESSES = {
    "coag": dict(name="응집·침전", desc="약품으로 작은 입자를 뭉쳐서 가라앉혀요."),
    "daf": dict(name="용존공기부상(DAF)", desc="미세 기포를 붙여 가벼운 입자를 위로 띄워 걷어내요."),
    "filter": dict(name="급속 여과", desc="모래층에 물을 통과시켜 입자를 걸러요."),
    "membrane": dict(name="막여과(UF/MBR)", desc="아주 작은 구멍의 막으로 입자를 확실히 걸러요. 에너지와 관리비가 커요."),
    "bio": dict(name="활성슬러지(생물학적 처리)", desc="미생물이 유기물을 먹어서 분해해요."),
    "carbon": dict(name="활성탄 흡착", desc="숯의 미세한 구멍에 녹은 물질을 붙잡아요."),
    "aop": dict(name="고도산화(AOP)", desc="강한 산화력으로 분해하기 어려운 물질을 끊어요. 비용이 커요."),
}

BASE = {"coag": 20, "daf": 15, "filter": 20, "membrane": 25, "bio": 10, "carbon": 10, "aop": 10}


def corner_frequency(env, eta=0.00089):
    """트랩 강성 k와 입자 크기로 코너 주파수 f_c = k / (2πγ) 를 계산 (학습용 근사)."""
    a = min(env["particle"]["size_um"] / 2, 3.0) * 1e-6  # m (큰 입자는 3 µm로 제한)
    gamma = 6 * math.pi * eta * a
    k = env["trap_k_pN_um"] * 1e-6  # N/m
    return k / (2 * math.pi * gamma)


def evaluate(env):
    p = env["particle"]
    size, zeta, adh, dens = p["size_um"], p["zeta_mV"], p["adhesion_pN"], p["density"]
    z = abs(zeta)
    bio = env["biodegradability"]
    tags = set(env["tags"])
    R = {k: [] for k in PROCESSES}

    def add(k, d, t):
        R[k].append((d, t))

    # 응집·침전
    if z >= 25 and size < 10:
        add("coag", 25, f"표면전하가 {zeta:+.0f} mV로 커서 입자끼리 서로 밀어내요. 응집제로 전하를 중화해 뭉쳐야 해요.")
    elif z < 10:
        add("coag", 10, f"표면전하가 {zeta:+.0f} mV로 작아 입자가 비교적 잘 뭉쳐요.")
    if dens == "heavier":
        add("coag", 20, "물보다 무거워서 뭉치면 잘 가라앉아요.")
    elif dens == "similar":
        add("coag", 5, "밀도가 물과 비슷해 침강은 느리지만 플록이 되면 가라앉아요.")
    else:
        add("coag", -20, "물보다 가벼워서 뭉쳐도 잘 가라앉지 않아요.")
    if size < 0.3:
        add("coag", -10, f"입자가 {size} µm로 나노 수준이라 플록을 만들기 어려워요.")
    if "heavy_metal" in tags:
        add("coag", 10, "녹아 있는 중금속은 약품과 반응해 고체가 되어 함께 제거돼요.")
    if "dye" in tags:
        add("coag", 5, "일부 염료는 응집 과정에서 함께 제거돼요.")

    # 용존공기부상
    if dens == "lighter":
        add("daf", 35, "물보다 가벼워서 미세 기포에 실려 위로 떠올라요.")
    elif dens == "heavier":
        add("daf", -15, "물보다 무거워서 기포로 띄우기엔 불리해요.")
    if adh >= 25:
        add("daf", 15, f"부착력이 {adh} pN으로 커서(소수성) 기포에 잘 달라붙어요.")
    if "oil" in tags:
        add("daf", 20, "유분은 부상 분리가 가장 잘 맞아요.")

    # 급속 여과
    if size >= 5:
        add("filter", 25, f"입자가 {size} µm로 커서 모래층에 잘 걸려요.")
    elif size < 1:
        add("filter", -20, f"입자가 {size} µm로 작아 모래층 사이로 빠져나가요.")
    if "fiber" in tags:
        add("filter", 15, "섬유상 입자는 여재 사이에서 엉켜 잘 걸려요.")
    if z >= 25 and size < 5:
        add("filter", -10, "전하 반발이 커서 여재에 잘 붙지 않아요. 앞단에 응집이 필요해요.")
    if adh >= 20 and size >= 1:
        add("filter", 10, f"부착력이 {adh} pN으로 커서 여재 표면에 잘 붙잡혀요.")

    # 막여과
    if size >= 0.1:
        add("membrane", 25, "입자가 막 구멍(UF 약 0.01~0.1 µm)보다 커서 물리적으로 확실히 걸러져요.")
    if adh >= 25:
        add("membrane", -25, f"부착력이 {adh} pN으로 커서 막 표면에 달라붙어 막이 쉽게 오염돼요.")
    if tags & {"pharma", "dye", "heavy_metal"}:
        add("membrane", -15, "녹아 있는 물질은 막을 그냥 통과해요.")
    if bio >= 0.6:
        add("membrane", 5, "유기물이 많아 생물반응과 막을 묶은 MBR로 쓸 수 있어요.")

    # 활성슬러지
    if bio >= 0.6:
        add("bio", 50, "분해 가능한 유기물이 많아 미생물이 잘 먹고 처리해요.")
    elif bio >= 0.3:
        add("bio", 20, "유기물 일부는 미생물이 분해할 수 있어요.")
    elif bio < 0.2:
        add("bio", -15, "미생물이 분해하기 어려운 물질이 대부분이에요.")
    if "heavy_metal" in tags:
        add("bio", -25, "중금속은 미생물에게 독성이에요.")
    if "salt" in tags:
        add("bio", -20, "높은 염분은 미생물 활동을 방해해요.")
    if "pharma" in tags:
        add("bio", -10, "의약물질은 미생물이 분해하기 어렵고 독성 우려도 있어요.")
    if "dye" in tags:
        add("bio", -5, "염료는 생물학적으로 분해되기 어려워요.")
    if "oil" in tags:
        add("bio", -10, "유분이 많으면 미생물 처리에 부담이 돼요.")

    # 활성탄 흡착
    if "pharma" in tags:
        add("carbon", 50, "미량 의약물질은 활성탄 흡착이 효과적이에요.")
    if "dye" in tags:
        add("carbon", 40, "염료 분자는 숯의 미세 구멍에 잘 붙어요.")
    if "heavy_metal" in tags:
        add("carbon", 5, "일부 흡착되지만 전용 처리가 더 좋아요.")
    if size >= 10:
        add("carbon", -10, "큰 입자가 많으면 숯 구멍을 막아요. 앞단 제거가 필요해요.")
    if not tags & {"pharma", "dye"}:
        add("carbon", -5, "녹아 있는 미량 유해물질이 뚜렷하지 않아 활용도가 낮아요.")

    # 고도산화
    if "pharma" in tags:
        add("aop", 35, "의약물질처럼 분해하기 어려운 물질을 산화로 끊을 수 있어요.")
    if "dye" in tags:
        add("aop", 30, "염료의 색을 내는 구조를 산화로 끊을 수 있어요.")
    if bio >= 0.6:
        add("aop", -15, "생물학적 처리로 충분한데 비용만 많이 들어요.")
    if size >= 10:
        add("aop", -10, "입자가 많으면 산화제가 낭비돼요. 앞단 제거가 필요해요.")
    if not tags & {"pharma", "dye"}:
        add("aop", -5, "분해해야 할 난분해성 물질이 뚜렷하지 않아요.")

    out = {}
    for k in PROCESSES:
        score = BASE[k] + sum(d for d, _ in R[k])
        out[k] = dict(score=max(0, min(100, score)), reasons=R[k])
    return out


def rank_and_grade(results, choice):
    """최고점, 내 선택 등급(최적/차선/부적합)을 계산."""
    ordered = sorted(results, key=lambda k: results[k]["score"], reverse=True)
    best_score = results[ordered[0]]["score"]
    mine = results[choice]["score"]
    if mine >= best_score:
        grade = "최적"
    elif mine >= best_score - 15:
        grade = "차선"
    else:
        grade = "부적합"
    return ordered, grade


def clues(env):
    """광집게 측정값을 쉬운 말로 풀어 주는 단서 목록 (이름, 값, 뜻)."""
    from data import DENSITY_LABEL

    p = env["particle"]
    zeta = p["zeta_mV"]
    z = abs(zeta)
    items = [
        ("입자 종류", p["type"], "광집게로 붙잡아 관찰한 대표 입자예요."),
        ("크기", f'{p["size_um"]} µm', "작을수록 걸러내기 어렵고, 클수록 여과로 잘 걸려요."),
        ("표면전하(ζ)", f"{zeta:+.0f} mV",
         "절댓값이 크면 입자끼리 밀어내서 잘 안 뭉쳐요." if z >= 25 else
         "절댓값이 작아 입자가 비교적 잘 뭉쳐요." if z < 10 else "보통 수준이에요."),
        ("부착력", f'{p["adhesion_pN"]} pN',
         "크면 막이나 여재, 기포에 잘 달라붙어요. 막에는 오염 위험이 커져요." if p["adhesion_pN"] >= 25 else
         "달라붙는 힘이 약한 편이에요."),
        ("밀도(물 대비)", DENSITY_LABEL[p["density"]],
         "가벼우면 위로 뜨고 무거우면 가라앉아요."),
    ]
    if p.get("raman"):
        items.append(("라만 분석", p["raman"], "입자의 재질을 지문처럼 확인했어요."))
    return items
