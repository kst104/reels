# 인스타 운영시키기 · 카드뉴스 생성기

`python3 ig/tools/cardnews.py spec.json ig/YYYY-MM-DD/card/` → card1.jpg … card6.jpg (1080×1350)

- spec 형식과 규칙은 cardnews.py 맨 위 설명 참고.
- 캐릭터: `ig/characters/transparent/*.png` (겅태·닥터 온·보람·가온·몽이·콩이·느티·포근)
- 글꼴: Black Han Sans, NanumGothic — SIL Open Font License 1.1 (google/fonts 저장소에서 가져옴). 글꼴만 따로 재배포하지 않는다.
- 인스타 게시: Windsor.ai `create_carousel_post` (image_urls = raw.githubusercontent 주소, is_ai_generated true).
