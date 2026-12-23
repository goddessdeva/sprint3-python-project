# a) Sum of NA, EU, and JP sales for one game
def calculate_total_sales(game):
    return game[NA_SALES] + game[EU_SALES] + game[JP_SALES]

print(calculate_total_sales(video_game_sales[0]))  # 74.28

# b) Filter games by genre, default 'Platform'
def filter_by_genre(data, genre='Platform'):
    matches = []
    for game in data:
        if game[GENRE] == genre:
            matches.append(game)
    return matches

print(len(filter_by_genre(video_game_sales)))              # 4 Platform games
print(len(filter_by_genre(video_game_sales, 'Sports')))    # 3 Sports games

# c) Formatted summary of a game
def get_summary(game):
    return f"{game[NAME]} ({game[YEAR]}) - {game[GENRE]} - ${game[GLOBAL_SALES]:.2f}M"

for game in video_game_sales:
    print(get_summary(game))
