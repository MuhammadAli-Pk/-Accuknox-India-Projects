import requests
import matplotlib.pyplot as plt


# 1. FETCH & PROCESS DATA

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url, timeout=10)
response.raise_for_status()
students_data = response.json()

student_names = [s["name"].split()[0] for s in students_data]
test_scores = [65 + (s["id"] * 7) % 34 for s in students_data]
average_score = sum(test_scores) / len(test_scores)


# 2. CREATE THE BAR CHART

plt.figure(figsize=(10, 6))


bars = plt.bar(student_names, test_scores, color="#4C72B0", edgecolor="black")


plt.axhline(
    average_score,
    color="#DD8452",
    linestyle="--",
    linewidth=2,
    label=f"Class Average ({average_score:.2f})"
)


for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height}",
        ha="center",
        va="bottom",
        fontsize=9
    )

# 3. ADD LABELS, SAVE & DISPLAY

plt.title("Student Test Scores vs. Class Average", fontsize=14, fontweight="bold")
plt.xlabel("Student Name", fontsize=11)
plt.ylabel("Test Score (out of 100)", fontsize=11)
plt.ylim(0, 110)  # Give extra breathing room at the top for the score numbers
plt.legend()
plt.tight_layout()

plt.savefig("student_scores_chart.png", dpi=150)
print(f"Class Average: {average_score:.2f}")
print("Chart saved as 'student_scores_chart.png'!")


plt.show()