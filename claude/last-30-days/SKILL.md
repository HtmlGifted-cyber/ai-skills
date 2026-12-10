# Last 30 Days: AI Research Skill

## Overview
Automated content research that finds trending topics, viral content, and audience pain points across Reddit, YouTube, TikTok, Instagram, and comments—all from the last 30 days. Turn weeks of research into one command.

**Input:** Any topic (gaming, fitness, RV living, coding, etc.)  
**Output:** 7 days of content ideas backed by real trending data

---

## The 4-Step Architecture

### Step 1: THE QUESTIONS
**Data Source:** Reddit  
**Goal:** Find what people are actively asking

```
Task:
- Search Reddit for the topic in the last 30 days
- Find threads with the most engagement (upvotes, comments)
- Extract the top 10 questions being asked
- Identify pain points from question titles
- Return: Array of [{question, upvotes, pain_point}]
```

### Step 2: THE TOP VIDEOS
**Data Source:** YouTube  
**Goal:** Find videos gaining traction

```
Task:
- Search YouTube for the topic (last 30 days)
- Filter by view count and upload date
- Get top 10 videos by views
- Extract title, view count, upload date, key topics
- Return: Array of [{title, views, uploadDate, topics}]
```

### Step 3: WHAT'S VIRAL
**Data Source:** TikTok + Instagram  
**Goal:** Find viral content and trends

```
Task:
- Search TikTok trending for the topic (last 30 days)
- Search Instagram Reels/hashtags for the topic
- Find posts with highest engagement (likes, shares)
- Extract trending hashtags and audio
- Return: Array of [{platform, content_type, engagement, trending_tags, viral_score}]
```

### Step 4: THE STRUGGLES
**Data Source:** Comments (YouTube, Reddit, TikTok)  
**Goal:** Find audience pain points and frustrations

```
Task:
- Scan top comments on videos from Step 2
- Extract Reddit comments from Step 1 threads
- Identify repeated complaints, questions, needs
- Categorize by type (time, money, difficulty, lack of info, etc.)
- Return: Array of [{struggle, category, frequency, suggested_solution_angle}]
```

---

## Final Output Structure

```json
{
  "topic": "string",
  "research_date": "YYYY-MM-DD",
  "last_30_days": true,
  "results": {
    "questions": [
      { "question": "...", "upvotes": 0, "pain_point": "..." }
    ],
    "top_videos": [
      { "title": "...", "views": 0, "uploadDate": "...", "topics": [] }
    ],
    "viral_content": [
      { "platform": "...", "engagement": 0, "trending_tags": [], "viral_score": 0 }
    ],
    "struggles": [
      { "struggle": "...", "category": "...", "frequency": 0 }
    ]
  },
  "content_ideas": [
    "Based on struggles: Address the most common pain point",
    "Based on viral trends: Use trending audio/format from Step 3",
    "Based on top videos: Find gaps in what's already successful",
    "Based on questions: Answer the most asked questions",
    "Based on struggles: Show solutions to top 3 pain points",
    "Combine trending format + underserved question",
    "Deep dive on most asked question using viral trends"
  ]
}
```

---

## Usage

```
Run Last 30 Days research on: [TOPIC]

Example:
"Run Last 30 Days research on: RV living in winter for the author ecosystem"
```

Output: 7 days of content research + content angles to pursue.

---

## Why This Works

- **No guessing:** Real data from where your audience hangs out
- **Weekly refresh:** Run it every Monday for fresh trending topics
- **Actionable:** Directly tied to audience pain points + viral trends
- **Fast:** 1 command instead of 2+ hours of manual research
- **Repeatable:** Same 4-step process works for any topic

