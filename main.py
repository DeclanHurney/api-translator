import pandas
from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/api/v1/<word>")
def api_definition(word):
    # hardcoded solution
    # definition = word.upper()

    # solution from dataset
    filename = "dictionary.csv"
    df = pd.read_csv(filename)
    definition = df.loc[df['word'] == word]['definition'].squeeze()
    definition_dictionary = {"definition": definition, "word": word}
    return definition_dictionary

if __name__ == "__main__":
    app.run(debug=True, port=5002)