#!/usr/bin/env python3
"""x-neural-atlas-1213 — X(@SashaSawX) 50초 Three.js 'Neural Atlas' 데모 해부, 4개 언어."""
import html, json, pathlib, sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from scene_content import SCENE, TOKENS, PROBS, IDS

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATE = "2026.12.15"
SLUG = "x-neural-atlas-1213"
BASE = f"https://dogebi.github.io/{SLUG}/"
POST = "https://x.com/SashaSawX/status/2131923400427753764"
REPO = "https://github.com/SashaSaw/qwen-atlas"
AUTHOR = "Sasha Saw (@SashaSawX)"

PERSEC = [0.69, 0.73, 0.87, 1.42, 0.66, 1.0, 0.96, 0.61, 1.1, 8.31, 3.48, 6.5, 4.21, 7.62, 6.4, 5.37, 8.25, 0.66, 4.78, 8.32, 7.9, 9.91, 8.24, 8.22, 8.29, 9.71, 9.32, 9.8, 0.66, 2.12, 1.99, 1.8, 2.48, 1.98, 1.94, 2.12, 1.05, 5.27, 5.99, 8.24, 5.88, 4.87, 8.81, 11.55, 8.94, 7.17, 4.06, 2.85, 1.55]

L = {
 "ko": {"title": "초당 평균 프레임 차이 — 정적 구간과 카메라 이동", "sub": "2fps 샘플 · 270×360 축소 · 49개 구간(1~49초)",
        "yl": "프레임 차이 (0–255)", "xl": "초", "peak": "최대 11.55 (43초)", "low": "0–9초: 0.6–1.4 (정지 화면)",
        "foot": "정지 → 카메라 회전·확대 → 컷(17·28초) → 다시 이동 — 원본은 컷보다 이동이 많은 화면이다",
        "tag": "REA-VIDEO · FRAME DELTA"},
 "en": {"title": "Mean frame delta per second — static stretches and camera moves", "sub": "2 fps sample · 270×360 downscale · 49 intervals (1–49 s)",
        "yl": "frame delta (0–255)", "xl": "s", "peak": "peak 11.55 (43 s)", "low": "0–9 s: 0.6–1.4 (still screen)",
        "foot": "still → orbit/zoom → cut (17 s, 28 s) → moving again: this is a moving camera, not a cut-driven video",
        "tag": "REA-VIDEO · FRAME DELTA"},
 "zh": {"title": "每秒平均帧差 — 静止段与镜头移动", "sub": "2fps 采样 · 270×360 缩小 · 49 区间（1–49 秒）",
        "yl": "帧差 (0–255)", "xl": "秒", "peak": "峰值 11.55（43 秒）", "low": "0–9 秒：0.6–1.4（静止画面）",
        "foot": "静止 → 旋转放大 → 切（17、28 秒）→ 再移动：主要靠镜头运动，而非切换",
        "tag": "REA-VIDEO · FRAME DELTA"},
 "ja": {"title": "秒あたり平均フレーム差分 — 静止区間とカメラ移動", "sub": "2fps サンプル · 270×360 縮小 · 49 区間（1–49 秒）",
        "yl": "フレーム差分 (0–255)", "xl": "秒", "peak": "最大 11.55（43 秒）", "low": "0–9 秒：0.6–1.4（静止画面）",
        "foot": "静止 → 回転・拡大 → カット（17・28 秒）→ 再び移動：切り替えよりカメラの動きが多い",
        "tag": "REA-VIDEO · FRAME DELTA"},
}

