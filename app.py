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

    plt.figure(figsize=(7, 4))
    plt.plot(years, salaries, marker="o")
    plt.xlabel("Years of Experience")
    plt.ylabel("Predicted Salary (₹)")
    plt.title("Salary Trend")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("static/salary_trend.png")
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