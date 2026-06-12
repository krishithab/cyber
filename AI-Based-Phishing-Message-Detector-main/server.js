import express from "express";
import axios from "axios";

const app = express();
app.use(express.json());

app.post("/notify", async (req, res) => {
  const { app: appName, title, body, time } = req.body;

  // 🚫 Hard filters for system noise
  const blockedPhrases = [
    "doing work in the background",
    "checking for messages",
    "sync",
    "service",
    "running"
  ];

  if (
    !body ||
    blockedPhrases.some(p =>
      body.toLowerCase().includes(p)
    )
  ) {
    console.log("⛔ System notification blocked:", body);
    return res.json({ status: "ignored" });
  }

  console.log("✅ Message received:", {
    app: appName,
    title,
    body,
    time
  });

  // 🤖 Forward to AI Model for Analysis
  try {
    // Only forward if there is body text to analyze
    if (body) {
      console.log("🤖 Forwarding to AI model...");
      // Use 127.0.0.1 to avoid IPv6 lookup issues with localhost
      const aiResponse = await axios.post("http://127.0.0.1:5000/predict", {
        text: body,
        app_name: appName
      });

      const { label, confidence } = aiResponse.data;
      console.log(`🧠 AI Verdict: [${label}] with ${confidence}% confidence`);

      // You could also emit a WebSocket event here for real-time frontend updates
      // without refreshing, but for now the user will refresh the dashboard.
    }
  } catch (err) {
    console.error("❌ AI Service Error:", err.message);
    // We don't fail the written request just because AI failed
  }

  res.json({ status: "accepted" });
});


app.listen(3000, () => {
  console.log("Server running on port 3000");
  console.log("Waiting for notifications...");
});
