
from flask import Flask, request, render_template_string

app = Flask(__name__)

@app.route("/")
def home():
    return "<h2>Schwab OAuth Callback Server is Running</h2>"

@app.route("/callback")
def callback():
    code = request.args.get('code')
    if not code:
        return "No code found in callback!", 400
    # This is where you'd exchange the code for a token (in your bot)
    return f"<h3>Authorization code received:</h3><p>{code}</p>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
