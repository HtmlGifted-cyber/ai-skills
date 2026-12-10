# AI Skills Inventory
**Last Updated:** December 10, 2026  
**Repository:** HtmlGifted-cyber/ai-skills  
**Total Skills:** 21 (20 existing + Last 30 Days)

---

## 📊 Skill Tier Distribution

| Tier | Count | Skills |
|------|-------|--------|
| **Beginner** | 4 | voice-friendly-replies, dictation-repair, permission-ladder, two-identities-apart |
| **Intermediate** | 10 | morning-check-in, offline-first-checklist, affiliate-link-manager, run-report, project-hub-page, premortem, staged-publish, verify-before-done, device-resource-guard, usage-limit-guard |
| **Expert** | 6 | ecosystem-map, forge-task-writer, code-and-skill-vetting, skill-router, handoff-baton, prompt-injection-protection |
| **Advanced** | 1 | last-30-days |

---

## 📋 Complete Skills List

### **Beginner Tier** (Simple, single-use workflows)

| Skill | Purpose | Capability | Added |
|-------|---------|-----------|-------|
| `voice-friendly-replies` | Format responses for voice output | Optimize text for speech synthesis | Early 2026 |
| `dictation-repair` | Fix transcription errors | Correct speech-to-text mistakes | Early 2026 |
| `permission-ladder` | Explain permission prompts | Help users understand Claude permissions | Early 2026 |
| `two-identities-apart` | Separate personal/work contexts | Context isolation for multi-role users | Early 2026 |

---

### **Intermediate Tier** (Multi-step workflows, moderate complexity)

| Skill | Purpose | Capability | Added |
|-------|---------|-----------|-------|
| `morning-check-in` | Daily briefing builder | Compile morning summaries | Dec 2026 |
| `offline-first-checklist` | Prep for offline work | Plan work without internet | Dec 2026 |
| `affiliate-link-manager` | Track affiliate links | Manage commission-based URLs | Dec 2026 |
| `run-report` | Generate work summaries | Compile daily/weekly reports | Early 2026 |
| `project-hub-page` | Create project dashboards | Build project hub pages | Early 2026 |
| `premortem` | Risk prediction exercise | Identify potential failures before launch | Early 2026 |
| `staged-publish` | Multi-stage content release | Coordinate phased publishing | Early 2026 |
| `verify-before-done` | Quality gate before completion | Ensure completeness before marking done | Early 2026 |
| `device-resource-guard` | Monitor system resources | Track CPU, memory, storage | Dec 2026 |
| `usage-limit-guard` | Manage AI usage limits | Prevent overages and go lean | Dec 2026 |

---

### **Expert Tier** (Complex automations, multi-domain integration)

| Skill | Purpose | Capability | Added |
|-------|---------|-----------|-------|
| `ecosystem-map` | Map business ecosystem | Document entities and relationships | Dec 2026 |
| `forge-task-writer` | Generate task descriptions | Auto-create detailed task specs | Dec 2026 |
| `code-and-skill-vetting` | Review code for safety | Detect malicious/injected code | Early 2026 |
| `skill-router` | Route between available skills | Smart skill selection and dispatch | Early 2026 |
| `handoff-baton` | Pass work between agents | Coordinate multi-agent handoffs | Early 2026 |
| `prompt-injection-protection` | Detect injection attacks | Prevent prompt injection exploits | Early 2026 |

---

### **Advanced Tier** (Multi-system research + automation, production-grade)

| Skill | Purpose | Capability | Added |
|-------|---------|-----------|-------|
| `last-30-days` | Content research automation | 4-step research pipeline (Reddit, YouTube, TikTok, comments) + content ideation | Dec 2026 |

**Advanced Skills Characteristics:**
- Multi-API integration (social platforms, search engines)
- Complex data aggregation pipeline
- Real-time trending analysis
- Production-ready content generation
- Repeatable weekly/monthly cycles

---

## 🔄 Skill Relationships & Dependencies

```
skill-router → (dispatches to)
├── voice-friendly-replies
├── dictation-repair
├── morning-check-in
├── run-report
├── premortem
├── ecosystem-map
├── code-and-skill-vetting
└── last-30-days (content pipeline)

usage-limit-guard → (monitors)
├── device-resource-guard
└── handoff-baton

staged-publish → (depends on)
├── forge-task-writer
└── verify-before-done
```

---

## 📈 Capability Matrix

| Capability | Skills Using It | Count |
|-----------|-----------------|-------|
| **Content Creation** | forge-task-writer, last-30-days, staged-publish | 3 |
| **System Monitoring** | device-resource-guard, usage-limit-guard, run-report | 3 |
| **Quality Assurance** | code-and-skill-vetting, verify-before-done, premortem | 3 |
| **Context Management** | two-identities-apart, ecosystem-map, permission-ladder | 3 |
| **Workflow Automation** | skill-router, handoff-baton, staged-publish | 3 |
| **Communication** | voice-friendly-replies, dictation-repair | 2 |
| **Research & Analysis** | last-30-days, ecosystem-map | 2 |
| **Security & Protection** | prompt-injection-protection, code-and-skill-vetting | 2 |

---

## 🎯 Tier Advancement Path

**Beginner → Intermediate:** Combine simple workflows into multi-step processes (e.g., `voice-friendly-replies` + `run-report` → structured voice briefings)

**Intermediate → Expert:** Add cross-domain integration (e.g., `forge-task-writer` + `code-and-skill-vetting` → auto-generate and validate task code)

**Expert → Advanced:** Integrate multiple APIs and real-time data sources (e.g., `last-30-days` = Reddit + YouTube + TikTok + Instagram + comments analysis)

---

## 📝 Adding New Skills

**Before creating a new skill, check:**
1. Does it appear in this inventory? (Don't duplicate)
2. Can it be built on existing skills? (Combine rather than create new)
3. What tier does it belong to? (Complexity determines tier)
4. Does it integrate with others? (Add to dependency map)

**Add PROVENANCE.md to every new skill** (see last-30-days/PROVENANCE.md for template)

---

## 🛡️ Clone Detection

All skills are protected with:
- **PROVENANCE.md** metadata (author, creation date, repo link)
- **Git commit history** (verifiable dates)
- **Clone detector script** (detects mismatches)

Report suspected cloning: https://github.com/HtmlGifted-cyber/ai-skills/issues