T = {
"ko": {
 "title": "Neural Atlas — Qwen4-35B-A3B를 토큰 하나로 통과시키는 3D 시각화 (50초) 해부",
 "desc": "X(@SashaSawX)의 50초 클립을 rea-video로 분해한 노트: Three.js 단일 HTML 'Neural Atlas', 40개 디코더 레이어, Token inspector 패널, 기록된 순방향 패스 기반 추론, 코드/템플릿 렌더 100%.",
 "kicker": "영상 해부 노트 · X 클립",
 "h1a": "토큰 하나를", "h1b": "신경망 끝까지", "h1e": "Neural Atlas · Qwen4-35B-A3B",
 "lede": "Qwen4-35B-A3B의 40개 디코더 레이어를 Three.js 3D로 펼치고, 문장의 토큰 하나가 임베딩에서 출력까지 지나가는 과정을 따라가는 인터랙티브 시각화. 50초 클립은 앱 화면을 기록한 것이다 — 코드/템플릿 렌더 100%, 무음.",
 "meta": {"src": "원본", "pub": "공개", "sub": "대상"},
 "subjects": "Neural Atlas · Qwen4-35B-A3B · Three.js · recorded inference",
 "toc_title": "목차",
 "toc": [["s1", "한눈에"], ["s2", "무엇을 보여주나"], ["s3", "장면 구성"], ["s4", "움직임"], ["s5", "제작 방식"], ["s6", "스펙"], ["s7", "출처"]],
 "s1": {"h": "한눈에",
   "p": "50.2초 세로보다 약간 넓은(3340×2160) 클립 하나. 오디오는 없고, 화면은 하나의 웹 앱이다. 왼쪽·중앙에 40개 디코더 레이어가 3D 블록으로 쌓여 있고, 오른쪽 Token inspector가 현재 토큰의 벡터와 다음 토큰 확률을 보여준다. 앱은 qwen-atlas 저장소의 단일 index.html로, 오프라인에서 돌아간다.",
   "k": [["50.2초", "영상 길이"], ["40 layers", "디코더 레이어 · 256 experts/layer"], ["35B / 3B", "코어 파라미터 / 활성"], ["100%", "rea-video 코드/템플릿 렌더 판정"]],
   "note": "수치는 ffprobe·rea-video 분해와 공개 qwen-atlas README 인용입니다."},
 "s2": {"h": "무엇을 보여주나",
   "p": "앱 이름은 Neural Atlas. 상단 탭은 Model view · Layer view · Parameters, 우측 상단에 Field guide와 설정. Model view는 레이어마다 32×64 그리드를 두고, 밝기가 그 시트가 가진 2,048개 측정값의 크기를 나타낸다. 디코더 시트는 어텐션 입력을 보여주다가 해당 단계에서 전문가 입력으로 바뀐다.",
   "p2": "Token inspector는 현재 토큰 'the'(ID 279)와 2,048차원 벡터를 양수(시안)·음수(바이올렛)로 표시하고, 다음 토큰 확률을 보여준다 — lazy 95.8%, dog 0.4%, slow 0.4%, '_' 0.2%. 아래 문구는 “Greedy decoding picks the top score.” 하단 타임라인은 'The quick brown fox jumps over the' 7/10 토큰 상태이고 “Recorded inference”라고 표시한다.",
   "ul": ["Model view — 40개 레이어를 회전 가능한 3D로, 레이어를 열어 행렬 연산 추적",
          "Layer view — 8개 라우티드 그룹 + 1개 공유 그룹의 gate·up·down 투영, 재생 펄스",
          "Parameters — 학습된 값의 수를 면적으로 표현, Matrix flow로 정확한 형태와 연산 순서"]},
 "s3": {"h": "장면 구성",
   "p": "배경은 짙은 남색(#0b0f1a 계열). 3D 레이어는 왼쪽 임베딩(청록)에서 시작해 레이어마다 색이 초록·파랑·보라·마젠타로 변하고 마지막 출력 레이어는 황금색이다. 레이어마다 256 experts에 해당하는 얇은 블록들이 격자처럼 쌓이고, 사이로 청록/보라의 어텐션 연결선이 뻗는다. 레이어 위에는 'Embedding', 'Layer 18', 'GatedDeltaNet', 'Sparse attention' 같은 라벨이 붙고, 오른쪽 출력 블록 옆에 다음 토큰 'lazy' 칩이 뜬다.",
   "p2": "화면 하단 좌측에 조작 힌트('Drag to orbit', 'Zoom on a layer to open it', 'Click to inspect'), 가운데 재생·스텝 컨트롤('Step by Token', 1×, 'L18 · Expert input'), 타임라인에는 토큰 칩과 7/10 표시. UI는 글래스모피즘 패널과 얇은 테두리, 모노스페이스 소문자 라벨을 쓴다.",
   "figs": [["f_0.3.jpg", "00:00.3", "시작 — 모델 전체 뷰와 Token inspector"], ["f_12.jpg", "00:12", "레이어 열기 — 'Layer 32 · Sparse attention' 콜아웃"], ["f_27.jpg", "00:27", "Layer 24 · GatedDeltaNet 뷰"], ["f_43.jpg", "00:43", "후반 — 레이어 확대와 이동"]]},
 "s4": {"h": "움직임",
   "p": "2fps 샘플 프레임 차이는 0~9초에 0.6~1.4로 거의 정지, 9초 이후 3~10으로 뛰고 17초·28초에 다시 0.66으로 떨어진다 — 컷보다는 레이어를 향한 카메라 이동과 확대가 화면을 바꾸는 주된 움직임이다. 최대는 43초의 11.55. rea-video는 다운스케일 사본에서 2샷(0–21.6 / 21.6–50.2), 컷 1.2회/분, 평균 샷 25.1초, 움직임 없는 라이브액션 샷 없음으로 집계했다.",
   "chart": "curve",
   "note": "4K 원본에서는 21.7초·26.3초에 구간 경계 3개가 감지됐습니다(스케일별 차이). 원본 메타데이터상 r_frame_rate 240fps·평균 54.78fps(2750프레임)의 가변 프레임 클립입니다."},
 "s5": {"h": "제작 방식",
   "p": "rea-video 판정은 “코드/템플릿 렌더 100%”. 원본은 Three.js로 만든 단일 HTML 파일(index.html)로, 폰트·셰이더·4개 추론 녹화·가중치 샘플·라이선스를 파일 안에 포함해 오프라인에서 돈다. 녹화 재생이 아니라 브라우저에서 직접 계산하는 데모는 아니고, 예시는 MLX Community 4비트 체크포인트의 기록된 순방향 패스다 — HTML이 측정값과 가중치 샘플을 품고 있고, 벡터 샘플은 16비트 실수로 반올림, top-token 점수는 원래 계산에서 왔다.",
   "p2": "이 변환본의 논리 파라미터는 55,964,573,296개다: 35B 코어 35,016,578,176 + 레이어-2 n-gram 모듈 20,501,423,872 + 비전 인코더 446,571,248. 텍스트에서는 비전이 유휴다. 프롬프트는 채팅 템플릿 없는 평문이고, temperature는 분포를 재조정하되 기록된 그리디 경로는 보존한다.",
   "chart": "ref01",
   "note": "rea-video는 VLM 없이 픽셀 통계로 판정했습니다. 코드/템플릿 렌더 추정이며 화면 녹화와 구별이 완벽하지 않습니다."},
 "s6": {"h": "스펙",
   "rows": [["길이", "50.201초"],
            ["해상도 · fps", "3340×2160 · 메타데이터 r_frame_rate 240fps / 평균 54.78fps (2,750프레임, 가변)"],
            ["코덱 · 비트레이트", "H.264 High L5.2 · 약 14.5 Mbps"],
            ["파일 크기", "90.9 MB (90,858,294 bytes)"],
            ["오디오", "없음 — 비디오 스트림 1개만"],
            ["게시", "2026-12-13 · X (@SashaSawX · Sasha Saw)"],
            ["공개 지표", "조회 171,751 · 좋아요 1,562 (0.91%) · 리포스트 180 · 댓글 56"],
            ["프로젝트", "github.com/SashaSaw/qwen-atlas — Neural Atlas (단일 index.html)"]],
   "p2": "rea-video 분해 결과(다운스케일 1280×828 사본): 샷 2개, 컷 1.2회/분, 평균 샷 25.1초, 코드/템플릿 렌더 100%, 패키징 텍스트 76줄(하드 인 38회 · 스케일 팝 4회 · 타이프온 2회 · 슬라이드 인 1회). 원본 4K에서 첫 실행은 3340×2160 240fps를 54.78fps로 처리하다 패키징 단계에서 세그폴트가 나, 스케일 사본으로 재실행했다."},
 "s7": {"h": "출처",
   "p": "영상과 시각화의 권리는 게시자 Sasha Saw(@SashaSawX)와 qwen-atlas 저장소에 있다. 이 페이지는 수치와 화면을 인용한 해부 노트이며 원본 mp4를 호스팅하지 않는다. 권리자 요청 시 내린다.",
   "p2": "소셜 클립에는 자막·챕터가 없고 오디오 트랙도 없어 스크립트 섹션을 두지 않았다. 분석: yt-dlp(다운로드·메타데이터), ffprobe/ffmpeg(스펙·프레임·변화 곡선), rea-video decompose(--no-stems --no-asr), qwen-atlas README(기술 세부).",
   "links": [["원본 포스트 (X)", POST], ["GitHub — SashaSaw/qwen-atlas", REPO]]},
 "footer": ["원본: Sasha Saw (@SashaSawX) · X, 2026-12-13 · Neural Atlas", "분석: yt-dlp · ffmpeg · rea-video"],
 "srcnote": "원본 영상과 프레임, 시각화의 권리는 게시자와 저장소에 있습니다. 인용 목적의 해부 노트이며 원본 mp4는 배포하지 않습니다.",
},
"en": {
 "title": "Neural Atlas — a 50-second Three.js walk of one token through Qwen4-35B-A3B, teardown",
 "desc": "Teardown of a 50-second X clip (@SashaSawX) decomposed with rea-video: 'Neural Atlas', a single-file Three.js explorer of 40 decoder layers, a token inspector panel, recorded forward-pass inference, code/template render 100%.",
 "kicker": "VIDEO TEARDOWN · X CLIP",
 "h1a": "One token,", "h1b": "through the network", "h1e": "Neural Atlas · Qwen4-35B-A3B",
 "lede": "Qwen4-35B-A3B's 40 decoder layers laid out as a Three.js 3D stack, following one token from embedding to output as it walks a sentence. The 50-second clip is a recording of the app: code/template render 100%, no audio.",
 "meta": {"src": "Source", "pub": "Published", "sub": "Subject"},
 "subjects": "Neural Atlas · Qwen4-35B-A3B · Three.js · recorded inference",
 "toc_title": "Contents",
 "toc": [["s1", "At a glance"], ["s2", "What it shows"], ["s3", "Scene composition"], ["s4", "Motion"], ["s5", "How it was made"], ["s6", "Specs"], ["s7", "Source"]],
 "s1": {"h": "At a glance",
   "p": "One 50.2-second clip, slightly wider than vertical (3340×2160). No audio, and the screen is a single web app: 40 decoder layers stacked as 3D blocks on the left and centre, a Token inspector on the right showing the current token's vector and next-token probabilities. The app is Neural Atlas, a single index.html in the qwen-atlas repository that runs offline.",
   "k": [["50.2 s", "running time"], ["40 layers", "decoder layers · 256 experts/layer"], ["35B / 3B", "core parameters / active"], ["100%", "rea-video code/template render"]],
   "note": "Figures from ffprobe, the rea-video decomposition and the public qwen-atlas README."},
 "s2": {"h": "What it shows",
   "p": "The app is called Neural Atlas. Top tabs are Model view, Layer view and Parameters; top right has Field guide and settings. Model view gives each layer a 32×64 grid whose brightness is the magnitude of 2,048 measured values relative to that sheet; decoder sheets show attention inputs and switch to the expert input at that stage.",
   "p2": "The Token inspector shows the current token 'the' (ID 279) with its 2,048-dim vector as positive (cyan) and negative (violet), then next-token probabilities — lazy 95.8%, dog 0.4%, slow 0.4%, '_' 0.2% — and the line 'Greedy decoding picks the top score.' The bottom timeline reads 'The quick brown fox jumps over the' at 7/10 tokens with a 'Recorded inference' badge.",
   "ul": ["Model view — 40 layers rotatable in 3D; open a layer to trace its matrix operations",
          "Layer view — eight routed groups + one shared group, each with gate, up and down projections and a playback pulse",
          "Parameters — area encodes learned values; Matrix flow shows exact shapes and operation order"]},
 "s3": {"h": "Scene composition",
   "p": "Background is deep navy (#0b0f1a family). The 3D stack starts with a cyan Embedding on the left, shifts through green, blue, violet and magenta per layer, and ends in a golden output layer. Each layer stacks thin blocks for 256 experts in a grid, with cyan/violet attention connections between them. Labels like 'Embedding', 'Layer 18', 'GatedDeltaNet' and 'Sparse attention' sit above layers, and a 'lazy' next-token chip hangs beside the output block.",
   "p2": "Bottom-left hints read 'Drag to orbit', 'Zoom on a layer to open it', 'Click to inspect'; centre has playback controls ('Step by Token', 1×, 'L18 · Expert input'); the timeline shows token chips and 7/10. The UI uses glass panels, hairline borders and small monospace labels.",
   "figs": [["f_0.3.jpg", "00:00.3", "Opening — whole-model view and Token inspector"], ["f_12.jpg", "00:12", "A layer opened — 'Layer 32 · Sparse attention' callout"], ["f_27.jpg", "00:27", "Layer 24 · GatedDeltaNet view"], ["f_43.jpg", "00:43", "Late section — zoomed layer with camera motion"]]},
 "s4": {"h": "Motion",
   "p": "The 2 fps frame delta sits at 0.6–1.4 for the first 9 seconds (nearly still), jumps to 3–10, and drops back to 0.66 at 17 s and 28 s — camera flights and zoom-ins toward layers, not cuts, are what move the picture. The peak is 11.55 at 43 s. From the downscaled copy rea-video counted 2 shots (0–21.6 / 21.6–50.2), 1.2 cuts per minute, a 25.1 s average shot and no live-action shots.",
   "chart": "curve",
   "note": "The 4K original showed three boundaries at 21.7 s and 26.3 s (scale-dependent). Source metadata reports r_frame_rate 240 fps with a 54.78 fps average over 2,750 frames — variable frame rate."},
 "s5": {"h": "How it was made",
   "p": "rea-video's verdict is 'code/template render 100%'. The original is one Three.js HTML file (index.html) carrying its fonts, shaders, four recordings, weight samples and licences, so it runs offline. The examples are recorded forward passes on the MLX Community 4-bit checkpoint — the HTML holds the measurements and small weight samples and runs arithmetic demonstrations in the browser; vector samples are rounded to 16-bit floats and top-token scores come from the original calculation.",
   "p2": "This conversion's logical parameter count is 55,964,573,296: a 35,016,578,176-parameter core plus a 20,501,423,872 layer-2 n-gram module and a 446,571,248 vision encoder. Vision is idle for text. Prompts are plain text with no chat template, and temperature rescales the distribution while keeping the recorded greedy path.",
   "chart": "ref01",
   "note": "rea-video ran without a VLM, judging from pixel statistics; it is an estimate of code/template render and not a perfect screen-recording discriminator."},
 "s6": {"h": "Specs",
   "rows": [["Length", "50.201 s"],
            ["Resolution · fps", "3340×2160 · metadata r_frame_rate 240 fps / 54.78 fps average (2,750 frames, variable)"],
            ["Codec · bitrate", "H.264 High L5.2 · about 14.5 Mbps"],
            ["File size", "90.9 MB (90,858,294 bytes)"],
            ["Audio", "none — a single video stream"],
            ["Posted", "2026-12-13 · X (@SashaSawX · Sasha Saw)"],
            ["Public metrics", "171,751 views · 1,562 likes (0.91%) · 180 reposts · 56 comments"],
            ["Project", "github.com/SashaSaw/qwen-atlas — Neural Atlas (single index.html)"]],
   "p2": "rea-video decomposition (1280×828 copy): 2 shots, 1.2 cuts/min, 25.1 s average shot, code/template render 100%, 76 packaging text lines (hard in ×38, scale pop ×4, type-on ×2, slide in ×1). The first pass on the 4K 240 fps original (processed at 54.78 fps) segfaulted in the packaging stage, so it was re-run on the scaled copy."},
 "s7": {"h": "Source",
   "p": "Rights in the video and the visualisation belong to the poster, Sasha Saw (@SashaSawX), and the qwen-atlas repository. This page is a teardown quoting figures and frames and does not host the original mp4. It will be removed on request.",
   "p2": "Social clips carry no captions or chapters and this one has no audio track, so there is no transcript section. Analysis: yt-dlp (download, metadata), ffprobe/ffmpeg (specs, frames, change curve), rea-video decompose (--no-stems --no-asr), qwen-atlas README (technical detail).",
   "links": [["Original post (X)", POST], ["GitHub — SashaSaw/qwen-atlas", REPO]]},
 "footer": ["Source: Sasha Saw (@SashaSawX) · X, 2026-12-13 · Neural Atlas", "Analysis: yt-dlp · ffmpeg · rea-video"],
 "srcnote": "Rights in the video, frames and visualisation belong to the poster and repository. This teardown quotes them and does not host the mp4.",
},
"zh": {
 "title": "Neural Atlas — 用 Three.js 带一个 token 走完 Qwen4-35B-A3B 的 50 秒拆解",
 "desc": "对 X(@SashaSawX) 50 秒视频的 rea-video 拆解：单文件 Three.js 可视化 Neural Atlas，40 个解码层、Token inspector 面板、基于记录的前向推理，代码/模板渲染 100%。",
 "kicker": "视频拆解 · X 短片",
 "h1a": "一个 token，", "h1b": "走完整个网络", "h1e": "Neural Atlas · Qwen4-35B-A3B",
 "lede": "把 Qwen4-35B-A3B 的 40 个解码层铺成 Three.js 3D 堆栈，让一个 token 从嵌入到输出走过整句话。50 秒视频是应用的录屏——代码/模板渲染 100%，无音轨。",
 "meta": {"src": "原视频", "pub": "发布", "sub": "对象"},
 "subjects": "Neural Atlas · Qwen4-35B-A3B · Three.js · recorded inference",
 "toc_title": "目录",
 "toc": [["s1", "概览"], ["s2", "展示了什么"], ["s3", "画面构成"], ["s4", "运动"], ["s5", "制作方式"], ["s6", "规格"], ["s7", "来源"]],
 "s1": {"h": "概览",
   "p": "一段 50.2 秒、略宽于竖屏（3340×2160）的短片。没有音频，画面是一个 Web 应用：左侧和中央是 40 个解码层的 3D 堆栈，右侧 Token inspector 显示当前 token 的向量和下一 token 概率。应用是 qwen-atlas 仓库里的单文件 index.html，可离线运行。",
   "k": [["50.2 秒", "视频长度"], ["40 层", "解码层 · 每层 256 experts"], ["35B / 3B", "核心参数 / 激活"], ["100%", "rea-video 代码/模板渲染判定"]],
   "note": "数字来自 ffprobe、rea-video 分解与公开的 qwen-atlas README。"},
 "s2": {"h": "展示了什么",
   "p": "应用名为 Neural Atlas。顶部标签是 Model view、Layer view、Parameters，右上角有 Field guide 和设置。Model view 给每一层一个 32×64 网格，亮度表示该层 2,048 个测量值的相对幅度；解码层显示注意力输入，并在该阶段切换为专家输入。",
   "p2": "Token inspector 显示当前 token “the”（ID 279）及其 2,048 维向量（正数青色、负数紫色），以及下一 token 概率：lazy 95.8%、dog 0.4%、slow 0.4%、“_” 0.2%，并写着“Greedy decoding picks the top score.”。底部时间线为“The quick brown fox jumps over the” 7/10 tokens，标注“Recorded inference”。",
   "ul": ["Model view — 40 层 3D 旋转，打开一层追踪矩阵运算",
          "Layer view — 8 个路由组 + 1 个共享组，各显示 gate、up、down 投影与播放脉冲",
          "Parameters — 以面积表示学习到的数值数量，Matrix flow 给出精确形状与运算顺序"]},
 "s3": {"h": "画面构成",
   "p": "背景深海军蓝（#0b0f1a 系）。3D 堆栈从左侧青色 Embedding 开始，逐层由绿、蓝、紫过渡到品红，最后是金色输出层。每层都是 256 个 experts 的薄块网格，之间伸出青/紫色注意力连线。层上方有 'Embedding'、'Layer 18'、'GatedDeltaNet'、'Sparse attention' 等标签，输出块旁挂着下一个 token “lazy” 的小标签。",
   "p2": "左下角提示 'Drag to orbit'、'Zoom on a layer to open it'、'Click to inspect'；中间有播放控制（'Step by Token'、1×、'L18 · Expert input'）；时间线显示 token 芯片和 7/10。界面用玻璃面板、细边框和小号等宽标签。",
   "figs": [["f_0.3.jpg", "00:00.3", "开场 — 全模型视图与 Token inspector"], ["f_12.jpg", "00:12", "打开一层 — 'Layer 32 · Sparse attention' 标注"], ["f_27.jpg", "00:27", "Layer 24 · GatedDeltaNet 视图"], ["f_43.jpg", "00:43", "后段 — 放大移动图层"]]},
 "s4": {"h": "运动",
   "p": "2fps 采样帧差在前 9 秒只有 0.6–1.4（近乎静止），之后跳到 3–10，并在 17 秒、28 秒回落到 0.66——推动画面的是飞向图层的镜头移动与放大，而非切换。峰值 11.55（43 秒）。在缩小副本上 rea-video 统计为 2 个镜头（0–21.6 / 21.6–50.2）、1.2 次/分切换、平均 25.1 秒，无实拍镜头。",
   "chart": "curve",
   "note": "4K 原片在 21.7 秒和 26.3 秒处检出三个边界（随缩放而异）。元数据 r_frame_rate 240fps、平均 54.78fps（2,750 帧）——可变帧率。"},
 "s5": {"h": "制作方式",
   "p": "rea-video 的判定是“代码/模板渲染 100%”。原片是一个 Three.js 单 HTML 文件（index.html），把字体、着色器、4 段推理录像、权重样本和许可证都打包在内，可离线运行。示例是 MLX Community 4 位检查点上记录的前向传播：HTML 内含测量值与少量权重样本，并在浏览器里演示算术；向量样本四舍五入为 16 位浮点，top-token 分数来自原始计算。",
   "p2": "该转换版的逻辑参数为 55,964,573,296：35B 核心 35,016,578,176 + 第 2 层 n-gram 模块 20,501,423,872 + 视觉编码器 446,571,248。文本时视觉闲置。提示词为无聊天模板的纯文本，temperature 会重新缩放分布但保留记录的贪心路径。",
   "chart": "ref01",
   "note": "rea-video 未启用 VLM，按像素统计判断，属代码/模板渲染估计，与录屏的区分并非完美。"},
 "s6": {"h": "规格",
   "rows": [["长度", "50.201 秒"],
            ["分辨率 · fps", "3340×2160 · 元数据 r_frame_rate 240fps / 平均 54.78fps（2,750 帧，可变）"],
            ["编码 · 码率", "H.264 High L5.2 · 约 14.5 Mbps"],
            ["文件大小", "90.9 MB (90,858,294 bytes)"],
            ["音频", "无 — 仅一条视频流"],
            ["发布", "2026-12-13 · X (@SashaSawX · Sasha Saw)"],
            ["公开数据", "播放 171,751 · 点赞 1,562（0.91%）· 转发 180 · 评论 56"],
            ["项目", "github.com/SashaSaw/qwen-atlas — Neural Atlas（单 index.html）"]],
   "p2": "rea-video 分解（1280×828 副本）：2 个镜头、1.2 次/分、平均 25.1 秒、代码/模板渲染 100%、76 条包装文字（硬切 38 · 缩放弹出 4 · 打字机 2 · 滑入 1）。首次在 4K 240fps 原片上（按 54.78fps 处理）于包装阶段出现段错误，改用缩放副本重跑。"},
 "s7": {"h": "来源",
   "p": "视频与可视化的权利归发布者 Sasha Saw(@SashaSawX) 与 qwen-atlas 仓库所有。本页是引用数字与画面的拆解笔记，不托管原 mp4。权利方要求即下架。",
   "p2": "社交短片没有字幕与章节，且本视频没有音轨，因此不设脚本段落。工具：yt-dlp（下载·元数据）、ffprobe/ffmpeg（规格·帧·变化曲线）、rea-video decompose（--no-stems --no-asr）、qwen-atlas README（技术细节）。",
   "links": [["原帖（X）", POST], ["GitHub — SashaSaw/qwen-atlas", REPO]]},
 "footer": ["原视频：Sasha Saw (@SashaSawX) · X, 2026-12-13 · Neural Atlas", "分析：yt-dlp · ffmpeg · rea-video"],
 "srcnote": "原视频、画面与可视化的权利归发布者与仓库所有。本页为引用性拆解笔记，不托管原 mp4。",
},
"ja": {
 "title": "Neural Atlas — Three.js で 1 トークンを Qwen4-35B-A3B の全層に通す 50 秒の解剖",
 "desc": "X(@SashaSawX) の 50 秒クリップを rea-video で分解：単一 HTML の Three.js 可視化 Neural Atlas、40 デコーダ層、Token inspector パネル、記録済み順伝播推論、コード/テンプレート描画 100%。",
 "kicker": "動画解剖ノート · X クリップ",
 "h1a": "1 トークンを", "h1b": "ネットワークの端まで", "h1e": "Neural Atlas · Qwen4-35B-A3B",
 "lede": "Qwen4-35B-A3B の 40 デコーダ層を Three.js の 3D スタックとして並べ、1 トークンが埋め込みから出力まで文章をたどる様子を追うインタラクティブ可視化。50 秒クリップはアプリの画面録画で、コード/テンプレート描画 100%、音声なし。",
 "meta": {"src": "元動画", "pub": "公開", "sub": "対象"},
 "subjects": "Neural Atlas · Qwen4-35B-A3B · Three.js · recorded inference",
 "toc_title": "目次",
 "toc": [["s1", "概要"], ["s2", "何を見せるか"], ["s3", "画面構成"], ["s4", "動き"], ["s5", "制作方式"], ["s6", "仕様"], ["s7", "出典"]],
 "s1": {"h": "概要",
   "p": "50.2 秒、縦よりやや横長（3340×2160）のクリップ 1 本。音声はなく、画面は 1 つの Web アプリ。左と中央に 40 デコーダ層が 3D ブロックとして積まれ、右の Token inspector が現在トークンのベクトルと次トークン確率を示す。アプリは qwen-atlas リポジトリの単一 index.html でオフライン動作する。",
   "k": [["50.2 秒", "動画の長さ"], ["40 層", "デコーダ層 · 各層 256 experts"], ["35B / 3B", "コアパラメータ / アクティブ"], ["100%", "rea-video のコード/テンプレート描画判定"]],
   "note": "数値は ffprobe・rea-video 分解・公開 qwen-atlas README による。"},
 "s2": {"h": "何を見せるか",
   "p": "アプリ名は Neural Atlas。上部タブは Model view・Layer view・Parameters、右上に Field guide と設定。Model view は層ごとに 32×64 グリッドを持ち、明るさがそのシートの 2,048 個の測定値の相対的な大きさを表す。デコーダシートは注意入力を示し、その段階でエキスパート入力に切り替わる。",
   "p2": "Token inspector は現在トークン 'the'（ID 279）と 2,048 次元ベクトルを正（シアン）・負（バイオレット）で表示し、次トークン確率を示す — lazy 95.8%、dog 0.4%、slow 0.4%、'_' 0.2%。下部に「Greedy decoding picks the top score.」。タイムラインは 'The quick brown fox jumps over the' の 7/10 トークンで「Recorded inference」と記す。",
   "ul": ["Model view — 40 層を 3D で回転、層を開いて行列演算を追う",
          "Layer view — 8 つのルーティンググループ + 1 共有グループ、gate・up・down 射影と再生パルス",
          "Parameters — 学習値の数を面積で表現、Matrix flow で正確な形状と演算順"]},
 "s3": {"h": "画面構成",
   "p": "背景は濃紺（#0b0f1a 系）。3D スタックは左のシアン Embedding から始まり、層ごとに緑・青・紫・マゼンタへ変わり、最後は金色の出力層。各層は 256 experts 分の薄いブロックの格子で、間にシアン/バイオレットの注意接続線が伸びる。層の上に 'Embedding'、'Layer 18'、'GatedDeltaNet'、'Sparse attention' などのラベル、出力ブロック脇に次トークン 'lazy' のチップがある。",
   "p2": "左下に 'Drag to orbit'、'Zoom on a layer to open it'、'Click to inspect' のヒント。中央に再生コントロール（'Step by Token'、1×、'L18 · Expert input'）、タイムラインにトークンチップと 7/10。UI はガラスパネル、細い枠線、小さな等幅ラベル。",
   "figs": [["f_0.3.jpg", "00:00.3", "冒頭 — 全体ビューと Token inspector"], ["f_12.jpg", "00:12", "層を開く — 'Layer 32 · Sparse attention' コールアウト"], ["f_27.jpg", "00:27", "Layer 24 · GatedDeltaNet ビュー"], ["f_43.jpg", "00:43", "後半 — ズームとカメラ移動"]]},
 "s4": {"h": "動き",
   "p": "2fps サンプルのフレーム差分は最初の 9 秒 0.6–1.4（ほぼ静止）、その後 3–10 に跳ね、17 秒・28 秒で 0.66 に戻る — 画面を動かすのは切断ではなく層へ向かうカメラ移動とズーム。最大は 43 秒の 11.55。縮小コピーで rea-video は 2 ショット（0–21.6 / 21.6–50.2）、1.2 回/分のカット、平均 25.1 秒、実写ショットなしと集計した。",
   "chart": "curve",
   "note": "4K 原本では 21.7 秒・26.3 秒に 3 区間の境界が検出（スケール依存）。メタデータの r_frame_rate は 240fps、平均 54.78fps（2,750 フレーム）の可変フレーム。"},
 "s5": {"h": "制作方式",
   "p": "rea-video の判定は「コード/テンプレート描画 100%」。原本は Three.js の単一 HTML ファイル（index.html）で、フォント・シェーダー・4 本の推論録画・重みサンプル・ライセンスを同梱しオフラインで動く。例示は MLX Community 4bit チェックポイントの記録済み順伝播 — HTML に測定値と重みの小サンプルが入り、ブラウザで演算デモを行う。ベクトルは 16bit 浮動小数に丸め、top-token スコアは元の計算から来たもの。",
   "p2": "この変換版の論理パラメータは 55,964,573,296：35B コア 35,016,578,176 + レイヤー 2 n-gram モジュール 20,501,423,872 + 視覚エンコーダ 446,571,248。テキストでは視覚は待機。プロンプトはチャットテンプレートなしの平文で、temperature は分布を再スケールするが記録済みの貪欲経路を保つ。",
   "chart": "ref01",
   "note": "rea-video は VLM なしで画素統計のみから判定した推定であり、画面録画との区別は完全ではない。"},
 "s6": {"h": "仕様",
   "rows": [["長さ", "50.201 秒"],
            ["解像度 · fps", "3340×2160 · メタデータ r_frame_rate 240fps / 平均 54.78fps（2,750 フレーム、可変）"],
            ["コーデック · ビットレート", "H.264 High L5.2 · 約 14.5 Mbps"],
            ["ファイルサイズ", "90.9 MB (90,858,294 bytes)"],
            ["音声", "なし — 映像ストリーム 1 本のみ"],
            ["公開", "2026-12-13 · X (@SashaSawX · Sasha Saw)"],
            ["公開指標", "再生 171,751 · いいね 1,562（0.91%）· リポスト 180 · コメント 56"],
            ["プロジェクト", "github.com/SashaSaw/qwen-atlas — Neural Atlas（単一 index.html）"]],
   "p2": "rea-video 分解（1280×828 コピー）：2 ショット、1.2 カット/分、平均 25.1 秒、コード/テンプレート描画 100%、パッケージ表現 76 行（ハードイン 38・スケールポップ 4・タイプオン 2・スライドイン 1）。4K 240fps 原本（54.78fps 処理）での初回はパッケージ段階でセグフォルトし、縮小コピーで再実行した。"},
 "s7": {"h": "出典",
   "p": "動画と可視化の権利は投稿者 Sasha Saw(@SashaSawX) と qwen-atlas リポジトリに帰属する。本ページは数値と画面を引用した解剖ノートで、元の mp4 はホストしない。権利者の要請があれば削除する。",
   "p2": "ソーシャルクリップには字幕・チャプターがなく、この動画には音声トラックもないためスクリプト節は設けていない。使用ツール：yt-dlp（取得・メタデータ）、ffprobe/ffmpeg（仕様・フレーム・変化曲線）、rea-video decompose（--no-stems --no-asr）、qwen-atlas README（技術詳細）。",
   "links": [["元ポスト（X）", POST], ["GitHub — SashaSaw/qwen-atlas", REPO]]},
 "footer": ["元動画：Sasha Saw (@SashaSawX) · X, 2026-12-13 · Neural Atlas", "分析：yt-dlp · ffmpeg · rea-video"],
 "srcnote": "元動画・フレーム・可視化の権利は投稿者とリポジトリにあります。引用目的の解剖ノートで、元 mp4 は配布しません。",
},
}

