import requests

def get_news(category="technology"):
    api_key = "267006a9472346e482e2da32ade977aa"  # replace with your NewsAPI key
    url = f"https://newsapi.org/v2/top-headlines?country=in&category={category}&apiKey={api_key}"
    
    response = requests.get(url)
    data = response.json()
    
    if data.get("status") != "ok":
        print("❌ Error:", data.get("message", "Failed to fetch news"))
        return
    
    articles = data["articles"][:5]  # get top 5
    print(f"\n📰 Top {category.capitalize()} News:\n")
    for i, article in enumerate(articles, 1):
        print(f"{i}. {article['title']}")
        print(f"   {article['url']}\n")

if __name__ == "__main__":
    category = input("Enter category (technology, sports, business, health, science): ")
    get_news(category.lower())
