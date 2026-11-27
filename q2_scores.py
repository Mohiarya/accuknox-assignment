import requests
import matplotlib.pyplot as plt

# no API link was given, so I serve students.json on my own laptop with:
# python3 -m http.server 8000 --bind 127.0.0.1
url = "http://127.0.0.1:8000/students.json"

response = requests.get(url, timeout=15)
response.raise_for_status()
students = response.json()

names = []
scores = []
for student in students:
    names.append(student["name"])
    scores.append(student["score"])

average = sum(scores) / len(scores)
print("Average score:", round(average, 2))

# bar chart with a line for the average
plt.figure(figsize=(10, 6))
plt.bar(names, scores)
plt.axhline(average, color="red", linestyle="--", label="Average")
plt.title("Student Test Scores")
plt.xlabel("Student")
plt.ylabel("Score")
plt.legend()
plt.savefig("scores_chart.png")
plt.show()