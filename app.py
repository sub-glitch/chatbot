import os
from flask import Flask, request, jsonify, render_template_string
from groq import Groq

app = Flask(__name__)

PAGE = """
<!doctype html>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CSC 334 Chatbot</title>
<body style="font-family:sans-serif;max-width:600px;margin:auto;padding:16px">
<h2>My Chatbot</h2>
<div id="chat"></div>
<form id="form">
  <input id="msg" placeholder="Type a message" required style="width:75%;padding:8px">
  <button style="padding:8px">Send</button>
</form>
<script>
const history = [];
function show(who, text) {
  const p = document.createElement("p");
  p.style.whiteSpace = "pre-wrap";
  p.textContent = who + ": " + text;
  document.getElementById("chat").appendChild(p);
}
document.getElementById("form").onsubmit = async (e) => {
  e.preventDefault();
  const box = document.getElementById("msg");
  const text = box.value;
  box.value = "";
  show("You", text);
  history.push({role: "user", content: text});
  try {
    const res = await fetch("/chat", {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({history: history.slice(-10)})
    });
    if (!res.ok) throw new Error();
    const data = await res.json();
    show("Bot", data.reply);
    history.push({role: "assistant", content: data.reply});
  } catch {
    show("Bot", "Something went wrong. Try again later.");
  }
};
</script>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

@app.route("/chat", methods=["POST"])
def chat():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        return jsonify(error="Groq API key is not configured"), 500

    client = Groq(api_key=api_key)

    history = request.get_json()["history"]
    system = {"role": "system", "content": "You are a helpful, concise assistant."}

    result = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[system] + history,
    )

    return jsonify(reply=result.choices[0].message.content)

if __name__ == "__main__":
    app.run(debug=True)