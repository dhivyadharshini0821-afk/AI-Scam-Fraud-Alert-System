# AI-Based Scam & Fraud Alert System

A Python desktop application that checks whether a text message, SMS or email is **Safe**, **Suspicious** or a **High Risk - Scam**.

## Features
- Classifies messages using a Multinomial Naive Bayes model with TF-IDF features
- Gives a risk score from 0 to 100%
- Shows the suspicious keywords and URLs found in the message
- Gives safety advice based on the risk level

## Risk levels
| Risk score | Result |
|---|---|
| 0 - 39% | Safe |
| 40 - 69% | Suspicious |
| 70 - 100% | High Risk - Scam |

## Tools used
Python, Tkinter, scikit-learn, re (regex), VS Code

## How to run
```
pip install -r requirements.txt
python scam_detector.py
```
Type or paste a message, then click **Analyze Message**.

## Author
Dhivyadharshini K - III B.Sc. Computer Science, PPG College of Arts and Science
