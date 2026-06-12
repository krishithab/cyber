# 📱 How to Connect Your Phone to Your Laptop

This guide explains how to send real SMS/Notification data from your phone to your AI Phishing Detector.

## 1. Laptop Setup (The Receiver)

You need to run **3 Terminals** on your laptop.

### Terminal A: The AI Brain
```bash
cd aiModel
python app.py
```
*Status: Listening on port 5000*

### Terminal B: The Gateway
```bash
npm start
```
*Status: Listening on port 3000*

### Terminal C: The Tunnel (Ngrok)
```bash
ngrok http 3000
```
*Status: Online. Look for the URL that looks like `https://xxxx-xx-xx.ngrok-free.app`*

---

## 2. Phone Setup (The Sender)

You need an app that can send HTTP requests when you get a notification. We recommend **MacroDroid** (easy) or **Tasker** (advanced).

### Option A: Using MacroDroid (Recommended)
1.  **Install MacroDroid** from the Play Store.
2.  **Add Macro** -> Name it "Phishing Detector".
3.  **Trigger**: 
    *   Select `Notification Received`.
    *   Select your messaging apps (SMS, WhatsApp, Telegram).
    *   Text Content: `Any`.
4.  **Actions**:
    *   Select `HTTP Request`.
    *   **Method**: `POST`
    *   **URL**: Paste your Ngrok URL + `/notify`
        *   **Your Live URL**: `https://2adf-2409-40f0-38-243a-9926-f673-4ebd-dae.ngrok-free.app/notify`
        ```json
        {
          "app": "[app_name]",
          "title": "[notification_title]",
          "body": "[notification_text]",
          "time": "now"
        }
        ```
        **important**: Do not just type `[notification_text]`. You must tap the **...** (3 dots) or **Magic Text** button in MacroDroid and select **Notification Text** from the list. It should look like a blue/green chip in the text box.
    *   **Content Type**: `application/json`
5.  **Save Macro**.

## 4. Troubleshooting
### "Config Error" in Dashboard
If you see **AI Verdict: [Config Error]**, it means MacroDroid is sending the **literal words** `[notification_text]` instead of the actual message content.

**Fix:**
1.  Open MacroDroid -> Edit Macro -> HTTP Request.
2.  Delete `[notification_text]` from the Body.
3.  Tap the **...** button next to the field.
4.  Select **Notification Text** from the list (it will appear as a colored tag).
5.  Save and test again.

---

## 3. Testing It
1.  Keep your Dashboard open on your laptop (`http://localhost:5000`).
2.  Ask a friend to send you a WhatsApp message saying:
    > "URGENT: Your account is locked. Click here http://scam-link.com"
3.  Watch your Dashboard. The message should appear instantly in the **Live Inspection Feed**!

## 5. Testing from Terminal (Advanced)
If you want to test without a phone, run this in **PowerShell**:

### Phishing Test Command
```powershell
Invoke-RestMethod -Uri "http://localhost:3000/notify" -Method Post -ContentType "application/json" -Body '{"app": "WhatsApp", "title": "Suspicious", "body": "URGENT: Your account is suspended. Click here http://bit.ly/fake to verify.", "time": "now"}'
```

### Safe Test Command
```powershell
Invoke-RestMethod -Uri "http://localhost:3000/notify" -Method Post -ContentType "application/json" -Body '{"app": "SMS", "title": "Mom", "body": "Hey, are we still on for dinner properly?", "time": "now"}'
```

**Customizing It:**
- Change `"app"` to whatever you want (e.g., "Instagram").
- Change `"body"` to the text you want to test.
