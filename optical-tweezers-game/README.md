# 반짝반짝 광집게 탐사대 (프로토타입)

광집게(광학 집게)로 얻은 입자 특성을 읽고 환경기초시설(하수처리시설) 계획 단계의 공정을 고르는 도트 그래픽 학습 게임입니다.

## 실행
```bash
pip install -r requirements.txt
streamlit run app.py
```

## GitHub + Streamlit Community Cloud 배포
1. 이 폴더를 GitHub 저장소에 올립니다.
2. https://share.streamlit.io 에서 저장소를 연결하고 main file path를 `app.py`로 지정합니다.

## 구조
- `app.py`: 화면(장면) 전환과 스타일
- `data.py`: 환경 12종 데이터 (교육용 대표값 → 논문 값으로 교체 필요, `source` 칸에 출처 기록)
- `scoring.py`: 공정 점수 규칙과 근거 문장
- `pixel.py`: 도트 스프라이트 (문자 격자 → SVG)

## 다음 할 일
- [ ] `data.py` 수치를 논문/보고서 값으로 교체하고 출처 기록
- [ ] 점수 규칙의 임계값에 문헌 근거 연결
- [ ] 시료 채취 미니게임(레이저로 입자 포획) 추가
- [ ] 효과음/BGM, 도트 캐릭터 다듬기
