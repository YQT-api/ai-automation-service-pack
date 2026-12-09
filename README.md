# AI 自动化服务包（演示版）

给小商家/自媒体的三个可落地自动化场景，均可独立运行验证，也可导入 n8n 定时执行。

## 三个演示

1. **订单日报自动汇总** `demos/order_report.py`
   订单 CSV → 成交额、客单价、退款率、热销 TOP5、类目占比、每日趋势。
2. **竞品价格变动监控** `demos/price_watch.py`
   两份价格快照对比 → 降价/涨价/售罄/上新/下架提醒（阈值可调）。
   数据为客户自备导出或公开接口，不做违规抓取。
3. **内容选题雷达** `demos/topic_radar.py`
   采集标题去重 + 关键词权重打分 → 每日选题清单。

## 快速验证

```bash
python3 demos/order_report.py sample_data/orders.csv
python3 demos/price_watch.py sample_data/prices_yesterday.csv sample_data/prices_today.csv
python3 demos/topic_radar.py sample_data/items.json
```

## n8n 版

`n8n/` 下三个工作流 JSON 可直接导入 n8n（自托管），把数据源替换为客户自己的表格/接口/RSS 后定时运行，通知渠道（企业微信/飞书/邮件）按客户现有工具接入。

## 交付边界

- 客户自备账号、数据源与 API Key；不代注册账号、不碰客户密码。
- 不做刷量、群发、违规抓取、绕过平台风控类需求。
- n8n 为 fair-code 许可：我们卖搭建与咨询服务，不转售托管服务。
