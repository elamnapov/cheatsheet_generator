# Automated 50-Topic Cheatsheet Generator

## 🎯 What It Does

Automatically generates comprehensive interview cheatsheets by:

1. **Getting 50 key topics** from the LLM for your subject
2. **Expanding each topic** with formulas, derivations, concepts
3. **Building HTML progressively** - one topic at a time
4. **Saving after each topic** - safe to quit anytime!

Perfect for quantitative finance interviews at hedge funds, tech companies, and banks!

---

## 🚀 Quick Start

### 1. Install
```powershell
pip install mistralai anthropic groq
```

### 2. Set API Key
```powershell
$env:MISTRAL_API_KEY="your-key"
```
Get FREE key at: https://console.mistral.ai/

### 3. Run
```powershell
python auto_generator.py
```

### 4. Enter Subject
```
📚 Enter subject: Time Series Analysis
```

### 5. Wait (30-60 minutes)
The agent will:
- Get 50 topics
- Generate detailed content for each
- Save after each topic
- Show progress in console

---

## 💡 Example Run

```powershell
PS> python auto_generator.py

🚀 Automated 50-Topic Cheatsheet Generator

✓ Mistral AI initialized (FREE!)

📚 Enter subject: Stochastic Calculus

🔍 Getting 50 topics for: Stochastic Calculus
✓ Got response from MISTRAL
✓ Extracted 50 topics

📋 Got 50 topics:
   1. Probability Spaces and Random Variables
   2. Brownian Motion Properties
   3. Itô's Lemma - Basic Form
   ... and 47 more

⚠️  This will generate 50 topics (may take 30-60 minutes)
Continue? (yes/no): yes

🚀 Starting generation...

======================================================================
📝 Topic 1/50: Probability Spaces and Random Variables
======================================================================
⏳ Generating content...
✓ Generated content from MISTRAL
✓ Saved: stochastic_calculus_cheatsheet.html
✅ Completed 1/50 topics

======================================================================
📝 Topic 2/50: Brownian Motion Properties
======================================================================
⏳ Generating content...
✓ Generated content from MISTRAL
✓ Saved: stochastic_calculus_cheatsheet.html
✅ Completed 2/50 topics

[... continues for all 50 topics ...]

🎉 COMPLETE!
✓ Generated all 50 topics
📁 Saved to: cheatsheets/stochastic_calculus_cheatsheet.html
```

---

## 📊 Features

### Automatic Topic Generation
- Asks LLM for 50 key topics
- Tailored for quant interviews
- Covers formulas, derivations, concepts

### Progressive Building
- Generates one topic at a time
- Shows progress in console: `📝 Topic 15/50: ...`
- Saves after each topic

### Safe to Interrupt
- Press `Ctrl+C` to stop anytime
- All completed topics are saved
- Resume later or keep partial cheatsheet

### Beautiful HTML Output
- Two-column layout (responsive)
- Color-coded boxes:
  - Blue: Definitions
  - Yellow: Theorems
  - Green: Examples
  - Orange: Notes
- MathJax for perfect math rendering
- Progress bar at top
- Print-friendly

### Triple API Fallback
- Tries Mistral (FREE) first
- Falls back to Claude if needed
- Falls back to Groq if both fail
- Never stops working!

---

## 📁 Output Structure

After running, you get:

```
cheatsheets/
├── stochastic_calculus_cheatsheet.html           # Latest version
├── stochastic_calculus_cheatsheet_20241209_143000.html  # Timestamped backup
├── stochastic_calculus_cheatsheet_20241209_143500.html  # Another backup
└── ...
```

Each file contains all completed topics at that point.

---

## 🎓 What Gets Generated

For each of the 50 topics:

### 1. Key Concepts
Clear definitions and explanations

### 2. Important Formulas
LaTeX notation with proper formatting

### 3. Derivations
Step-by-step mathematical derivations

### 4. Practical Applications
Real-world usage and examples

### 5. Common Pitfalls
Important notes and warnings

---

## ⏱️ Time Estimates

| Topics | Time | API Calls |
|--------|------|-----------|
| 10 topics | 6-12 min | ~10 |
| 25 topics | 15-30 min | ~25 |
| 50 topics | 30-60 min | ~50 |

Depends on:
- API speed (Mistral is fast!)
- Response length
- Rate limits

---

## 💰 Cost Estimates

### With Mistral (FREE!)
- **All 50 topics**: FREE
- Mistral's free tier is generous

### If Hits Limits
- Falls back to Claude (Pro plan)
- Then Groq (FREE)
- Total: $0-2 for 50 topics

---

## 🎯 Subject Examples

Perfect for:
- **Stochastic Calculus**
- **Time Series Analysis**
- **Option Pricing Models**
- **Risk Management**
- **Machine Learning in Finance**
- **Portfolio Theory**
- **Econometrics**
- **Numerical Methods**
- **Statistical Arbitrage**
- **Fixed Income**

