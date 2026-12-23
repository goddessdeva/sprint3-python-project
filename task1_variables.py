# a) Total number of games
total_games = len(video_game_sales)
print(total_games)  # 20

# b) Average global sales
total_sales = 0
for game in video_game_sales:
    total_sales += game[GLOBAL_SALES]

avg_global_sales = total_sales / total_games
print(f"Average global sales: {avg_global_sales:.2f} million USD")

# c) Wii Sports' share of total global sales
top_game_sales = video_game_sales[0][GLOBAL_SALES]
top_game_share = (top_game_sales / total_sales) * 100
print(f"Wii Sports accounts for {top_game_share:.2f}% of total global sales")
