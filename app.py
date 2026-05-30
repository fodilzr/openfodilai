from flask import Flask, render_template_string, request, jsonify
import requests
import os

app = Flask(__name__)

# واجهة المستخدم الاحترافية بتصميم مظلم متناسق وعصري
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>OPEN FODIL AI - Draxon</title>
    <style>
        *, *::before, *::after {
            box-sizing: border-box;
        }
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #0d1117;
            color: #c9d1d9;
            margin: 0;
            padding: 0;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            min-height: 100vh;
        }
        .container {
            max-width: 600px;
            width: 90%;
            background: #161b22;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
            border: 1px solid #30363d;
            text-align: center;
        }
        h1 {
            color: #58a6ff;
            margin-bottom: 5px;
            font-size: 2.2rem;
            font-weight: 700;
        }
        p.subtitle {
            color: #8b949e;
            margin-bottom: 25px;
            font-size: 0.95rem;
        }
        .input-group {
            margin-bottom: 15px;
            text-align: right;
        }
        label {
            display: block;
            margin-bottom: 5px;
            color: #8b949e;
            font-size: 0.9rem;
        }
        input[type="text"] {
            width: 100%;
            padding: 12px 16px;
            border: 1px solid #30363d;
            border-radius: 6px;
            background-color: #0d1117;
            color: #f0f6fc;
            font-size: 1rem;
            outline: none;
            transition: border-color 0.2s;
        }
        input[type="text"]:focus {
            border-color: #58a6ff;
        }
        button {
            background-color: #238636;
            color: #ffffff;
            border: none;
            padding: 12px 24px;
            font-size: 1rem;
            border-radius: 6px;
            cursor: pointer;
            font-weight: bold;
            width: 100%;
            margin-top: 10px;
            transition: background-color 0.2s;
        }
        button:hover {
            background-color: #2ea44f;
        }
        button:disabled {
            background-color: #216e39;
            color: #8b949e;
            cursor: not-allowed;
        }
        .result-box {
            margin-top: 25px;
            display: none;
            padding-top: 20px;
            border-top: 1px solid #30363d;
        }
        img {
            max-width: 100%;
            border-radius: 6px;
            border: 1px solid #30363d;
            margin-top: 10px;
        }
        .footer {
            margin-top: 25px;
            font-size: 0.8rem;
            color: #484f58;
        }
    </style>
</head>
<body>

<div class="container">
    <h1>OPEN FODIL AI</h1>
    <p class="subtitle">توليد الصور بالذكاء الاصطناعي - منصة التشغيل المباشرة للعموم</p>
    
    <form id="image-form">
        <div class="input-group">
            <label for="prompt">اكتب الوصف البرمجي للصورة:</label>
            <input type="text" id="prompt" placeholder="مثال: لوحة زيتية لمدينة مستقبلية تحت المطر..." required>
        </div>
        <button type="submit" id="submit-btn">توليد الصورة فوراً 🚀</button>
    </form>

    <div class="result-box" id="result-box">
        <label>الصورة المستلمة من الـ API:</label>
        <img id="output-image" src="" alt="Fodil AI Result">
    </div>

    <div class="footer">
        براند Draxon وتطوير Redux السحابي © 2026
    </div>
</div>

<script>
    document.getElementById('image-form').addEventListener('submit', async function(e) {
        e.preventDefault();
        const promptValue = document.getElementById('prompt').value;
        const btn = document.getElementById('submit-btn');
        const resultBox = document.getElementById('result-box');
        const outputImg = document.getElementById('output-image');

        btn.innerText = "جاري المعالجة والاتصال بالسيرفر... ⏳";
        btn.disabled = true;

        try {
            const response = await fetch('/generate', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ prompt: promptValue })
            });
            const data = await response.json();
            
            if(data.image_url) {
                outputImg.src = data.image_url;
                resultBox.style.display = "block";
            } else {
                alert("استجابة غير صالحة من الـ API الرئيسي");
            }
        } catch (error) {
            console.error(error);
            alert("خطأ في الاتصال بالسيرفر السحابي المباشر");
        } finally {
            btn.innerText = "توليد الصورة فوراً 🚀";
            btn.disabled = false;
        }
    });
</script>

</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(HTML_TEMPLATE)

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json
    prompt = data.get('prompt', '')
    
    # ربط الاستدعاء بالخادم السحابي المستقل ومعالجة النصوص المكتوبة بالكامل
    api_url = f"https://image.pollinations.ai/prompt/{prompt}"
    
    return jsonify({"image_url": api_url})

if __name__ == '__main__':
    # الحصول على المنفذ المتغير الذي تفرضه منصة الاستضافة تلقائياً
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)

