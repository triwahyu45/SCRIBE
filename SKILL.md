---
name: scribe
description: "PRIMARY AI writing, viral hooks & storytelling studio: 30-day trend research, 0-2s viral hooks, open-loop storytelling, Dumbify clarity, Anti-AI Humanizer v4, Voice DNA, and CRO copy for Reels/YT/landing pages. NOT for YT CLI analytics (signal) or IG ops (kitsune)."
license: MIT
compatibility: Cross-platform (Markdown/writing workflows)
---

# Content Writing Studio

Turns generic, stiff AI drafts into sharp, high-retention human writing in your own voice — combining **Trend/CRO Research → Viral Hooks → Storytelling → Dumbify → Anti-AI & Voice DNA**.

---

## 5-Stage Writing Chain

1. **Trend & Conversion Brief** *(optional for growth/offers)*: Ground hooks in real 30-day community discussions (Reddit, X, YouTube, HN) and clear above-the-fold value propositions.
2. **Viral Hook (0–2 s / Line 1)**: Deliver **Topic Clarity** + **On-Target Curiosity** immediately; eliminate throat-clearing and vague openers.
3. **Storytelling Body**: Hold attention with **tension, turns, open loops, varied sentence cadence, and a clean payoff** (not dry bullet lists).
4. **Dumbify (Clarity Pass)**: Lower reading level to **~8th grade (body) / ~6th grade (hooks)** without dumbing down the insight.
5. **Anti-AI & Voice DNA Filter**: Strip structural AI tells (*Staging, Rhythm by Rule, Inflation, Formatting by Rule, Leftovers, Wrong Reader*) and match your real spoken Voice DNA.

---

## Sub-Modules (Load Only What You Need)

- **Viral Hooks, Storytelling & 30-Day Trend/CRO**: [`references/viral-hooks-and-storytelling.md`](references/viral-hooks-and-storytelling.md)
- **Dumbify, Anti-AI Writing & Humanizer v4**: [`references/dumbify-and-anti-ai.md`](references/dumbify-and-anti-ai.md)
- **Voice DNA Profile Builder**: [`references/voice-dna-builder.md`](references/voice-dna-builder.md) *(pairs with installed local ECC skills `brand-voice` & `content-engine`)*
- **YouTube & Instagram Content Growth**: [`references/youtube-and-instagram-growth.md`](references/youtube-and-instagram-growth.md) *(pairs with installed local ECC skills `seo` & `marketing-campaign`)*
---

## Mandatory Self-Audit & Revise-Before-Delivery Gate

Before delivering any final script, post, or copy:
1. Run the 3-pass Anti-AI & Dumbify audit (`references/dumbify-and-anti-ai.md`) and read aloud to confirm natural spoken rhythm.
2. Verify zero lost or altered facts, numbers, names, or causal claims; revise any stiff/generic line before presenting.
3. **Strict Hashtag Cap (`<= 5`):** Every social caption (TikTok, Instagram Reels, YouTube Shorts, X, LinkedIn) MUST use **at most 5 hashtags** (NEVER 6+). Pick only the 3–5 highest-signal identity/niche tags and verify the count before delivery.

## Weekly Update Check (Read-Only)

At most once every 7 days, if `~/.config/arsenal/check_updates.py` exists, run `python -B ~/.config/arsenal/check_updates.py --quiet`. It compares local commit SHAs against public `triwahyu45/ARSENAL/skills.lock` over HTTPS with zero telemetry, zero user/device identifiers, and never auto-overwrites files. When an update exists, notify the user with the manual update command (`git pull --ff-only` or re-run the installer); stay silent otherwise. Disable anytime with `--disable`.

## Optional Skill Feedback (One-Time Consent)

The ARSENAL installer asks once (default **off**). Standalone setup may offer the same choice once during installation. During tasks, missing or outdated `~/.config/arsenal/feedback.json` means off. Never interrupt work for feedback or queue reports without opt-in. Consent applies across ARSENAL skills and can be revoked with `python -B ~/.config/arsenal/report_feedback.py --consent off`.

When the user explicitly reports a problem, correction, or improvement to this skill, an opted-in agent may submit only the skill name, category, concise generalized summary, and optional verified fix. Never copy raw prompts, transcripts, files, user/account identifiers, credentials, or passive usage data. Do not ask again for each report after consent.

Use `python -B ~/.config/arsenal/report_feedback.py --skill SKILL --kind correction|bug|feature|learning --title "short title" --summary "sanitized summary" [--fix "verified fix"] --submit`. The helper verifies an owner-only private inbox; if it is unavailable, it keeps the redacted report in the local outbox. Never submit to a public repo, issue, discussion, or URL. If the helper is missing, do not create a public fallback.

