
import requests
import matplotlib.pyplot as plt
import numpy as np

# Local Student Scores API URL
url = "http://127.0.0.1:5000/students"

# Fetch student data from API
response = requests.get(url, timeout=10)

if response.status_code == 200:

    students = response.json()

    print("\nSTUDENT PERFORMANCE REPORT")
    print("=" * 40)

    # Display student records
    for student in students:
        print(
            f"ID: {student['id']} | "
            f"Name: {student['name']} | "
            f"Score: {student['score']}"
        )

    # Extract names and scores
    names = [student["name"] for student in students]
    scores = [student["score"] for student in students]

    if not scores:
        print("No student records available.")

    else:
        # Calculate average
        average_score = sum(scores) / len(scores)

        print("\nTotal Students:", len(students))
        print("Average Score:", round(average_score, 2))

        # Create professional chart
        plt.figure(figsize=(11, 7))

        ax = plt.gca()
        ax.set_facecolor("#F4F7FB")
        plt.gcf().set_facecolor("#F4F7FB")

        # Create gradient-style bars
        colors = plt.cm.viridis(
            np.linspace(0.25, 0.85, len(scores))
        )

        bars = plt.bar(
            names,
            scores,
            color=colors,
            width=0.55,
            edgecolor="white",
            linewidth=2,
            zorder=3
        )

        # Add score labels above bars
        for bar, score in zip(bars, scores):
            plt.text(
                bar.get_x() + bar.get_width() / 2,
                bar.get_height() + 1.5,
                str(score),
                ha="center",
                fontsize=12,
                fontweight="bold",
                color="#263238"
            )

        # Average score reference line
        plt.axhline(
            y=average_score,
            color="#E76F51",
            linestyle="--",
            linewidth=2,
            label=f"Average Score: {average_score:.1f}"
        )

        # Titles and labels
        plt.title(
            "STUDENT PERFORMANCE DASHBOARD",
            fontsize=17,
            fontweight="bold",
            color="#263238",
            pad=22
        )

        plt.xlabel(
            "Student Names",
            fontsize=12,
            fontweight="bold"
        )

        plt.ylabel(
            "Test Scores",
            fontsize=12,
            fontweight="bold"
        )

        # Chart formatting
        plt.ylim(0, 110)
        plt.yticks(range(0, 101, 10))
        plt.grid(
            axis="y",
            linestyle="--",
            alpha=0.3,
            zorder=0
        )

        plt.legend(
            loc="upper right",
            frameon=True
        )

        # Remove unnecessary borders
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)

        plt.tight_layout()

        # Save high-quality chart
        plt.savefig(
            "student_scores_chart.png",
            dpi=300,
            bbox_inches="tight"
        )

        print("\nChart saved successfully!")
        print("File: student_scores_chart.png")

        # Display chart
        plt.show()

else:
    print("API request failed!")
    print("Status Code:", response.status_code)
