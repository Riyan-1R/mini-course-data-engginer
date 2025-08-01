import requests
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# Ambil data dari API
url = "https://www.freetogame.com/api/games"
response = requests.get(url)
games = response.json()

# Ekstrak data
data = []
for game in games:
    data.append({
        "Nama": game["title"],
        "Genre": game["genre"],
        "Platform": game["platform"],
        "Developer": game["developer"],
        "Rilis": game["release_date"]
    })

df = pd.DataFrame(data)

# ✅ Simpan ke Excel
df.to_excel("games_list.xlsx", index=False)
print("✅ Data disimpan ke Excel: games_list.xlsx")

# ✅ Simpan ke SQLite
conn = sqlite3.connect("games_list.db")
df.to_sql("games", conn, if_exists="replace", index=False)
conn.close()
print("✅ Data disimpan ke database: games_list.db (tabel: games)")

# ✅ Visualisasi: Jumlah Game per Genre
genre_counts = df["Genre"].value_counts()
plt.figure(figsize=(10, 6))
genre_counts.plot(kind="bar", color="skyblue", edgecolor="black")
plt.title("Jumlah Game Gratis Berdasarkan Genre")
plt.xlabel("Genre")
plt.ylabel("Jumlah Game")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()

# Simpan grafik
plt.savefig("chart_games_by_genre.png")
plt.show()
print("✅ Chart disimpan ke file: chart_games_by_genre.png")
