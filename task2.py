study_hours = [1, 2, 3, 4, 5]
exam_scores = [50, 55, 65, 70, 80]

assert len(study_hours) == len(exam_scores)

for h, s in zip(study_hours, exam_scores):
    print(f'Input: {h} hours -> Output: {s} marks')
