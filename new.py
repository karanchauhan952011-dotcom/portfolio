from flask import Flask, render_template, request, redirect, url_for, flash

# 🔴 TEMPORARY DATABASE DISABLED FOR DEPLOY
# (We will connect cloud DB later)

def insert(name, email, message):
    # For now just simulate success
    print("New message:", name, email, message)
    return "The message was successfully send"


app = Flask(__name__)
app.secret_key = "secret123"


@app.route("/", methods=["POST", "GET"])
def home():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")

        if not name or not email or not message:
            flash("All fields are required", "error")
            return redirect(url_for("home"))

        result = insert(name, email, message)

        if "successfully" in result:
            flash(result, "success")
        else:
            flash(result, "error")

    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/project")
def project():
    return render_template("project.html")


# ✅ Important for Render / Gunicorn
if __name__ == "__main__":
    import os
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))