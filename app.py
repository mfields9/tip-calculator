from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        try:
            bill_amount = float(request.form["bill_amount"])
            tip_percent = float(request.form["tip_percent"])
            people = int(request.form["people"])

            if bill_amount <= 0:
                raise ValueError("The bill amount must be greater than zero.")
            if tip_percent < 0:
                raise ValueError("The tip percentage cannot be negative.")
            if people < 1 or people > 4:
                raise ValueError("The number of people must be between 1 and 4.")

            tip_amount = bill_amount * (tip_percent / 100)
            total_amount = bill_amount + tip_amount

            result = {
                "bill_amount": bill_amount,
                "tip_amount": tip_amount,
                "total_amount": total_amount,
                "per_person": total_amount / people,
                "people": people,
                "tip_percent": tip_percent,
            }
        except (ValueError, TypeError):
            error = "Please enter valid numbers for all fields."

    return render_template("index.html", result=result, error=error)


@app.route("/how-it-works")
def how_it_works():
    return render_template("how_it_works.html")


@app.route("/about")
def about():
    return render_template("about.html")


if __name__ == "__main__":
    app.run(debug=True)
