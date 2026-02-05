scores = [35, 58, 62, 74, 89, 45]

for score in scores:
    grade = 'Invalid score'
    if (score >= 0 and score < 50):
        grade = 'Low'
    elif (score >= 50 and score <= 70):
        grade = 'Medium'
    elif (score > 70 and score <= 100):
        grade = 'High'
    print(f'Input: {score} -> Output: {grade}')
