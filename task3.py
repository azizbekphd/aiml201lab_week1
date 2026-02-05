def pass_fail(score):
    return 'Pass' if score >= 80 else 'Fail'


scores = [45, 67, 82, 59]
for s in scores:
    print(f'Score: {s} -> {pass_fail(s)}')
