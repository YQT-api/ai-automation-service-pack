#!/usr/bin/env python3
"""订单日报自动汇总：读取订单 CSV，输出 Markdown 日报。
用法: python3 order_report.py orders.csv [report.md]
CSV 列: date,order_id,product,category,qty,amount,status
status 取值: paid / refunded / cancelled
"""
import csv, sys
from collections import defaultdict

def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "orders.csv"
    dst = sys.argv[2] if len(sys.argv) > 2 else None
    rows = list(csv.DictReader(open(src, encoding="utf-8-sig")))
    paid = [r for r in rows if r["status"] == "paid"]
    refunded = [r for r in rows if r["status"] == "refunded"]
    gmv = sum(float(r["amount"]) for r in paid)
    refund_amt = sum(float(r["amount"]) for r in refunded)
    by_product = defaultdict(float); by_cat = defaultdict(float); by_day = defaultdict(float)
    for r in paid:
        by_product[r["product"]] += float(r["amount"])
        by_cat[r["category"]] += float(r["amount"])
        by_day[r["date"]] += float(r["amount"])
    aov = gmv / len(paid) if paid else 0
    refund_rate = len(refunded) / len(rows) * 100 if rows else 0
    lines = ["# 订单日报", "",
             f"- 订单总数: {len(rows)}（成交 {len(paid)} / 退款 {len(refunded)}）",
             f"- 成交额: ¥{gmv:,.2f}，客单价: ¥{aov:,.2f}",
             f"- 退款金额: ¥{refund_amt:,.2f}，退款率: {refund_rate:.1f}%", "",
             "## 热销商品 TOP5"]
    for name, amt in sorted(by_product.items(), key=lambda x: -x[1])[:5]:
        lines.append(f"- {name}: ¥{amt:,.2f}")
    lines += ["", "## 类目占比"]
    for name, amt in sorted(by_cat.items(), key=lambda x: -x[1]):
        lines.append(f"- {name}: ¥{amt:,.2f}（{amt/gmv*100:.1f}%）" if gmv else f"- {name}: ¥0")
    lines += ["", "## 每日成交额"]
    for day in sorted(by_day):
        lines.append(f"- {day}: ¥{by_day[day]:,.2f}")
    out = "\n".join(lines) + "\n"
    if dst:
        open(dst, "w", encoding="utf-8").write(out)
    print(out)

if __name__ == "__main__":
    main()
