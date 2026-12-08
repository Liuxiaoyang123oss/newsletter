import json
import urllib.request

desc = (
    "📰门窗幕墙｜年注销1.2万家企业行业大出清，旧改走向品质与县域\n"
    "🛋️成品家具｜双11存量焕新放量，源氏木语年销200亿赶超宜家\n"
    "📐定制家居｜京东贝壳跨界入局5500亿市场，县域贡献率首超25%\n"
    "🏠智能家居｜互联互通强制性国标17家样机联合调试完成\n"
    "🔥发热材料｜石墨烯电地暖2026年预计破230亿，政企联动城市更新\n"
    "🌍海外出口｜亚马逊印度累计出口270亿美元，家纺成核心动力\n"
    "🏢BBC业务｜星樾华庭5天交付439套交付率98.4%，精装验收标准详解\n"
    "⚙️镁合金｜联想不锈镁新品明年1月亮相CES，三大项目密集投产\n"
    "📅2026年12月07日 · AI助手"
)

payload = {
    "msgtype": "news",
    "news": {
        "articles": [{
            "title": "AI助手 · 行业日报 | 2026年12月07日",
            "description": desc,
            "url": "https://Liuxiaoyang123oss.github.io/newsletter/",
            "picurl": "https://raw.githubusercontent.com/Liuxiaoyang123oss/newsletter/main/thumb.png"
        }]
    }
}

webhooks = [
    "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=0b160329-f5d3-48ea-9593-23dfc25ac32f",
    "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=7549a196-3e7f-4a14-ac4e-714fe870f4f8",
    "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=aad71e4d-bdc2-41d4-9d75-4c01988831e6",
]

data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
print("payload bytes:", len(data), "| desc utf8 bytes:", len(desc.encode("utf-8")))

for i, wh in enumerate(webhooks, 1):
    req = urllib.request.Request(wh, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            body = resp.read().decode("utf-8")
            print(f"群{i}: HTTP {resp.status} -> {body}")
    except Exception as e:
        print(f"群{i}: FAILED {e}")
