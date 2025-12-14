# Test Explanation Lock RIGHT NOW

## Your Metro is running on port 8082 now (not 8081)

The cache has been cleared and code rebuilt.

## Step 1: Make sure backend is running

Open a **NEW terminal/PowerShell** and run:

```powershell
cd "M:\Program all\QuizCraft SDP\backend"
npm run dev
```

You should see:
```
🚀 QuizCraft Server running on port 5000
📝 Environment: development
🗄️  Database: Connected to MongoDB
```

## Step 2: In your app (already connected to Metro on port 8082)

1. **Completely kill the app** from recent apps
2. **Open it fresh** - it will reconnect to Metro on port 8082
3. **Login** if needed

## Step 3: Create a BRAND NEW quiz

Don't retest old quizzes! They don't have the timing data.

1. Go to **Upload** screen
2. Tab: **Text Input**
3. Paste this:

```
পৃথিবীর উপরিভাগ জন্যানো শেলাকে কী বলা হয়? শিলামণ্ডল বা লিথোস্ফিয়ার এবং তাদের সেবা দেশ রয়েছে।
বাহ্যমণ্ডলীর ভেতা বা তথ্য সকল লিথোস্ফিয়ারের নির্ভরে তাদের সেবা কের।
```

4. Settings:
   - **Time Limit: 3 minutes**
   - **Number of Questions: 10**
   - **Difficulty: medium**

5. Tap **Generate Quiz** (with sparkles icon)

## Step 4: Take quiz FAST

1. Answer all 10 questions quickly (aim for ~30 seconds total)
2. Tap **Submit Quiz**

## Step 5: CHECK THE METRO CONSOLE

**AS SOON AS** the results screen appears, switch to your PowerShell/terminal running Metro and look for these EXACT log lines:

```
[QuizResult] API response received: { hasHistory: ..., hasQuiz: ..., timeLimit: ..., timeTaken: ... }
[QuizResult] timing raw: { ... }
[QuizResult] timing computed: { ... }
```

### If you SEE those logs:

✅ Copy and paste them here
✅ Take screenshot of the button

### If you DON'T see those logs:

The code still hasn't loaded. Then:

1. In the app, press **"r"** in the Metro terminal to force reload
2. Or shake your phone and tap "Reload"
3. Go through the quiz again

## Step 6: Expected result

**Button should say:** `Explanations available in 2m 30s` (or similar countdown)

**When you tap it:** Alert pops up saying "Explanations Locked"

**Question Review section:** Should NOT be visible

**After ~2.5 minutes:** Countdown hits 0, explanations appear automatically

---

## If it STILL doesn't work after all this

Then we have a fundamental loading issue. Please:

1. Screenshot your Metro terminal showing the bundle completed
2. Screenshot the results screen with button visible
3. Copy the **exact text from Metro console** from when you opened results screen
