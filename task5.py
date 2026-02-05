study_hours = [2, 4, 6, 8]
scores = [55, 65, 75, 85]

assert len(study_hours) == len(scores)

mean_x = sum(study_hours) / len(study_hours)
mean_y = sum(scores) / len(scores)

m = (
    sum([(h - mean_x) * (s - mean_y) for h, s in zip(study_hours, scores)]) /
    sum([(h - mean_x) ** 2 for h in study_hours])
)
b = mean_y - m * mean_x


def predict(x):
    return m * x + b


print('Average score increase for every 2 hours of study:', m * 2)
print('Predicted score for 10 hours of study:', predict(10))
