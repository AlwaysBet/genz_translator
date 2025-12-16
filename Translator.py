from flask import Flask, render_template, request
import os

app = Flask(__name__)

# Your genz map
genz_map = {
    "bet": "ok ",
    "period": "yes ",
    "slay": "awesome ",
    "diva": "main character energy ",
    "cooking": "doing well ",
    "ate": "did it perfectly ",
    "bruh": "bro ",
    "GOAT": "greatest of all time ",
    "sus": "suspicious ",
    "rizz": "charisma ",
    "cooked": "doomed ",
    "big back": "overweight ",
    "cap": "lies ",
    "slap": "is amazing ",
    "slaps": "is amazing "
}

def translate_message(message):
    message = message.lower()
    words = message.split(" ")
    translated_words = [genz_map.get(word, word) for word in words]
    return " ".join(translated_words)

# Routes
@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        user_input = request.form.get("message")
        result = translate_message(user_input)
    return render_template("index.html", result=result)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
