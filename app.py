
from flask import Flask, render_template, request
from model import predict_salary
import matplotlib.pyplot as plt
import os

app = Flask(__name__)

history = []

@app.route("/")
def home():
    return render_template(
        "index.html",
        prediction=None,
        history=[],
        graph=None
    )

@app.route("/predict", methods=["POST"])
def predict():
    experience = float(request.form["experience"])
    salary = predict_salary(experience)

    history.append({
        "experience": experience,
        "salary": salary
    })

    if len(history) > 5:
        history.pop(0)

    os.makedirs("static", exist_ok=True)

    years = list(range(11))
    salaries = [predict_salary(y) for y in years]

    plt.figure(figsize=(10, 5), facecolor="#ffffff")
    ax = plt.gca()
    ax.set_facecolor("#ffffff")

    plt.plot(
        years,
        salaries,
        color="#7562d8",
        linewidth=3,
        marker="o",
        markersize=7,
        markerfacecolor="white",
        markeredgewidth=2,
        markeredgecolor="#7562d8"
    )

    plt.fill_between(
        years,
        salaries,
        color="#a99af0",
        alpha=0.18
    )

    plt.title(
        "Salary Growth Overview",
        fontsize=17,
        fontweight="bold",
        color="#252544",
        pad=20
    )

    plt.xlabel("Years of Experience", fontsize=11, color="#555570")
    plt.ylabel("Estimated Annual Salary (₹)", fontsize=11, color="#555570")
    plt.xticks(years)
    plt.grid(axis="y", linestyle="--", alpha=0.2)

    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color("#dddded")

    plt.tight_layout()

    plt.savefig(
        "static/salary_trend.png",
        dpi=180,
        bbox_inches="tight",
        facecolor="white"
    )

    plt.close()

    return render_template(
        "index.html",
        prediction=salary,
        experience=experience,
        history=history,
        graph="salary_trend.png"
    )

if __name__ == "__main__":
    app.run(debug=True)
