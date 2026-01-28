from flask import Flask, request
import requests

app = Flask(__name__)

# التوكن الجديدة تاعك
PAGE_ACCESS_TOKEN = "EAAM2W0FQZBBwBQry0S0MMFw63b8nODQQZBQ98zJRm50xmcesI7vZCGtyFqZBHOSyOw961QQVNf9IsUVfng21HaX3ZCtZCd9UgXA5zAZAIkSgVDwFZCj8RySvNEthiOFmbVGOxvv3n5Ugupre512ZBwEx1o1njeIeb0gNheEk9YGNUM9kZCtktROCbo4OAXPXI7NpPubkZCfAHKjAx9ZBtIbXXMIwmptmA23FZAfn3"
# كلمة السر للربط (حطها في فيسبوك)
VERIFY_TOKEN = "wasim_djezzy_token"

@app.route('/webhook', methods=['GET'])
def verify():
    # التحقق من الـ Webhook عند الربط لأول مرة
    if request.args.get("hub.mode") == "subscribe" and request.args.get("hub.challenge"):
        if not request.args.get("hub.verify_token") == VERIFY_TOKEN:
            return "Verification token mismatch", 403
        return request.args.get("hub.challenge"), 200
    return "Hello world", 200

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    if data["object"] == "page":
        for entry in data["entry"]:
            for messaging_event in entry["messaging"]:
                if messaging_event.get("message"):
                    sender_id = messaging_event["sender"]["id"]
                    message_text = messaging_event["message"].get("text")
                    
                    # الرد التلقائي
                    if message_text:
                        send_message(sender_id, f"يا وسيم، البوت بـ Python راهو خدام! استلمت: {message_text}")
    return "ok", 200

def send_message(recipient_id, message_text):
    params = {"access_token": PAGE_ACCESS_TOKEN}
    headers = {"Content-Type": "application/json"}
    data = {
        "recipient": {"id": recipient_id},
        "message": {"text": message_text}
    }
    r = requests.post("https://graph.facebook.com/v12.0/me/messages", params=params, headers=headers, json=data)

if __name__ == "__main__":
    app.run(port=5000)
