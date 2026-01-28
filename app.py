import os
from flask import Flask, request
import requests

app = Flask(__name__)

# التوكن الجديدة تاعك
PAGE_ACCESS_TOKEN = "EAAM2W0FQZBBwBQry0S0MMFw63b8nODQQZBQ98zJRm50xmcesI7vZCGtyFqZBHOSyOw961QQVNf9IsUVfng21HaX3ZCtZCd9UgXA5zAZAIkSgVDwFZCj8RySvNEthiOFmbVGOxvv3n5Ugupre512ZBwEx1o1njeIeb0gNheEk9YGNUM9kZCtktROCbo4OAXPXI7NpPubkZCfAHKjAx9ZBtIbXXMIwmptmA23FZAfn3"
# كلمة السر للربط
VERIFY_TOKEN = "wassim_bot_2026"

@app.route('/webhook', methods=['GET'])
def verify():
    token_sent = request.args.get("hub.verify_token")
    if token_sent == VERIFY_TOKEN:
        return request.args.get("hub.challenge"), 200
    return "Verification token mismatch", 403

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    if data["object"] == "page":
        for entry in data["entry"]:
            for messaging_event in entry["messaging"]:
                if messaging_event.get("message"):
                    sender_id = messaging_event["sender"]["id"]
                    message_text = messaging_event["message"].get("text", "")
                    
                    # هنا يبدأ السحر: التحقق من الرقم
                    if message_text.startswith("07") and len(message_text) == 10:
                        reply = f"✅ راني استلمت رقم جيزي: {message_text}\n⏳ جاري استخراج البيانات، اصبر شوية يا بطل..."
                        # هنا مستقبلاً تحط كود الـ API تاع جيزي باش تجيب النقاط
                    elif message_text.lower() in ["hi", "سلام", "مرحبا"]:
                        reply = "أهلاً بك وسيم! ابعث رقم جيزي (07xxxxxxxx) باش نطلعلك النقاط."
                    else:
                        reply = "ابعث رقم جيزي صحيح يبدأ بـ 07 وفيه 10 أرقام."
                    
                    send_message(sender_id, reply)
    return "ok", 200

def send_message(recipient_id, message_text):
    url = f"https://graph.facebook.com/v12.0/me/messages?access_token={PAGE_ACCESS_TOKEN}"
    payload = {
        "recipient": {"id": recipient_id},
        "message": {"text": message_text}
    }
    requests.post(url, json=payload)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))