SECTIONS = ["s1", "s2", "s3", "s4", "s5", "s6", "s7"]


def esc(s):
    return html.escape(str(s), quote=True)


def table(rows, head=None, cls=""):
    c = f' class="{cls}"' if cls else ""
    out = [f'<div class="tablewrap"><table{c}>']
    if head:
        out.append('<thead><tr>' + "".join(f'<th>{esc(h)}</th>' for h in head) + '</tr></thead>')
    out.append('<tbody>')
    for r in rows:
        out.append('<tr>' + "".join(f'<td>{esc(x)}</td>' for x in r) + '</tr>')
    out.append('</tbody></table></div>')
    return "".join(out)


def svg_curve(lang):
    d = L[lang]
    W, H = 1400, 760
    Lm, Rm, Tm, Bm = 120, 60, 170, 110
    pw, ph = W - Lm - Rm, H - Tm - Bm
    ymin, ymax = 0.0, 12.0
    n = len(PERSEC)
    pts = []
    for i, v in enumerate(PERSEC):
        x = Lm + pw * i / (n - 1)
        y = Tm + ph * (1 - (v - ymin) / (ymax - ymin))
        pts.append((x, y))
    poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    peak_i = max(range(n), key=lambda i: PERSEC[i])
    pk = pts[peak_i]
    grid = []
    for gv in (0, 3, 6, 9, 12):
        gy = Tm + ph * (1 - (gv - ymin) / (ymax - ymin))
        grid.append(f'<line x1="{Lm}" y1="{gy:.1f}" x2="{Lm+pw}" y2="{gy:.1f}" stroke="#243040" stroke-width="1"/>'
                    f'<text x="{Lm-16}" y="{gy+7:.1f}" text-anchor="end" font-family="JetBrains Mono,monospace" font-size="20" fill="#93a0b1">{gv}</text>')
    for gs in (0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 49):
        gx = Lm + pw * gs / (n - 1)
        grid.append(f'<text x="{gx:.1f}" y="{Tm+ph+36}" text-anchor="middle" font-family="JetBrains Mono,monospace" font-size="20" fill="#93a0b1">{gs}</text>')
    area = f'<polygon points="{Lm},{Tm+ph} {poly} {Lm+pw},{Tm+ph}" fill="#2fd3a8" fill-opacity="0.12"/>'
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">',
         f'<rect width="{W}" height="{H}" fill="#0b0f15"/>',
         f'<text x="88" y="72" font-family="JetBrains Mono,monospace" font-size="20" letter-spacing="3" fill="#93a0b1">{esc(d["tag"])}</text>',
         f'<text x="88" y="140" font-family="Instrument Sans,Helvetica,Arial,sans-serif" font-size="44" font-weight="700" fill="#eef2f7">{esc(d["title"])}</text>',
         f'<text x="88" y="182" font-family="Instrument Sans,Helvetica,Arial,sans-serif" font-size="23" fill="#93a0b1">{esc(d["sub"])}</text>',
         "".join(grid),
         f'<text x="50" y="{Tm+ph/2:.0f}" transform="rotate(-90 50 {Tm+ph/2:.0f})" text-anchor="middle" font-family="Instrument Sans,Arial,sans-serif" font-size="21" fill="#93a0b1">{esc(d["yl"])}</text>',
         area,
         f'<polyline points="{poly}" fill="none" stroke="#2fd3a8" stroke-width="4" stroke-linejoin="round"/>',
         f'<circle cx="{pk[0]:.1f}" cy="{pk[1]:.1f}" r="9" fill="#f5c66b"/>',
         f'<text x="{pk[0]-14:.1f}" y="{pk[1]-20:.1f}" text-anchor="end" font-family="Instrument Sans,Arial,sans-serif" font-size="22" fill="#f5c66b">{esc(d["peak"])}</text>',
         f'<text x="{Lm+4}" y="{Tm+44}" font-family="Instrument Sans,Arial,sans-serif" font-size="21" fill="#63b3ff">{esc(d["low"])}</text>',
         f'<text x="{Lm+pw/2:.0f}" y="{H-50}" text-anchor="middle" font-family="Instrument Sans,Arial,sans-serif" font-size="21" fill="#93a0b1">{esc(d["xl"])}</text>',
         f'<text x="88" y="{H-14}" font-family="Instrument Sans,Arial,sans-serif" font-size="20" fill="#93a0b1">{esc(d["foot"])}</text>',
         '</svg>']
    return "\n".join(s) + "\n"


