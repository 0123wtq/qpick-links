#!/usr/bin/env python3
"""도감 템포 릴스 6~10번(큐픽 #19~#23) 카드 추가."""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent
P = ROOT / "products.json"
d = json.loads(P.read_text(encoding="utf-8"))

existing = {p["id"] for p in d["products"]}

new = [
    {
        "id": "19",
        "category": "생활",
        "emoji": "🧺",
        "name": "스타리움 무타공 흡착 접이식 원룸 빨래 건조대 (블랙)",
        "option": "블랙 · 7.5×29×35cm",
        "hook": "못 안 박고 붙이는 접이식 건조대. 수건도 옷걸이도 걸고, 안 쓸 땐 얇게 접어 둬요.",
        "price": "9,340원",
        "main": {"label": "쿠팡에서 보기", "url": "https://link.coupang.com/a/jhez36DBkq"},
        "sub": [
            {"label": "사봄가봄 쇼츠", "url": "https://youtube.com/shorts/PmYuFl4_LLE", "icon": "play"},
            {"label": "인스타 릴스", "url": "https://www.instagram.com/reel/Dgq4pOtgbKx/", "icon": "play"},
        ],
    },
    {
        "id": "20",
        "category": "생활",
        "emoji": "🚿",
        "name": "미니플랜 무타공 욕실선반 스텐 접착식 (실버)",
        "option": "실버 · 32×12.5×7.5cm · SUS304 · 후크 6개",
        "hook": "구멍 안 뚫는 스텐 욕실선반. 물기 있는 욕실에서도 후크 6개로 넉넉하게 수납해요.",
        "price": "15,900원",
        "original_price": "25,900원",
        "discount": "쿠폰할인",
        "main": {"label": "쿠팡에서 보기", "url": "https://link.coupang.com/a/jheBVxRDoW"},
        "sub": [
            {"label": "사봄가봄 쇼츠", "url": "https://youtube.com/shorts/CZEtS54oM5w", "icon": "play"},
            {"label": "인스타 릴스", "url": "https://www.instagram.com/reel/Dgq465ugwG6/", "icon": "play"},
        ],
    },
    {
        "id": "21",
        "category": "취미",
        "emoji": "📷",
        "name": "Cwatcun CB490 하드쉘 카메라 파우치 (그린)",
        "option": "그린 · 10.5×6.5×13.5cm · 브라운·핑크 선택 가능",
        "hook": "겉은 단단한 하드쉘, 안쪽은 푹신한 쿠션. 미니 디카를 기스 없이 들고 다녀요.",
        "price": "11,840원",
        "main": {"label": "쿠팡에서 보기", "url": "https://link.coupang.com/a/jheDNCFrgG"},
        "sub": [
            {"label": "사봄가봄 쇼츠", "url": "https://youtube.com/shorts/nawL_7SqnZQ", "icon": "play"},
            {"label": "인스타 릴스", "url": "https://www.instagram.com/reel/Dgq5REQAJVw/", "icon": "play"},
        ],
    },
    {
        "id": "22",
        "category": "가구",
        "emoji": "🛋️",
        "name": "모드넬 접이식 소파베드 (그레이·1인용)",
        "option": "1인용 그레이 · 폭 65 × 길이 190cm · 쿠션 1개 · 2인용 98,800원",
        "hook": "앉을 땐 소파, 펴면 침대. 원룸에서 소파와 침대를 하나로 쓰는 접이식 소파베드예요.",
        "price": "1인용 74,800원",
        "main": {"label": "쿠팡에서 보기", "url": "https://link.coupang.com/a/jheFKJH0do"},
        "sub": [
            {"label": "사봄가봄 쇼츠", "url": "https://youtube.com/shorts/nEdAhPlwEY8", "icon": "play"},
            {"label": "인스타 릴스", "url": "https://www.instagram.com/reel/Dgq5j_0gjxC/", "icon": "play"},
        ],
    },
    {
        "id": "23",
        "category": "인테리어",
        "emoji": "🌿",
        "name": "오버조이 마크라메 북유럽스타일 벽장식 (그린)",
        "option": "그린 · 40×83cm · 그린옐로우·블루 선택 가능",
        "hook": "손으로 엮은 마크라메 한 장이면 빈 벽이 끝. 끈 하나로 걸기만 하면 돼요.",
        "price": "11,070원",
        "original_price": "11,770원",
        "discount": "5%",
        "main": {"label": "쿠팡에서 보기", "url": "https://link.coupang.com/a/jheIpQHfSm"},
        "sub": [
            {"label": "사봄가봄 쇼츠", "url": "https://youtube.com/shorts/ohAtxAv04dQ", "icon": "play"},
            {"label": "인스타 릴스", "url": "https://www.instagram.com/reel/Dgq597qgXhf/", "icon": "play"},
        ],
    },
]

for item in new:
    if item["id"] in existing:
        print("skip existing", item["id"])
        continue
    d["products"].append(item)

P.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("products:", len(d["products"]))
