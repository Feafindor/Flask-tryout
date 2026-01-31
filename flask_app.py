'''1. installeer venv
2. installeer flask
3. installeer dotenv
'''

from flask import Flask, render_template
app = Flask(__name__)  
@app.route('/')
def home():
    return "<p>Welkom bij de ijssalon van Ellie</p>"

if __name__ == '__main__':
    app.run(debug=True)