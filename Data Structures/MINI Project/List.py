# Project 2: Runner-up Score Finder

scores = [2, 3, 6, 6, 5]
unique_scores = list(set(scores))
unique_scores.sort(reverse=True)
runner_up = unique_scores[1]

print("Runner-up score is:", runner_up)
