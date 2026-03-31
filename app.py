# module 10 - Flask Application
# Brianne Bonus 3/31/2026

from flask import Flask, render_template

app = Flask(__name__)

# This is your home route (Step 14)
@app.route('/')
def home():
    return render_template('index.html')

# This is your NEW about route (Step 38)
@app.route('/about')
def about_page():
    return render_template('about.html')

if __name__ == "__main__":
    app.run(debug=True, port=5002)
