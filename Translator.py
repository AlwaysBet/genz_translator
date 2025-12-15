from flask import Flask, render_template, request

app = Flask(__name__)

# Your emoji map
emoji_map = {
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
    translated_words = [emoji_map.get(word, word) for word in words]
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
    app.run(debug=True)
