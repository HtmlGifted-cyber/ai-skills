# Last 30 Days: AI Research Skill

**Automate content research. Find trending topics, viral content, and audience pain points in one command.**

## Quick Start

```
"Run Last 30 Days research on: [YOUR TOPIC]"

Example:
"Run Last 30 Days research on: RV living in winter for the author ecosystem"
```

**Output:** 7 days of content research + content angles to pursue

---

## What This Skill Does

Takes ANY topic and returns real, actionable content ideas by scanning:
- **Reddit** - What people are asking
- **YouTube** - What's getting views
- **TikTok/Instagram** - What's going viral
- **Comments** - What people struggle with

All from the **last 30 days**, so it's fresh and timely.

---

## Architecture

### 4-Step Research Process

```
Step 1: THE QUESTIONS
├─ Query Reddit
├─ Extract top questions
└─ Identify pain points

Step 2: THE TOP VIDEOS
├─ Query YouTube trending
├─ Get view counts, dates
└─ Extract key topics

Step 3: WHAT'S VIRAL
├─ Query TikTok/Instagram
├─ Find trending hashtags
└─ Measure viral score

Step 4: THE STRUGGLES
├─ Scan comments (all sources)
├─ Categorize pain points
└─ Suggest solution angles

FINAL OUTPUT: 7 Days of Content Ideas
```

---

## Example Output

See `test-rv-living-winter.md` for a complete test case showing:
- Real Reddit questions about RV living in winter
- Top 10 YouTube videos (with view counts)
- Viral TikTok/Instagram trends
- Extracted struggles from comments
- 7 specific content ideas with angles, hooks, and data

---

## Files in This Skill

```
last-30-days/
├── README.md                      ← You are here
├── skill.md                        ← Full architecture + steps
├── test-rv-living-winter.md       ← Complete test case example
└── [Implementation ready for GitHub]
```

---

## Why This Works

| Problem | Solution |
|---------|----------|
| "I don't know what to create" | Research tells you what people want |
| "Research takes hours every day" | Automated in one command |
| "I don't know what will get views" | Backed by real trending data |
| "My content doesn't perform" | Addresses actual audience pain points |
| "No fresh ideas" | Rerun weekly for new trending topics |

---

## Ready to Push to GitHub

This skill is structured to integrate with the AI skills GitHub repo:
- ✅ 4-step architecture documented
- ✅ Implementation example (RV living in winter)
- ✅ Output format defined
- ✅ Usage instructions clear
- ✅ Ready for community use

---

## Next: GPU MCP Integration

Looking for the GPU MCP GitHub link to enable:
- 🔗 Real-time Reddit/YouTube/TikTok API queries
- ⚡ GPU acceleration for data processing
- 📊 Live trending analysis without manual updates

---

## Author Ecosystem Integration

Perfect for:
- 📚 Book marketing (find book topic trends)
- 🎥 Content strategy (YouTube, TikTok, blog planning)
- 📝 Newsletter ideas (weekly trending research)
- 🏠 Niche research (RV living, minimalism, travel, etc.)

**Test case:** "RV living in winter" for nomadic author audience

