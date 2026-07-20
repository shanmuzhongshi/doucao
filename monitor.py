import urllib.request
import urllib.parse

# ========== 下面3行修改成你的信息 ==========
MONITOR_URL = "https://www.smokingpipes.com/pipe-tobacco/samuel-gawith/"
TRIGGER_KEYWORD = "Add to Cart"
SERVERCHAN_SENDKEY = "SCT381780T31vmp5Vbcj134oWn79M7QI5G"
# ========== 以上是修改区域 ==========

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.9",
    "Upgrade-Insecure-Requests": "1",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "none",
    "Referer": "https://www.google.com/"
}

def main():
    try:
        req = urllib.request.Request(MONITOR_URL, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=20) as response:
            page_content = response.read().decode("utf-8", errors="ignore")
        
        if TRIGGER_KEYWORD in page_content:
            push_url = f"https://sctapi.ftqq.com/{SERVERCHAN_SENDKEY}.send"
            data = urllib.parse.urlencode({
                "title": "⚠️ 斗草补货提醒",
                "desp": f"检测到页面出现 [{TRIGGER_KEYWORD}]，商品已补货。\n\n直达链接：{MONITOR_URL}"
            }).encode("utf-8")
            
            push_req = urllib.request.Request(push_url, data=data, method="POST")
            urllib.request.urlopen(push_req)
            print("检测到有货，已推送微信通知")
        else:
            print("未检测到有货，商品仍缺货")
            
    except Exception as e:
        print(f"运行出错：{str(e)}")

if __name__ == "__main__":
    main()import urllib.request
import urllib.parse
