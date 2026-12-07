# 잘.의.정.바 · 올.주.선.이 3D 캐릭터 8종 (2026-12-07 확정)

승태 님 지시("캐릭터들을 모두 3D로, 인트로에 쓴 선글라스 쓴 겅태처럼")로 제작한
**영상·썸네일·블로그 공용 3D 캐릭터 세트**입니다. 앞으로 두 채널 콘텐츠의 기본 자산으로 씁니다.

## 규격

| 항목 | 내용 |
| :--- | :--- |
| 화풍 | 3D 세미-리얼 애니메이션(Pixar급 렌더) — 부드러운 피부 셰이딩, 광택 있는 머리카락, 원단 질감 |
| 구도 | 상반신(머리~가슴) 정면, 중앙 정렬, 소프트 정면 스튜디오 조명 |
| 배경 | 연한 블루그레이 세로 그라데이션 `#B0BBC9` → `#BEC7D4` (8종 동일) |
| 스케일 | 머리 높이(정수리~목) **690px로 8종 통일** — 나란히 놓아도 얼굴 크기가 같습니다 |
| 텍스트 | 캐릭터 위에 글자·워터마크·이름표 없음 (겅태 가슴 명찰은 원본 유지) |
| 선글라스 | **겅태 전용 시그니처.** 나머지 7인은 눈이 보이게 제작 |

## 파일

| 캐릭터 | 역할 | 원본 PNG | 투명 PNG |
| :--- | :--- | :--- | :--- |
| 겅태 | 진행자 · 선글라스 | `geongtae_3d.png` | `투명배경/geongtae_3d_transparent.png` |
| 닥터 온 | 의사 · 흰 가운·청진기 | `doctor_3d.png` | `투명배경/doctor_3d_transparent.png` |
| 보람 | 성인 남성 · 하늘색 셔츠 | `boram_3d.png` | `투명배경/boram_3d_transparent.png` |
| 가온 | 성인 여성 · 민트 블라우스 | `gaon_3d.png` | `투명배경/gaon_3d_transparent.png` |
| 몽이 | 남자 어린이 · 올리브 스웨터 | `mongi_3d.png` | `투명배경/mongi_3d_transparent.png` |
| 콩이 | 여자 어린이 · 분홍 가디건 | `kongi_3d.png` | `투명배경/kongi_3d_transparent.png` |
| 느티 | 할아버지 · 둥근 안경·베이지 니트 조끼 | `neuti_3d.png` | `투명배경/neuti_3d_transparent.png` |
| 포근 | 할머니 · 로즈 가디건·꽃무늬 블라우스 | `pogeun_3d.png` | `투명배경/pogeun_3d_transparent.png` |

- `00_라인업_3D캐릭터_8종.png` — 8인 한눈에 보는 확인용 시트 (2400×1887)
- 원본 PNG: 배경 포함, 캐릭터에 꽉 차게 크롭(가로 776~1209px). 썸네일·블로그 삽화용
- 투명 PNG: 배경 제거(RGBA, rembg u2net). 쇼츠 9:16·16:9 영상 합성용

## 사용 규칙

1. `잘.의.정.바`·`올.주.선.이` 영상/썸네일/블로그에서 **이 8종을 기본 캐릭터로 사용**합니다.
2. 주제에 맞는 캐릭터만 씁니다(예: 밤 가려움 → 닥터 온 + 포근 + 콩이).
3. 다이나믹한 연출은 투명 PNG를 배경 위에 얹고 살짝 흔들거나 밀어 넣는 모션으로 처리합니다(정지 화면 금지 규칙 유지).
4. 겅태만 선글라스를 씁니다. 다른 캐릭터에 선글라스를 씌우지 않습니다.
5. 캐릭터에 글자·로고를 덧그리지 않습니다. 이름은 화면 자막으로 따로 띄웁니다.

## 재생성·수정

- 소스와 스크립트: `work/characters-3d/`
  - `raw/` — 생성 원본 8장(가공 전, 재크롭·재합성용)
  - `raw/cut/` — 배경 제거 컷아웃
  - `build_assets.py` — 컷아웃 → 머리 높이 690px 통일 → 배경 합성 (투명본·원본 동시 생성)
  - `make_lineup.py` — 라인업 시트
  - `meta.json` — 캐릭터별 라벨·파일·크기
- 스타일 고정 프롬프트(재생성 시 그대로 사용):
  > Convert this cartoon sticker into a 3D semi-realistic animated-film character render in the style of a live-action-grade animated feature (Pixar/Disney realistic). Adult facial structure: mature defined jawline, natural realistic eye size and eye placement (NOT oversized cartoon eyes, NOT chibi, NOT a teenager), smooth soft skin with subtle pores and shading, glossy detailed hair strands, soft fabric texture with visible weave. Head-and-shoulders bust portrait, front-facing, centered, semi-realistic adult human proportions, shoulders visible. Keep the exact same outfit and hairstyle and colors as the original design. Calm friendly expression looking at the camera, eyes clearly visible and open. Plain seamless light blue-gray studio background, soft clean front studio lighting. No sunglasses, no text, no name tag, no logo, no watermark, no sticker outline, no border, no shadow on the background.

## 기존 세트와의 구분

- `work/content-automation-engine/assets/characters/*.png` — 2026-11-24 확정 **2D 종이인형**(검은 테두리, 블로그 삽화·까딱까딱 쇼츠용). 그대로 유지
- 이번 세트 — **3D 세미-리얼**(영상 인트로·썸네일·롱폼/쇼츠 합성용). 새 기본값
