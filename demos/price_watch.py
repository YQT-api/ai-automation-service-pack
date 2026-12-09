#!/usr/bin/env python3
"""竞品价格变动监控：对比两份价格快照 CSV，输出变动提醒。
用法: python3 price_watch.py yesterday.csv today.csv [threshold_percent]
CSV 列: sku,name,price,stock
数据来源为客户自备导出/公开接口，本工具不做违规抓取。
"""
import csv, sys

def load(path):
    return {r["sku"]: r for r in csv.DictReader(open(path, encoding="utf-8-sig"))}

def main():
    old, new = load(sys.argv[1]), load(sys.argv[2])
    threshold = float(sys.argv[3]) if len(sys.argv) > 3 else 5.0
    alerts = []
    for sku, cur in new.items():
        if sku not in old:
            alerts.append(f"🆕 新上架: {cur['name']} ¥{float(cur['price']):.2f}")
            continue
        prev = old[sku]
        p_old, p_new = float(prev["price"]), float(cur["price"])
        if p_old > 0:
            change = (p_new - p_old) / p_old * 100
            if abs(change) >= threshold:
                arrow = "📉 降价" if change < 0 else "📈 涨价"
                alerts.append(f"{arrow}: {cur['name']} ¥{p_old:.2f} → ¥{p_new:.2f}（{change:+.1f}%）")
        if int(prev["stock"]) > 0 and int(cur["stock"]) == 0:
            alerts.append(f"⚠️ 已售罄: {cur['name']}")
    for sku, prev in old.items():
        if sku not in new:
            alerts.append(f"❌ 已下架: {prev['name']}")
    print("# 价格变动提醒\n")
    print("\n".join(f"- {a}" for a in alerts) if alerts else "今日无显著变动。")

if __name__ == "__main__":
    main()
