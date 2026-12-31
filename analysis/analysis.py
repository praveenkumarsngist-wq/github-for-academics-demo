"""Study hours vs exam scores: simple analysis for the workshop demo."""
import csv

hours, scores = [], []
with open('data/study_scores.csv') as f:
    for row in csv.DictReader(f):
        hours.append(float(row['study_hours']))
        scores.append(float(row['exam_score']))

n = len(hours)
mean_h = sum(hours) / n
mean_s = sum(scores) / n
cov = sum((h - mean_h) * (s - mean_s) for h, s in zip(hours, scores))
var_h = sum((h - mean_h) ** 2 for h in hours)
var_s = sum((s - mean_s) ** 2 for s in scores)
r = cov / (var_h * var_s) ** 0.5

print(f'Students: {n}')
print(f'Average study hours: {mean_h:.1f}')
print(f'Average exam score: {mean_s:.1f}')
print(f'Correlation (r): {r:.2f}')
