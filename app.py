from flask import Flask, render_template, request
import re

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    password = ""
    result = []
    strength = ""

    if request.method == "POST":
        password = request.form["password"]
        score = 0

        # Check length
        if len(password) >= 8:
            result.append("✓ At least 8 characters")
            score += 1
        else:
            result.append("✗ Password should be at least 8 characters long")

        # Check uppercase
        if re.search(r"[A-Z]", password):
            result.append("✓ Contains uppercase letter")
            score += 1
        else:
            result.append("✗ Add at least one uppercase letter")

        # Check lowercase
        if re.search(r"[a-z]", password):
            result.append("✓ Contains lowercase letter")
            score += 1
        else:
            result.append("✗ Add at least one lowercase letter")

        # Check number
        if re.search(r"\d", password):
            result.append("✓ Contains number")
            score += 1
        else:
            result.append("✗ Add at least one number")

        # Check special character
        if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            result.append("✓ Contains special character")
            score += 1
        else:
            result.append("✗ Add at least one special character")

        # Password strength
        if score == 5:
            strength = "Your password is Very Strong 💪"
        elif score == 4:
            strength = "Your password is Strong 🟩"
        elif score == 3:
            strength = "Your password is Medium 🟨"
        else:
            strength = "Your password is Weak 🟥"

    return render_template("index.html", password=password, result=result, strength=strength)

if __name__ == "__main__":
    app.run(debug=True)