Any quantitative finance topic!

---

## 🛠️ Customization

### Default Target
```
quantitative researcher interview at top hedge funds, 
AI tech companies and investment banks
```

### Custom Target
When prompted, enter your own:
```
💼 Target roles: data scientist at quantitative trading firms
```

---

## ⏸️ Interrupting and Resuming

### To Stop
Press `Ctrl+C` during generation

### What Happens
```
⏸️  Interrupted by user
✓ Saved 23/50 topics
📁 File: cheatsheets/stochastic_calculus_cheatsheet.html
```

All completed topics are saved!

### Resume?
Unfortunately, cannot resume automatically.
But you have a partial cheatsheet with 23 topics!

---

## 🆘 Troubleshooting

### "No module named 'mistralai'"
```powershell
pip install mistralai anthropic groq
```

### "At least one API key required"
```powershell
$env:MISTRAL_API_KEY="your-key"
```
Get FREE key: https://console.mistral.ai/

### Takes too long?
- Normal! 50 topics takes 30-60 minutes
- Can interrupt and keep partial result
- Or ask for fewer topics (modify code)

### API errors?
- Agent automatically tries fallback APIs
- With 3 APIs, very reliable

### "Extracted fewer than 40 topics"
LLM didn't return full list. Try again or check response.

---

## 📖 Example Subjects

### Quantitative Finance
```
📚 Enter subject: Stochastic Calculus
📚 Enter subject: Fixed Income Derivatives
📚 Enter subject: Risk Management
```

### Machine Learning
```
📚 Enter subject: Machine Learning in Trading
📚 Enter subject: Deep Learning for Time Series
```

### Statistics
```
📚 Enter subject: Statistical Arbitrage
📚 Enter subject: Econometric Methods
```

---

## 💡 Pro Tips

### 1. Be Specific with Subject
**Good**: "Stochastic Calculus for Finance"
**Better**: "Stochastic Calculus"
**Best**: "Time Series Analysis in Algorithmic Trading"

### 2. Let It Run
Best to let it complete all 50 topics uninterrupted.

### 3. Check Progress
Console shows: `📝 Topic 23/50: ...`

### 4. Use Backups
Timestamped files let you see progress over time.

### 5. Multiple Subjects
Run multiple times for different subjects!

---

## 🎨 HTML Styling

The generated cheatsheet has:

### Two-Column Layout
Desktop: 2 columns side-by-side
Mobile: 1 column (responsive)

### Color Coding
- **Blue boxes**: Definitions
- **Yellow boxes**: Theorems
- **Green boxes**: Examples
- **Orange boxes**: Notes

### Progress Bar
Shows completion: `Progress: 35/50 topics (70%)`

### Clean Typography
Professional fonts, good spacing, readable

---

## 🔧 Advanced Usage

### Modify Number of Topics
Edit `auto_generator.py`:
```python
# Line ~150
topics = []
# Change from 50 to your number
return topics[:30]  # Get 30 instead of 50
```

### Change HTML Styling
Edit `create_html_template()` method to customize CSS.

### Add More Sections
Modify `expand_topic()` prompt to include more content.

---

## ✅ Advantages

### vs Manual Creation
- ✅ 100x faster (50 topics in 1 hour vs 50 hours)
- ✅ Comprehensive coverage
- ✅ Consistent quality
- ✅ Professional formatting

### vs Simple Prompt
- ✅ Structured (50 organized topics)
- ✅ Progressive (doesn't timeout)
- ✅ Safe (saves after each topic)
- ✅ Complete (covers everything)

### vs Other Tools
- ✅ Fully automated
- ✅ Interview-focused
- ✅ Beautiful HTML output
- ✅ Triple API fallback

---

## 🎉 Perfect For

✅ **Interview Prep** - Comprehensive coverage  
✅ **Quick Reference** - All key topics in one place  
✅ **Study Guide** - Organized and detailed  
✅ **Team Sharing** - Professional HTML output  

---

## 🚀 Get Started Now!

```powershell
# 1. Install
pip install mistralai anthropic groq

# 2. Set key (FREE!)
$env:MISTRAL_API_KEY="your-mistral-key"

# 3. Run
python auto_generator.py

# 4. Enter subject
📚 Enter subject: Stochastic Calculus

# 5. Wait 30-60 min
# 6. Get comprehensive 50-topic cheatsheet!
```

**Perfect for acing quantitative finance interviews!** 🎯

---

## 📞 Quick Reference

| Action | Command |
|--------|---------|
| Install | `pip install mistralai anthropic groq` |
| Get Mistral key | https://console.mistral.ai/ |
| Run | `python auto_generator.py` |
| Stop | `Ctrl+C` |
| Resume | Can't resume (but progress saved) |
| Output | `cheatsheets/*.html` |

---

**Generate comprehensive interview cheatsheets automatically!** 🚀
