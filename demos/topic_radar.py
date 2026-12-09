#!/usr/bin/env python3
"""内容选题雷达：对采集到的标题去重、按关键词权重打分，输出选题清单。
用法: python3 topic_radar.py items.json
JSON: [{"title": "...", "source": "...", "url": "..."}, ...]
n8n 版工作流负责定时从 RSS/公开接口采集，本脚本负责筛选排序。
"""
import json, re, sys

WEIGHTS = {"AI": 3, "自动化": 3, "副业": 2, "赚钱": 2, "教程": 2,
           "免费": 1, "工具": 1, "案例": 2, "避坑": 2, "涨价": 1}

def norm(title):
    return re.sub(r"[\s\W_]+", "", title.lower())

def main():
    items = json.load(open(sys.argv[1], encoding="utf-8"))
    seen, scored = set(), []
    for it in items:
        key = norm(it["title"])
        if key in seen:
            continue
        seen.add(key)
        hits = [k for k in WEIGHTS if k.lower() in it["title"].lower()]
        scored.append((sum(WEIGHTS[k] for k in hits), hits, it))
    scored.sort(key=lambda x: -x[0])
    print("# 今日选题清单\n")
    for score, hits, it in scored:
        tags = "、".join(hits) if hits else "无命中"
        print(f"- [{score}分|{tags}] {it['title']}（{it['source']}）{it['url']}")

if __name__ == "__main__":
    main()
