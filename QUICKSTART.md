# Quick Start - Automated 50-Topic Generator

## 🎯 What It Does

Automatically creates comprehensive cheatsheets with 50 topics!

**Example**: "Give me 50 topics on Time Series Analysis for quant interviews"
→ Agent generates detailed content for all 50 topics
→ Saves beautiful HTML cheatsheet

---

## ⚡ 3-Step Setup

### Step 1: Install (30 seconds)
```powershell
pip install mistralai anthropic groq
```

### Step 2: Get FREE Key (2 minutes)
Go to: https://console.mistral.ai/
- Sign up
- Get API key

### Step 3: Set Key (10 seconds)
```powershell
$env:MISTRAL_API_KEY="your-key"
```

---

## 🚀 Run It!

```powershell
python auto_generator.py
```

**Enter your subject:**
```
📚 Enter subject: Stochastic Calculus
```

**Confirm:**
```
⚠️  This will generate 50 topics (may take 30-60 minutes)
Continue? (yes/no): yes
```

**Watch it work:**
```
📝 Topic 1/50: Probability Spaces
✅ Completed 1/50 topics

📝 Topic 2/50: Brownian Motion
✅ Completed 2/50 topics

... (continues for 50 topics) ...

🎉 COMPLETE!
📁 Saved to: cheatsheets/stochastic_calculus_cheatsheet.html
```

---

## 📖 What You Get

### Beautiful HTML Cheatsheet with:
- ✅ 50 detailed topics
- ✅ Formulas with LaTeX
- ✅ Step-by-step derivations
- ✅ Practical examples
- ✅ Two-column layout
- ✅ Color-coded sections
- ✅ Progress bar

### Perfect for:
- Quant interviews
- Study guide
- Quick reference
- Team sharing

---

## ⏱️ How Long?

| Topics | Time |
|--------|------|
| 10 | 6-12 min |
| 25 | 15-30 min |
| 50 | 30-60 min |

**Can interrupt with Ctrl+C** - progress is saved!

---

## 🎓 Example Subjects

```
Stochastic Calculus
Time Series Analysis
Option Pricing Models
Risk Management
Machine Learning in Finance
Portfolio Theory
Fixed Income Derivatives
Statistical Arbitrage
```

Any quantitative finance topic!

---

## 💡 Pro Tips

1. **Be specific**: "Stochastic Calculus" not just "Math"
2. **Let it run**: Best results with all 50 topics
3. **Check console**: Shows progress `📝 Topic 23/50`
4. **Can interrupt**: Ctrl+C saves what's done
5. **Multiple runs**: Create cheatsheets for different subjects!

---

## 🆘 Problems?

**"No module named..."**
```powershell
pip install mistralai anthropic groq
```

**"API key required"**
```powershell
$env:MISTRAL_API_KEY="your-key"
```

**Takes forever?**
- Normal! 50 topics = 30-60 minutes
- Can stop with Ctrl+C

---

## ✅ That's It!

```powershell
pip install mistralai anthropic groq
$env:MISTRAL_API_KEY="your-key"
python auto_generator.py
```

**Get comprehensive interview cheatsheets automatically!** 🚀
