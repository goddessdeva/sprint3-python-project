# a) 5th game, extract just "Pokemon"
game_name = video_game_sales[4][NAME]          # 'Pokemon Red/Blue'
print(game_name[:7])                            # 'Pokemon'

# b) Clean messy names
messy_names = ['  Wii Sports  ', 'TETRIS', '  mario kart WII']
for name in messy_names:
    print(name.strip().lower())

# c) Formatted summary of the #1 game
top = video_game_sales[0]
print(f"#{top[RANK]} Best Seller: {top[NAME]} ({top[YEAR]}) - ${top[GLOBAL_SALES]:.2f}M global sales")
