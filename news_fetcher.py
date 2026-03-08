import feedparser

def fetch_news(output_file="bigdata.txt"):
    url = "http://feeds.bbci.co.uk/news/rss.xml"
    feed = feedparser.parse(url)

    with open(output_file, "w", encoding="utf-8") as f:
        for entry in feed.entries:
            f.write(entry.title + "\n")
            f.write(entry.summary + "\n\n")

    print("News data saved to", output_file)
if __name__ == "__main__":
    fetch_news()