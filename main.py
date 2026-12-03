from flask import Flask, request

app = Flask(__name__, static_folder=".", static_url_path="")

@app.get("/")
def home():
    return app.send_static_file("Gladrich.html")

@app.post("/contact")
def contact():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    message = request.form.get("message", "").strip()

    if not name or not email or not message:
        return "Please fill in your name, email, and message.", 400

    print(f"Contact form submission from {name} ({email}): {message}")
    return "Thanks! Your message was received."

if __name__ == "__main__":
    app.run(debug=True)