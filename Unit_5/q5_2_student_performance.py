# Name: Yash Kumar Singh
# Roll Number: RU-25-11630
# Unit: 5
# Question Number: 5.2

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # Render to PNG without opening a desktop window.
import matplotlib.pyplot as plt
import pandas as pd

HERE = Path(__file__).resolve().parent
SUBJECTS = ["Python", "Math", "DSA", "AI", "English"]


def grade(percent):
    if percent >= 90:
        return "A"
    if percent >= 80:
        return "B"
    if percent >= 70:
        return "C"
    if percent >= 60:
        return "D"
    return "F"


def save(fig, filename):
    fig.tight_layout()
    fig.savefig(HERE / filename, dpi=300, bbox_inches="tight")
    plt.close(fig)


def main():
    students = pd.read_csv(HERE / "student_marks.csv")
    averages = students[SUBJECTS].mean()
    students["Total"] = students[SUBJECTS].sum(axis=1)
    students["Percentage"] = students["Total"] / (len(SUBJECTS) * 100) * 100
    students["Grade"] = students["Percentage"].map(grade)

    print("Subject averages:\n", averages.round(2).to_string())
    print("\nStudent results:\n", students.to_string(index=False))
    students.to_csv(HERE / "student_results.csv", index=False)

    colors = ["#2863a8", "#218358", "#8e4290", "#a55a14", "#a3364d"]
    plt.rcParams.update({"font.size": 11, "axes.titleweight": "bold"})

    fig, ax = plt.subplots(figsize=(7, 4))
    bars = ax.bar(averages.index, averages.values, color=colors, label="Mean score")
    ax.bar_label(bars, fmt="%.1f", padding=3)
    ax.set(title="Average marks by subject", ylabel="Marks out of 100", ylim=(0, 105))
    ax.set_axisbelow(True)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.legend(loc="upper right")
    save(fig, "subject_averages.png")

    counts = students["Grade"].value_counts().reindex(list("ABCDF"), fill_value=0)
    counts = counts[counts > 0]
    # Separate the largest slice so the most common grade is easy to see.
    explode = [0.09 if letter == counts.idxmax() else 0 for letter in counts.index]
    grade_colors = dict(zip("ABCDF", colors))
    fig, ax = plt.subplots(figsize=(6.4, 4.3))
    wedges, _, _ = ax.pie(
        counts.values, startangle=90, explode=explode, autopct="%1.1f%%",
        colors=[grade_colors[letter] for letter in counts.index],
        textprops={"color": "white", "weight": "bold"},
        wedgeprops={"edgecolor": "white"}
    )
    ax.legend(wedges, [f"{g}: {n}" for g, n in counts.items()],
              title="Grade: students", loc="center left", bbox_to_anchor=(1, 0.5))
    ax.set_title("Grade distribution")
    save(fig, "grade_distribution.png")

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.hist(students["Percentage"], bins=range(0, 101, 10),
            color="#2863a8", edgecolor="white", label="Students")
    ax.set(title="Distribution of overall percentages", xlabel="Percentage",
           ylabel="Number of students", xlim=(0, 100))
    ax.set_xticks(range(0, 101, 10))
    ax.set_axisbelow(True)
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.legend()
    save(fig, "percentage_histogram.png")


if __name__ == "__main__":
    main()
