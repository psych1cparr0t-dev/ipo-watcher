import yfinance as yf
import feedparser
from datetime import datetime
import os

RECENT_IPOS = ["RDDT", "ARM", "CART", "KVYO", "BIRK"]
NEWS_RSS = "https://news.google.com/rss/search?q=upcoming+IPO+stock+market"
OUTPUT_FILE = "ipo_report.md"

def fetch_ipo_news():
    feed = feedparser.parse(NEWS_RSS)
    return feed.entries[:5]

def fetch_recent_ipo_data():
    data = []
    for ticker in RECENT_IPOS:
        stock = yf.Ticker(ticker)
        try:
            info = stock.info
            data.append({
                "ticker": ticker,
                "price": info.get("currentPrice", "N/A"),
                "market_cap": info.get("marketCap", "N/A"),
                "forward_pe": info.get("forwardPE", "N/A")
            })
        except Exception as e:
            print(f"Failed to fetch data for {ticker}: {e}")
    return data

def format_market_cap(num):
    if num == "N/A": return num
    if num >= 1e9:
        return f"${num/1e9:.2f}B"
    elif num >= 1e6:
        return f"${num/1e6:.2f}M"
    return f"${num}"

def update_report(news, stocks):
    today_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(OUTPUT_FILE, "w") as f:
        f.write(f"# IPO Watcher Daily Report\n")
        f.write(f"*Last Updated: {today_str}*\n\n")
        
        f.write("## Recent IPO Performance\n")
        f.write("| Ticker | Current Price | Market Cap | Forward P/E |\n")
        f.write("|--------|---------------|------------|-------------|\n")
        for s in stocks:
            mc = format_market_cap(s['market_cap'])
            price = f"${s['price']}" if s['price'] != 'N/A' else 'N/A'
            f.write(f"| **{s['ticker']}** | {price} | {mc} | {s['forward_pe']} |\n")
            
        f.write("\n## Upcoming IPO News & Sentiment\n")
        if not news:
            f.write("No news found today.\n")
        else:
            for entry in news:
                f.write(f"* [{entry.title}]({entry.link})\n")

if __name__ == "__main__":
    print("Fetching IPO Data...")
    stocks_data = fetch_recent_ipo_data()
    print("Fetching IPO News...")
    news_data = fetch_ipo_news()
    
    update_report(news_data, stocks_data)
    print(f"Report updated at {OUTPUT_FILE}")
