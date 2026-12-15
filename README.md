# x-neural-atlas-1213

X(@SashaSawX / Sasha Saw)의 50초 클립 — Three.js 단일 HTML 'Neural Atlas'로 Qwen4-35B-A3B 40개 디코더 레이어를 토큰 하나로 통과시키는 시각화 — 을 rea-video로 분해한 4개 언어 해부 사이트.

- 라이브: https://dogebi.github.io/x-neural-atlas-1213/ (ko) · /en/ · /zh/ · /ja/
- 원본 포스트: https://x.com/SashaSawX/status/2131923400427753764
- 원본 프로젝트: https://github.com/SashaSaw/qwen-atlas
- 형식: 3340×2160 · 50.201s · 평균 54.78fps(2750프레임, 가변) · H.264 ~14.5Mbps · 무음

## 구성

- `scripts/build.py` + `scripts/scene_content.py` — 4개 언어 index.html, 03 절 장면 재구성 위젯·해부 표·팔레트·모션 카드·모션 효과 클립 프레임 4장, 언어별 변화 곡선 SVG
- `scene.js` — 03 절 인터랙티브 캔버스 재구성(레이어 40개, 토큰 펄스, 궤도 카메라, Token inspector, 타임라인)
- `scripts/make_svgs.py` + `charts.json` — 파라미터 구성 스택 SVG
- `styles.css`(FileOS 다크/라이트) · `theme.js` — 테마 토글
- `assets/frames/` 프레임 · `assets/svg/<lang>/` 차트
- `src/`·`out/`·`out_small/`은 gitignore (원본 mp4와 rea-video 작업물 비배포)

## 갱신

```
python3 scripts/make_svgs.py --spec charts.json --out assets/svg
python3 scripts/build.py
git add -A && git commit -m "..." && git push origin main
```
