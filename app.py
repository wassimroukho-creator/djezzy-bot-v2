import requests
from flask import Flask, request

app = Flask(__name__)

# التوكن تاع صفحتك في فيسبوك
PAGE_TOKEN = "EAAM2W0FQZBBwBQgZCz3CwzwzQwU7LXLy6oY7MENhtVvSUeJ6i4aBdBX1jZAOz8jL7OmGSAZBngyY44kdYpX7yGZA9mCbz7PVLzZA7L7ICQpYBkX2kuDeEZBFzUQL9zZByd8gkOxPEZAi3hTbiFhTEF2ABqY11iiO0VFKAy6otvyqmvnLI0r1Upj9Wz5KHfgxJMATlT6wlBrQ7WwgZBKxMogdfJVXMwu3Drs7woAwZDZD"

# الهيدرز باش جيزي تحسبنا تيليفون أندرويد
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Linux; Android 10; SM-G981B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.162 Mobile Safari/537.36',
    'Content-Type': 'application/json',
    'Language': 'ar'
}

def get_user_name(user_id):
    """جلب اسم المستخدم من فيسبوك"""
    try:
        url = f"https://graph.facebook.com/{user_id}?fields=first_name&access_token={PAGE_TOKEN}"
        res = requests.get(url).json()
        return res.get('first_name', 'خويا')
    except:
        return "خويا"

@app.route('/webhook', methods=['GET'])
def verify():
    if request.args.get("hub.verify_token") == "wassim_bot_2026":
        return request.args.get("hub.challenge")
    return "Forbidden", 403

@app.route('/webhook', methods=['POST'])
def handle():
    data = request.json
    try:
        if 'entry' in data and 'messaging' in data['entry'][0]:
            entry = data['entry'][0]['messaging'][0]
            sender_id = entry['sender']['id']
            msg = entry['message'].get('text', '').strip()
            
            user_name = get_user_name(sender_id)

            if msg.startswith('07') and len(msg) == 10:
                send_fb_msg(sender_id, f"⏳ راني نطلبلك في الكود من جيزي يا {user_name}، استنى شوية...")
                try:
                    url = "https://api.djezzy.dz/api/v2/login/otp"
                    res = requests.post(url, json={"msisdn": msg}, headers=HEADERS, timeout=30)
                    if res.status_code in [200, 201]:
                        send_fb_msg(sender_id, "✅ جيزي بعتتلك الكود في SMS! ابعثو هنا ضرك.")
                    else:
                        send_fb_msg(sender_id, "⚠️ جيزي رفضت الطلب، عاود جرب بعد قليل.")
                except:
                    send_fb_msg(sender_id, "❌ كاين ضغط على السيرفر، عاود جرب بعد ثواني.")

            elif len(msg) == 6 and msg.isdigit():
                send_fb_msg(sender_id, f"اصبر {user_name} شوية وتوصلك 2 جيغا ☺️")
                try:
                    url = "https://api.djezzy.dz/api/v2/walk-and-win/claim"
                    res = requests.post(url, json={"otp": msg, "steps": 10000}, headers=HEADERS, timeout=30)
                    if res.status_code == 200:
                        send_fb_msg(sender_id, f"✅ مبروك يا {user_name}! الهدية تكتيفات بنجاح.")
                    else:
                        send_fb_msg(sender_id, "❌ الكود غلط أو انتهت صلاحيته.")
                except:
                    send_fb_msg(sender_id, "❌ فشلت العملية، عاود اطلب كود جديد.")
            else:
                send_fb_msg(sender_id, f"مرحبا بيك {user_name}! ارسل رقمك الخاص بـ جيزي! 🙂")
    except:
        pass
    return "OK", 200

def send_fb_msg(recipient_id, text):
    url = f"https://graph.facebook.com/v14.0/me/messages?access_token={PAGE_TOKEN}"
    requests.post(url, json={"recipient": {"id": recipient_id}, "message": {"text": text}})
