# a) All game names
game_names = []
for game in video_game_sales:
    game_names.append(game[NAME])
print(game_names)

# b) Add a new game
video_game_sales.append([21, 'Animal Crossing: New Horizons', 'NS', 2020, 'Simulation', 'Nintendo', 7.45, 5.21, 7.37, 31.18])
print(len(video_game_sales))  # 21

# c) Dataset metadata as a tuple
dataset_info = (len(video_game_sales), 10, 'Video Game Sales')
print(dataset_info)

# A tuple is better here because this metadata describes a fixed set of facts
# about the dataset (count, column count, name) that shouldn't be changed
# piecemeal. Tuples are immutable, so they protect that information from
# accidental modification and signal to anyone reading the code that these
# values are constants, not a working collection to be edited.
