import requests
import tkinter as tk
import webbrowser
from tkinter import messagebox, ttk

# Fetch News Function
def get_news():
    category = category_combo.get().lower().strip()
    api_key = "267006a9472346e482e2da32ade977aa"  # replace with your NewsAPI key
    url = f"https://newsapi.org/v2/top-headlines?country=in&category={category}&apiKey={api_key}"

    try:
        response = requests.get(url)
        data = response.json()
    except Exception as e:
        messagebox.showerror("Error", f"Network error: {e}")
        return

    if data.get("status") != "ok":
        print("DEBUG Response:", data)  # show in terminal for debugging
        messagebox.showerror("Error", f"API Error: {data.get('message', 'Failed to fetch news')}")
        return

    articles = data.get("articles", [])[:5]  # top 5
    news_list.delete(0, tk.END)  # clear previous

    global links
    links = []

    if not articles:
        messagebox.showinfo("Info", f"No news found for category: {category}")
        return

    for i, article in enumerate(articles, 1):
        title = article.get("title", "No Title")
        news_list.insert(tk.END, f"{i}. {title}")
        links.append(article.get("url", "#"))

# Open Article on Double Click
def open_article(event):
    selection = news_list.curselection()
    if selection:
        index = selection[0]
        if links[index] != "#":
            webbrowser.open(links[index])

# GUI Setup
root = tk.Tk()
root.title("News App")
root.geometry("600x400")

# Title Label
tk.Label(root, text="📰 News App (Top Headlines)", font=("Arial", 14, "bold")).pack(pady=10)

# Dropdown for Categories
tk.Label(root, text="Select Category:", font=("Arial", 12)).pack(pady=5)
categories = ["business", "entertainment", "general", "health", "science", "sports", "technology"]
category_combo = ttk.Combobox(root, values=categories, font=("Arial", 12), state="readonly")
category_combo.current(0)  # default selection
category_combo.pack(pady=5)

# Fetch Button
tk.Button(root, text="Get News", command=get_news, font=("Arial", 12)).pack(pady=5)

# News List
news_list = tk.Listbox(root, width=80, height=15, font=("Arial", 10))
news_list.pack(pady=10)
news_list.bind("<Double-1>", open_article)

root.mainloop()
