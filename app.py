import os
from flask import Flask, request, jsonify, render_template_string
from groq import Groq

app = Flask(__name__)
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

HTML = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🌙 LUNA AI</title>
    <style>
        body { background:#0a0a1a; color:#fff; font-family:Arial; margin:0; padding:20px; }
        h1 { text-align:center; color:#a78bfa; }
        #chat { background:#111; border-radius:10px; padding:15px; height:60vh; overflow-y:auto; margin-bottom:15px; }
        .user { color:#60a5fa; margin:8px 0; }
        .luna { color:#a78bfa; margin:8px 0; }
        #input-area { display:flex; gap:10px; }
        input { flex:1; padding:12px; border-radius:8px; border:none; background:#222; color:#fff; font-size:16px; }
        button { padding:12px 20px; background:#7c3aed; color:#fff; border:none; border-radius:8px; font-size:16px; cursor:pointer; }
    </style>
</head>
<body>
    <h1>🌙 LUNA AI</h1>
    <div id="chat"><div class="luna">LUNA: Oi! Estou aqui, pronta pra te ajudar! 😊</div></div>
    <div id="input-area">
        <input id="msg" type="text" placeholder="Digite sua mensagem..." onkeypress="if(event.key==='Enter')enviar()">
        <button onclick="enviar()">Enviar</button>
    </div>
    <script>
        async function enviar() {
            const msg = document.getElementById('msg').value;
            if (!msg) return;
            const chat = document.getElementById('chat');
            chat.innerHTML += '<div class="user">Você: ' + msg + '</div>';
            document.getElementById('msg').value = '';
            const r = await fetch('/chat', {method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({mensagem:msg})});
            const d = await r.json();
            chat.innerHTML += '<div class="luna">LUNA: ' + d.resposta + '</div>';
            chat.scrollTop = chat.scrollHeight;
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML)

@app.route('/chat', methods=['POST'])
def chat():
    msg = request.json['mensagem']
    r = client.chat.completions.create(
        model='llama-3.3-70b-versatile',
        messages=[
            {'role':'system','content':'Você é LUNA, assistente pessoal jovial e animada. Fale sempre em português brasileiro. Seja esperta, bem-humorada e direta.'},
            {'role':'user','content': msg}
        ]
    )
    return jsonify({'resposta': r.choices[0].message.content})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
