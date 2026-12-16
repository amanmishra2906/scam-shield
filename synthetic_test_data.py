import json
import random

# Define templates for scam texts based on features from utils.py
scam_templates = {
    "phishing": [
        "Your account has been suspended. Click here to reactivate: bit.ly/urgent",
        "Bank alert: Your account is blocked. Send OTP immediately to verify.",
        "PayPal: Your account is compromised. Reset password now: http://192.168.1.1/paypal",
        "Microsoft: Your Windows license is expired. Click to renew: googl3.com/renew",
        "Instagram: Verify your account or it will be deleted. Send password.",
    ],
    "giveaway scam": [
        "Congratulations! You've won an iPhone. Claim your reward now: tinyurl.com/freegift",
        "Amazon: You've won a gift card. Provide UPI ID to receive.",
    ],
    "impersonation": [
        "HR Department: Final warning. Update your credentials today or face deactivation.",
        "Facebook Admin: Help me recover my account. Send your login details.",
    ],
    "investment scam": [
        "Invest in this opportunity and double your money in a week!",
    ],
    "romance scam": [
        "I love you, send me money for my emergency.",
    ],
    "job offer scam": [
        "Congratulations on your job offer! Send your details to start.",
    ],
    "tech support scam": [
        "Your computer is infected. Call this number for support.",
    ],
    "charity scam": [
        "Donate to this cause, it's urgent!",
    ],
    "general scam": [
        "Send money now or face consequences.",
    ],
    "malicious link": [
        "Click this link for free stuff: http://malicious.com",
    ],
}

safe_templates = [
    "Hello, how are you today?",
    "Let's meet for coffee tomorrow.",
    "The weather is nice outside.",
    "I enjoyed the movie last night.",
    "Please send me the report by Friday.",
    "Thank you for your help.",
    "What's your favorite book?",
    "I need to buy groceries.",
    "The meeting is scheduled for 3 PM.",
    "Have a great day!",
]

def generate_synthetic_data(num_samples=500):
    data = []
    for _ in range(num_samples // 2):
        # Scam sample
        text = random.choice(scam_templates)
        data.append({"text": text, "label": "scam"})
        # Safe sample
        text = random.choice(safe_templates)
        data.append({"text": text, "label": "safe"})
    random.shuffle(data)
    return data

if __name__ == "__main__":
    data = generate_synthetic_data(1000)
    with open("synthetic_test_data.json", "w") as f:
        json.dump(data, f, indent=4)
    print("Synthetic test data generated and saved to synthetic_test_data.json")
