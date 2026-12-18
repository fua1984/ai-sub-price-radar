"""AI 订阅卡网比价小雷达 (Demo)

模拟聚合多家卡网的 ChatGPT Plus / Claude Pro / Gemini / Cursor 报价，
按产品找出「有货最低价」，并打印一份 90 天价格走势摘要。
仅依赖标准库，数据为演示用途随机生成。
"""
import argparse
import random

PRODUCTS = ["ChatGPT Plus", "Claude Pro", "Gemini Advanced", "Cursor Pro"]
SHOPS = ["shop-alpha", "shop-beta", "shop-gamma", "shop-delta", "shop-epsilon"]
BASE_PRICE = {p: 20.0 for p in PRODUCTS}


def fetch_quotes(seed=42):
    """模拟抓取卡网货架：返回 (shop, product, price, in_stock)。"""
    rng = random.Random(seed)
    quotes = []
    for shop in SHOPS:
        for product in rng.sample(PRODUCTS, k=rng.randint(2, len(PRODUCTS))):
            price = round(BASE_PRICE[product] * rng.uniform(0.55, 1.10), 2)
            quotes.append((shop, product, price, rng.random() > 0.25))
    return quotes


def cheapest(quotes):
    """按产品聚合「有货最低价」。"""
    best = {}
    for shop, product, price, in_stock in quotes:
        if not in_stock:
            continue
        cur = best.get(product)
        if cur is None or price < cur[1]:
            best[product] = (shop, price)
    return best


def price_trend(product, days=90, seed=7):
    """模拟 90 天价格历史，返回 (最低, 最高, 今日)。"""
    rng = random.Random(seed + sum(map(ord, product)))
    p = BASE_PRICE[product]
    history = []
    for _ in range(days):
        p = max(5.0, p * rng.uniform(0.97, 1.02))
        history.append(round(p, 2))
    return min(history), max(history), history[-1]


def render(best):
    lines = [f"{'产品':<16}{'最低价':>10}  {'卡网':<14}{'90天区间':>22}"]
    lines.append("-" * 62)
    for product, (shop, price) in sorted(best.items(), key=lambda kv: kv[1][1]):
        low, high, _ = price_trend(product)
        lines.append(f"{product:<16}{price:>9.2f}$  {shop:<14}  ${low:.2f} ~ ${high:.2f}")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="AI 订阅卡网比价 Demo")
    parser.add_argument("--seed", type=int, default=42, help="随机种子")
    args = parser.parse_args()
    quotes = fetch_quotes(args.seed)
    print(f"抓取到 {len(quotes)} 条货架报价，覆盖 {len(SHOPS)} 家卡网\n")
    print(render(cheapest(quotes)))


if __name__ == "__main__":
    main()
