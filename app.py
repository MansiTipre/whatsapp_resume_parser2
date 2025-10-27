from flask import Flask, request ,render_template
from twilio.twiml.messaging_response import MessagingResponse
from parser import extract_text_from_file, parse_resume
from sheets import add_candidate
import os

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET"])
def home():
    # return "✅ WhatsApp Resume Parser is live on Render!"
#    return render_template("index.html")
     return """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Upload Resume</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f5f7fa;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
        }

        .container {
            background-color: #fff;
            padding: 30px 40px;
            border-radius: 10px;
            box-shadow: 0 8px 20px rgba(0,0,0,0.1);
            text-align: center;
            width: 350px;
        }

        h2 {
            margin-bottom: 20px;
            color: #333;
        }

        input[type="file"] {
            display: block;
            margin: 20px auto;
            padding: 10px;
            border-radius: 5px;
            border: 1px solid #ccc;
        }

        button {
            background-color: #4CAF50;
            color: white;
            padding: 12px 25px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
            transition: background-color 0.3s ease;
        }

        button:hover {
            background-color: #45a049;
        }
    </style>
</head>
<body>
    <div class="container">
        <h2>Upload Your Resume</h2>
         <form action="/upload" method="POST" enctype="multipart/form-data">
            <input type="file" name="resume" accept=".pdf,.docx" required>
            <button type="submit">Upload Resume</button>
        </form>
    </div>
</body>
</html>"""

@app.route("/upload", methods=["POST"])
def upload_resume():
    file = request.files['resume']
    file_path = os.path.join(UPLOAD_FOLDER, file.filename)
    file.save(file_path)

    text = extract_text_from_file(file_path)
    candidate = parse_resume(text)
    add_candidate(candidate["name"], candidate["email"], candidate["phone"])
    return f"✅ Resume of {candidate['name']} processed and saved!"

# # 🟢 NEW ENDPOINT FOR WHATSAPP
# @app.route("/whatsapp", methods=["POST"])
# def whatsapp_reply():
#     msg = request.form.get('Body')
#     sender = request.form.get('From')

#     print(f"📩 Message from {sender}: {msg}")

#     resp = MessagingResponse()

#     if 'resume' in msg.lower():
#         resp.message("📄 Please upload your resume as a document here.")
#     else:
#         resp.message("👋 Hi! Send your resume (PDF/DOCX) to extract details.")

#     return str(resp)

# if __name__ == "__main__":
#     app.run(port=5000, debug=True)


# import requests
# from flask import Flask, request
# from parser import extract_text_from_file, parse_resume
# from sheets import add_candidate
# import os

# app = Flask(__name__)
# UPLOAD_FOLDER = "uploads"
# os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/whatsapp", methods=["POST"])
def whatsapp_webhook():
    # Check if Twilio sent media
    num_media = int(request.form.get("NumMedia", 0))
    
    if num_media > 0:
        media_url = request.form.get("MediaUrl0")
        media_type = request.form.get("MediaContentType0")
        filename = f"uploads/resume.{media_type.split('/')[-1]}"
        
        # Download file from Twilio
        r = requests.get(media_url)
        with open(filename, "wb") as f:
            f.write(r.content)
        
        # Extract text and parse
        text = extract_text_from_file(filename)
        candidate = parse_resume(text)
        
        # Add to Google Sheet
        add_candidate(candidate["name"], candidate["email"], candidate["phone"])
        
        return f"✅ Resume of {candidate['name']} processed!"
    
    return "No file received", 400

# if __name__ == "__main__":
#     app.run(port=5000, debug=True)