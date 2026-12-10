import tkinter as tk
from tkinter import messagebox
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB


# -----------------------------
# Training Data
# -----------------------------

messages = [
    "Your class starts at 10 AM",
    "Your college seminar is tomorrow",
    "Your order has been delivered",
    "Happy birthday have a great day",
    "Meeting is scheduled tomorrow",

    "Congratulations you won 50000 rupees click this link",
    "Your bank account will be blocked click immediately",
    "Send your OTP to verify your bank account",
    "You won a lottery send money to claim prize",
    "Earn 10000 per day pay registration fee",
    "Your KYC has expired click the link",
    "Urgent your account is suspended verify now",
    "Click this link to receive your free gift",
    "Pay money to get your job",
    "Your parcel is waiting pay using this link"
]

labels = [
    "Safe", "Safe", "Safe", "Safe", "Safe",
    "Scam", "Scam", "Scam", "Scam", "Scam",
    "Scam", "Scam", "Scam", "Scam", "Scam"
]


# -----------------------------
# Train Machine Learning Model
# -----------------------------

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(messages)

model = MultinomialNB()
model.fit(X, labels)


# -----------------------------
# Analyze Message
# -----------------------------
def analyze_message():

    message = message_box.get("1.0", tk.END).strip()

    if not message:
        messagebox.showwarning(
            "Warning",
            "Please enter a message!"
        )
        return

    # Convert message into numbers
    message_vector = vectorizer.transform([message])

    # Prediction
    prediction = model.predict(message_vector)[0]

    # Probability
    probabilities = model.predict_proba(message_vector)[0]
    classes = model.classes_

    scam_probability = 0

    if "Scam" in classes:
        scam_probability = (
            probabilities[list(classes).index("Scam")] * 100
        )

    # Suspicious indicators
    suspicious_words = [
        "urgent", "otp", "click", "verify",
        "blocked", "suspended", "winner",
        "won", "lottery", "prize", "pay",
        "money", "kyc", "password", "bank",
        "free gift", "registration fee"
    ]

    found_words = []
    lower_message = message.lower()

    for word in suspicious_words:
        if word in lower_message:
            found_words.append(word)

    # Detect URL
    if re.search(r"(https?://\S+|www\.\S+)", message):
        found_words.append("Suspicious URL")

    # Risk score
    risk_score = scam_probability

    if len(found_words) >= 3:
        risk_score += 15

    if risk_score > 100:
        risk_score = 100

    # Final result
    if risk_score >= 70:

        result = "   🔴 HIGH RISK - SCAM"

        advice = (
            "Do not click links.\n"
            "Do not share OTP, PIN or password.\n"
            "Verify through the official source."
        )

    elif risk_score >= 40:

        result = "   🟡 SUSPICIOUS"

        advice = (
            "Be careful before responding.\n"
            "Verify the sender and information."
        )

    else:

        result = "   🟢 SAFE"

        advice = (
            "No major suspicious indicators detected.\n"
            "Still verify important information."
        )

    # Display result
    result_label.config(text=result)

    score_label.config(
        text=f"Risk Score: {risk_score:.1f}%"
    )

    if found_words:
        reasons = "\n".join(
            "⚠ " + word for word in found_words
        )
    else:
        reasons = "No suspicious indicators detected."

    reason_label.config(
        text="Detected Indicators:\n" + reasons
    )

    advice_label.config(
        text="Safety Advice:\n" + advice
    )


# -----------------------------
# Clear
# -----------------------------
def clear_message():

    message_box.delete("1.0", tk.END)

    result_label.config(text="Result: ---")
    score_label.config(text="Risk Score: ---")
    reason_label.config(text="Detected Indicators: ---")
    advice_label.config(text="Safety Advice: ---")


# -----------------------------
# GUI
# -----------------------------
window = tk.Tk()
window.title("AI-Based Scam & Fraud Alert System")
window.geometry("700x650")
window.resizable(False, False)

title = tk.Label(
    window,
    text="AI-BASED SCAM & FRAUD ALERT SYSTEM",
    font=("Arial", 20, "bold")
)
title.pack(pady=20)

instruction = tk.Label(
    window,
    text="Enter a message to check whether it is Safe or Scam",
    font=("Arial", 12)
)
instruction.pack()

message_box = tk.Text(
    window,
    height=7,
    width=70,
    font=("Arial", 12)
)
message_box.pack(pady=15)

analyze_button = tk.Button(
    window,
    text="🔍 ANALYZE MESSAGE",
    command=analyze_message,
    font=("Arial", 12, "bold"),
    padx=20,
    pady=10
)
analyze_button.pack(pady=5)

clear_button = tk.Button(
    window,
    text="CLEAR",
    command=clear_message,
    font=("Arial", 11),
    padx=20,
    pady=5
)
clear_button.pack(pady=5)

result_label = tk.Label(
    window,
    text="Result: ---",
    font=("Arial", 16, "bold")
)
result_label.pack(pady=15)

score_label = tk.Label(
    window,
    text="Risk Score: ---",
    font=("Arial", 14)
)
score_label.pack()

reason_label = tk.Label(
    window,
    text="Detected Indicators: ---",
    font=("Arial", 11),
    justify="left"
)
reason_label.pack(pady=15)

advice_label = tk.Label(
    window,
    text="Safety Advice: ---",
    font=("Arial", 11),
    justify="left"
)
advice_label.pack(pady=10)

window.mainloop()
