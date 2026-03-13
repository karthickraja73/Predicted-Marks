
hours = [1, 2, 3, 4, 5]
marks = [42, 50, 63, 72, 85]
x_mean = sum(hours) / len(hours)
y_mean = sum(marks) / len(marks)
num = sum((x - x_mean) * (y - y_mean) for x, y in zip(hours, marks))
den = sum((x - x_mean) ** 2 for x in hours)
m = num / den
b = y_mean - m * x_mean
x_new = 6
prediction = m * x_new + b

print("Predicted Marks:", prediction)