from flask import Flask, render_template
import random

app = Flask(__name__)

@app.route("/")
def random_num():
    num = random.randint(1, 100)
    return render_template("random.html", num=num)

if __name__ == "__main__":
    app.run(debug=True)
