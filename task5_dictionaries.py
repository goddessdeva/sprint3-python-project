# a) Total global sales per genre
sales_by_genre = {}
for game in video_game_sales:
    genre = game[GENRE]
    sales_by_genre[genre] = sales_by_genre.get(genre, 0) + game[GLOBAL_SALES]
print(sales_by_genre)

# b) Count of games per publisher
games_per_publisher = {}
for game in video_game_sales:
    publisher = game[PUBLISHER]
    games_per_publisher[publisher] = games_per_publisher.get(publisher, 0) + 1
print(games_per_publisher)

# c) Details of the #1 ranked game
top = video_game_sales[0]
top_game = {
    'name': top[NAME],
    'year': top[YEAR],
    'genre': top[GENRE],
    'publisher': top[PUBLISHER],
    'global_sales': top[GLOBAL_SALES],
}
for key, value in top_game.items():
    print(f"{key}: {value}")
