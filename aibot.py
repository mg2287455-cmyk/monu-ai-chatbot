from flask import Flask, render_template_string, request
import google.generativeai as genai

app = Flask(__name__)

# Apni Gemini API Key yaha paste karo
genai.configure(api_key="AQ.Ab8RN6JDgsc1cgmHWtoOWC2Oa84i1U85xJwXLTHd84zcwt8Zmg")

model = genai.GenerativeModel("gemini-2.5-flash")

html = """
<!DOCTYPE html>
<html>
<head>
    <title>Monu AI Chatbot</title>
    <style>
        body{
            font-family:Arial,sans-serif;
            background:#f4f4f4;
            margin:0;
            padding:0;
        }

        header{
            background:#4CAF50;
            color:white;
            text-align:center;
            padding:20px;
        }

        .container{
            width:80%;
            margin:auto;
            padding:20px;
        }

        form{
            text-align:center;
        }

        input{
            width:70%;
            padding:12px;
            font-size:16px;
        }

        button{
            padding:12px 20px;
            background:#4CAF50;
            color:white;
            border:none;
            cursor:pointer;
        }

        .chat-box{
            background:white;
            padding:20px;
            margin-top:20px;
            border-radius:10px;
            box-shadow:0 0 10px rgba(0,0,0,0.1);
        }

        .user{
            color:blue;
            font-weight:bold;
        }

        .ai{
            color:green;
            font-weight:bold;
        }
    </style>
</head>
<body>

<header>
    <h1>Monu AI Chatbot 🤖</h1>
    <p>Powered by Gemini AI</p>
</header>

<div class="container">

    <form method="POST">
        <input type="text"
               name="message"
               placeholder="Ask anything..."
               required>

        <button type="submit">
            Send
        </button>
    </form>

    <div class="chat-box">

        {% if user_message %}
        <p class="user">You:</p>
        <p>{{ user_message }}</p>
        {% endif %}

        {% if reply %}
        <p class="ai">AI:</p>
        <p>{{ reply }}</p>
        {% endif %}

    </div>

</div>

</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():

    reply = ""
    user_message = ""

    if request.method == "POST":

        user_message = request.form["message"]

        try:
            response = model.generate_content(user_message)
            reply = response.text

        except Exception as e:
            reply = f"Error: {e}"

    return render_template_string(
        html,
        user_message=user_message,
        reply=reply
    )

if __name__ == "__main__":
    app.run(debug=True, port=5001)