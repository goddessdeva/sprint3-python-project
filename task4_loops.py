# a) Games with more than 25 million global sales
for game in video_game_sales:
    if game[GLOBAL_SALES] > 25:
        print(game[NAME], game[GLOBAL_SALES])

# b) Games released before 2000
pre_2000_count = 0
for game in video_game_sales:
    if game[YEAR] < 2000:
        pre_2000_count += 1
print(pre_2000_count)

# c) Total NA and JP sales
na_total = 0
jp_total = 0
for game in video_game_sales:
    na_total += game[NA_SALES]
    jp_total += game[JP_SALES]

print(f"North America total: {na_total:.2f}")
print(f"Japan total: {jp_total:.2f}")

if na_total > jp_total:
    print("North America had higher sales")
elif jp_total > na_total:
    print("Japan had higher sales")
else:
    print("Both regions had equal sales")

# d) Nintendo-published games
nintendo_games = []
for game in video_game_sales:
    if game[PUBLISHER] == 'Nintendo':
        nintendo_games.append(game[NAME])
print(nintendo_games)
print(len(nintendo_games))