def s3_lab(lang, pre, t):
    """Section 03 — interactive reconstruction widget + anatomy table, palette, motion notes, animated frames."""
    sc = SCENE[lang]
    w = []
    w.append('<div class="scene-lab reveal" id="scene-lab">')
    w.append(f'<div class="scene-top"><div><span class="scene-kick">{esc(sc["kick"])}</span>'
             f'<h3 class="scene-title">{esc(sc["title"])}</h3></div>'
             f'<span class="scene-mode">{esc(sc["mode"])}</span></div>')
    w.append('<div class="scene-body">')
    w.append(f'<div class="scene-stage"><canvas id="scene-canvas" aria-label="{esc(sc["aria"])}"></canvas>'
             f'<div class="scene-hud"><span class="dot" aria-hidden="true"></span><span id="scene-hud-text">Layer 00 · GatedDeltaNet</span></div>'
             f'<div class="scene-hint">{esc(sc["hint"])}</div></div>')
    w.append('<aside class="scene-insp" aria-label="Token inspector">')
    w.append(f'<div class="si-head"><span class="si-dot" aria-hidden="true"></span>{esc(sc["insp"])}</div>')
    w.append(f'<div class="si-token"><small>{esc(sc["cur"])}</small>'
             f'<div><strong id="si-token">the</strong><span id="si-id">ID 279</span></div></div>')
    w.append(f'<div class="si-vecwrap"><div class="si-row"><small>{esc(sc["vec"])}</small>'
             f'<span class="si-badge">{esc(sc["vecs"])}</span></div>'
             '<canvas id="si-vec" aria-hidden="true"></canvas>'
             f'<div class="si-legend"><span><i class="pos" aria-hidden="true"></i>{esc(sc["pos"])}</span>'
             f'<span><i class="neg" aria-hidden="true"></i>{esc(sc["neg"])}</span></div></div>')
    w.append(f'<div class="si-probs"><small>{esc(sc["next"])}</small><div id="si-probs"></div></div>')
    w.append(f'<p class="si-note">{esc(sc["greedy"])}</p>')
    w.append('</aside></div>')
    w.append('<div class="scene-ctl">'
             f'<button id="scene-play" type="button" aria-label="{esc(sc["pause"])}">Ⅱ</button>'
             f'<input id="scene-range" type="range" min="0" max="39" step="1" value="0" aria-label="{esc(sc["layer"])}">'
             f'<select id="scene-speed" aria-label="{esc(sc["speed"])}"><option value="0.5">0.5×</option>'
             '<option value="1" selected>1×</option><option value="2">2×</option></select>'
             f'<button id="scene-orbit" type="button" aria-pressed="true">{esc(sc["orbit"])}</button>'
             f'<button id="scene-reset" type="button">{esc(sc["reset"])}</button></div>')
    w.append(f'<div class="scene-tl"><small>{esc(sc["timeline"])}</small>'
             '<div class="scene-tokens" id="scene-tokens"></div>'
             f'<span class="scene-count" id="scene-count"></span></div>')
    w.append(f'<p class="scene-note small">{esc(sc["note"])}</p>')
    w.append('</div>')

    w.append(f'<h3>{esc(sc["h3b"])}</h3>')
    w.append(table(sc["rows"], sc["cols"], cls="plain scene-table"))
    w.append(f'<h3>{esc(sc["h3c"])}</h3><div class="swatches">')
    for hexv, label in sc["palette"]:
        w.append(f'<span class="sw"><i style="background:{esc(hexv)}" aria-hidden="true"></i><code>{esc(hexv)}</code><em>{esc(label)}</em></span>')
    w.append(f'</div><p class="small">{esc(sc["pald"])}</p>')
    w.append(f'<h3>{esc(sc["h3d"])}</h3><div class="motion-grid">')
    for title, desc in sc["motion"]:
        w.append(f'<div class="motion-card reveal"><b>{esc(title)}</b><p>{esc(desc)}</p></div>')
    w.append('</div>')
    w.append(f'<h3>{esc(sc["h3e"])}</h3><div class="shot-grid">')
    for i, (fn, ts, cap) in enumerate(t["s3"]["figs"]):
        w.append(
            f'<figure class="shot reveal shot-{i}" data-shot="{i}">'
            f'<div class="shot-frame">'
            f'<img src="{pre}assets/frames/{fn}" alt="{esc(cap)}" width="1114" height="720">'
            f'<span class="shot-sweep" aria-hidden="true"></span>'
            f'<span class="shot-pulse" aria-hidden="true"></span>'
            f'<span class="shot-bar" aria-hidden="true"></span>'
            f'<button class="shot-toggle" type="button" aria-pressed="true" aria-label="{esc(sc["pause"])}">Ⅱ</button>'
            f'</div>'
            f'<figcaption><b>{esc(ts)}</b> {esc(cap)}</figcaption></figure>')
    w.append('</div>')
    w.append(f'<p class="small">{esc(sc["shotnote"])}</p>')
    return w


