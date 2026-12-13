"""Spend categorization reference demo.

Plain Python, no external packages, no network calls.
Every transaction, amount, and merchant below is invented
for illustration. This holds no real spending record and
describes no real card product.
"""

KEYWORDS = {
    "groceries": ["market", "grocery"],
    "travel": ["airline", "hotel"],
    "health": ["pharmacy", "clinic"],
    "entertainment": ["streaming", "cinema"],
    "dining": ["restaurant", "cafe"],
}

SAMPLE_TRANSACTIONS = [
    {"id": "txn 1", "description": "corner market weekly shop", "amount": 84},
    {"id": "txn 2", "description": "airline ticket booking", "amount": 320},
    {"id": "txn 3", "description": "pharmacy pickup", "amount": 26},
    {"id": "txn 4", "description": "streaming subscription", "amount": 15},
    {"id": "txn 5", "description": "restaurant dinner", "amount": 62},
    {"id": "txn 6", "description": "hardware store tools", "amount": 48},
    {"id": "txn 2", "description": "airline ticket booking", "amount": 320},
    {"id": "", "description": "cafe morning visit", "amount": 9},
    {"id": "txn 7", "description": "", "amount": 12},
    {"id": "txn 8", "description": "hotel stay", "amount": 0},
]


def categorize(transactions):
    accepted = []
    rejections = []
    seen_ids = set()
    categories = {}
    review = []

    for item in transactions:
        item_id = item.get("id", "")
        if not item_id:
            rejections.append("missing identifier")
            continue
        if item_id in seen_ids:
            rejections.append("duplicate item")
            continue
        description = item.get("description", "")
        if not description:
            rejections.append("missing description")
            continue
        amount = item.get("amount", 0)
        if not isinstance(amount, (int, float)) or amount <= 0:
            rejections.append("invalid amount")
            continue
        seen_ids.add(item_id)
        accepted.append(item)
        lowered = description.lower()
        matched = "uncategorized"
        for category, words in KEYWORDS.items():
            if any(word in lowered for word in words):
                matched = category
                break
        categories[item_id] = matched
        if matched == "uncategorized":
            review.append(item_id)

    return {
        "received": len(transactions),
        "accepted": len(accepted),
        "rejections": sorted(rejections),
        "categories": categories,
        "review": sorted(review),
    }


def main():
    result = categorize(SAMPLE_TRANSACTIONS)

    print("Spend categorization reference demo")
    print("All sample transactions are invented.")
    print(f"Transactions received: {result['received']}")
    print(f"Transactions accepted: {result['accepted']}")
    print(f"Rejection reasons: {', '.join(result['rejections'])}")
    for item_id in sorted(result["categories"]):
        print(f"{item_id}: {result['categories'][item_id]}")
    print(f"Marked for review: {', '.join(result['review'])}")

    assert result["received"] == 10
    assert result["accepted"] == 6
    assert result["rejections"] == [
        "duplicate item",
        "invalid amount",
        "missing description",
        "missing identifier",
    ]
    assert result["categories"]["txn 1"] == "groceries"
    assert result["categories"]["txn 2"] == "travel"
    assert result["categories"]["txn 3"] == "health"
    assert result["categories"]["txn 4"] == "entertainment"
    assert result["categories"]["txn 5"] == "dining"
    assert result["categories"]["txn 6"] == "uncategorized"
    assert result["review"] == ["txn 6"]

    print("All checks passed.")


if __name__ == "__main__":
    main()
