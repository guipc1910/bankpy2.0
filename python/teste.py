from flask import Flask

app = Flask(__name__)

@app.route("/")
def homepage():
    return 'meu primeiro site em flask'

if __name__ == "__main__":
    app.run()