def page(lang, t):
    pre = "" if lang == "ko" else "../"
    w = []
    w.append('<!doctype html>')
    w.append(f'<html lang="{lang}" data-theme-default="dark">')
    w.append('<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">')
    w.append(f'<title>{esc(t["title"])}</title>')
    w.append(f'<meta name="description" content="{esc(t["desc"])}">')
    w.append('<meta name="theme-color" content="#f6f5fa" media="(prefers-color-scheme: light)">')
    w.append('<meta name="theme-color" content="#0c0b14" media="(prefers-color-scheme: dark)">')
    w.append('<script>(function(){try{var s=localStorage.getItem("theme");if(s==="light"||s==="dark")document.documentElement.dataset.theme=s;}catch(e){}})();</script>')
    w.append(f'<link rel="stylesheet" href="{pre}styles.css">')
    for lg in ("ko", "en", "zh", "ja"):
        w.append(f'<link rel="alternate" hreflang="{lg}" href="{BASE}{"" if lg == "ko" else lg + "/"}">')
    w.append(f'<link rel="alternate" hreflang="x-default" href="{BASE}">')
    w.append('</head><body>')

    langs = [("ko", "", "KO"), ("en", "en/", "EN"), ("zh", "zh/", "中文"), ("ja", "ja/", "日本語")]
    links = "".join(f'<a{" class=\"on\"" if lg == lang else ""} href="{pre}{href}">{lbl}</a>' for lg, href, lbl in langs)
    theme_btn = ('<button class="themebtn" type="button" data-theme-toggle aria-label="Toggle dark mode">'
                 '<span class="moon" aria-hidden="true"></span><span class="sun" aria-hidden="true"></span></button>')
    w.append(f'<div class="topbar"><div class="wrap"><span>{esc(t["kicker"])} / {DATE}</span>'
             f'<span class="right">{theme_btn}<span class="langs">{links}</span></span></div></div>')

    w.append('<header class="wrap"><div class="hero"><div>')
    w.append(f'<p class="kicker">{esc(t["kicker"])}</p>')
    w.append(f'<h1>{esc(t["h1a"])}<br>{esc(t["h1b"])}<br><em>{esc(t["h1e"])}</em></h1>')
    w.append(f'<p class="lede">{esc(t["lede"])}</p>')
    w.append('</div><dl class="hero-meta">')
    w.append(f'<dt>{esc(t["meta"]["src"])}</dt><dd>{esc(AUTHOR)}<br>X · 2026-12-13</dd>')
    w.append(f'<dt>{esc(t["meta"]["pub"])}</dt><dd>2026-12-13 · 0:50 · 3340×2160</dd>')
    w.append(f'<dt>{esc(t["meta"]["sub"])}</dt><dd>{esc(t["subjects"])}</dd>')
    w.append('</dl></div></header>')

    w.append('<div class="wrap"><div class="shell"><aside class="toc">')
    w.append(f'<div class="toc-title">{esc(t["toc_title"])}</div>')
    for hid, label in t["toc"]:
        w.append(f'<a href="#{hid}">{esc(label)}</a>')
    w.append('</aside><main>')

    for i, key in enumerate(SECTIONS, 1):
        s = t[key]
        w.append(f'<section id="{key}"><h2><span class="num">{i:02d}</span>{esc(s["h"])}</h2>')
        if "p" in s:
            w.append(f'<p>{esc(s["p"])}</p>')
        if key == "s1":
            w.append('<div class="kpis">')
            for v, k in s["k"]:
                w.append(f'<div class="kpi"><span class="v">{esc(v)}</span><span class="k">{esc(k)}</span></div>')
            w.append('</div>')
            w.append(f'<p class="small">{esc(s["note"])}</p>')
        if "rows" in s:
            w.append(table(s["rows"], cls="plain"))
        if "tr" in s:
            w.append(table(s["tr"], s["th"]))
        if "ul" in s:
            w.append('<ul>' + "".join(f'<li>{esc(x)}</li>' for x in s["ul"]) + '</ul>')
        if "p2" in s:
            w.append(f'<p>{esc(s["p2"])}</p>')
        if key == "s3":
            w.extend(s3_lab(lang, pre, t))
        if "chart" in s:
            cid = s["chart"]
            w.append(f'<figure><img src="{pre}assets/svg/{lang}/{cid}.svg" alt="{esc(s["h"])}" width="{1600 if cid == "ref01" else 1400}" height="{900 if cid == "ref01" else 760}">'
                     f'<figcaption><b>{"FRAME DELTA" if cid == "curve" else "PARAMETERS"}</b></figcaption></figure>')
        if "figs" in s and key != "s3":
            for fn, ts, cap in s["figs"]:
                w.append(f'<figure><img src="{pre}assets/frames/{fn}" alt="{esc(cap)}" width="1114" height="720">'
                         f'<figcaption><b>{esc(ts)}</b> {esc(cap)}</figcaption></figure>')
        if "links" in s:
            for label, url in s["links"]:
                w.append(f'<p><a href="{esc(url)}" target="_blank" rel="noopener">{esc(label)}</a></p>')
        if "note" in s and key != "s1":
            w.append(f'<p class="small">{esc(s["note"])}</p>')
        w.append('</section>')

    w.append(f'<p class="small" style="padding-bottom:40px">{esc(t["srcnote"])}</p>')
    w.append('</main></div></div>')
    w.append('<footer><div class="wrap">')
    w.append(f'<div>{esc(t["footer"][0])}<br>영상 해부 · 정리 dogebi</div><div>{esc(t["footer"][1])}<br>{DATE}</div>')
    w.append('</div></footer>')
    w.append(f'<script>window.LANG="{lang}";</script>')
    sc = SCENE[lang]
    runtime = {k: sc[k] for k in ("pause", "play", "gdn", "sa", "lnum", "emb", "head", "nexttag", "count", "orbit")}
    w.append('<script>window.SCENE_TOKENS=' + json.dumps(TOKENS, ensure_ascii=False)
             + ';window.SCENE_PROBS=' + json.dumps(PROBS, ensure_ascii=False)
             + ';window.SCENE_IDS=' + json.dumps(IDS, ensure_ascii=False)
             + ';window.SCENE_STR=' + json.dumps(runtime, ensure_ascii=False) + ';</script>')
    w.append(f'<script src="{pre}theme.js" defer></script>')
    w.append(f'<script src="{pre}scene.js" defer></script>')
    w.append('<script>')
    w.append('document.documentElement.style.scrollBehavior="auto";')
    w.append('const links=[...document.querySelectorAll("aside.toc a")];')
    w.append('const secs=links.map(a=>document.querySelector(a.getAttribute("href"))).filter(Boolean);')
    w.append("const obs=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)links.forEach(a=>a.classList.toggle(\"on\",a.getAttribute(\"href\")===\"#\"+e.target.id));}),{rootMargin:\"-15% 0px -70% 0px\"});")
    w.append('secs.forEach(s=>obs.observe(s));')
    w.append('</script></body></html>')
    return "\n".join(w) + "\n"


def main():
    for lang, t in T.items():
        d = ROOT / "assets" / "svg" / lang
        d.mkdir(parents=True, exist_ok=True)
        (d / "curve.svg").write_text(svg_curve(lang), encoding="utf-8")
        out = ROOT if lang == "ko" else ROOT / lang
        out.mkdir(exist_ok=True)
        (out / "index.html").write_text(page(lang, t), encoding="utf-8")
        print("wrote", out / "index.html")


if __name__ == "__main__":
    main()
