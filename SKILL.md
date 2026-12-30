---
name: scribe
description: "PRIMARY AI writing, viral hooks & storytelling studio: 30-day trend research, 0-2s viral hooks, open-loop storytelling, Dumbify clarity, Anti-AI Humanizer v4, Voice DNA, and CRO copy for Reels/YT/landing pages. Use when drafting scripts, hooks, captions, or persuasive copy. NOT for YT CLI analytics (signal) or IG ops (kitsune)."
license: MIT
compatibility: Cross-platform (Markdown/writing workflows)
---

# Content Writing Studio

Turns generic, stiff AI drafts into sharp, high-retention human writing in your own voice — combining **Trend/CRO Research → Viral Hooks → Storytelling → Dumbify → Anti-AI & Voice DNA**.

---

## 5-Stage Writing Chain
- **Golden Starter**: [`templates/hook_and_script_brief.md`](templates/hook_and_script_brief.md) (0–2s hook lab, open-loop beat sheet, Voice DNA card, Anti-AI checklist).

1. **Trend & Conversion Brief** *(optional for growth/offers)*: Ground hooks in real 30-day community discussions (Reddit, X, YouTube, HN) and clear above-the-fold value propositions.
2. **Viral Hook (0–2 s / Line 1)**: Deliver **Topic Clarity** + **On-Target Curiosity** immediately; eliminate throat-clearing and vague openers.
3. **Storytelling Body**: Hold attention with **tension, turns, open loops, varied sentence cadence, and a clean payoff** (not dry bullet lists).
4. **Dumbify (Clarity Pass)**: Lower reading level to **~8th grade (body) / ~6th grade (hooks)** without dumbing down the insight.
5. **Anti-AI & Voice DNA Filter**: Strip structural AI tells (*Staging, Rhythm by Rule, Inflation, Formatting by Rule, Leftovers, Wrong Reader*) and match your real spoken Voice DNA.

---

## Sub-Modules (Load Only What You Need)

- **Viral Hooks, Storytelling & 30-Day Trend/CRO**: [`references/viral-hooks-and-storytelling.md`](references/viral-hooks-and-storytelling.md)
- **Dumbify, Anti-AI Writing & Humanizer v4**: [`references/dumbify-and-anti-ai.md`](references/dumbify-and-anti-ai.md) *(incl. `StoryScope` structural narrative counter-rules & per-model habits)*
- **Voice DNA Profile Builder**: [`references/voice-dna-builder.md`](references/voice-dna-builder.md) *(pairs with installed local ECC skills `brand-voice` & `content-engine`)*
- **YouTube & Instagram Content Growth**: [`references/youtube-and-instagram-growth.md`](references/youtube-and-instagram-growth.md) *(pairs with installed local ECC skills `seo` & `marketing-campaign`)*
- **Micro-Mystery Series & Voice Pacing**: [`references/micro-mystery-and-voice-pacing.md`](references/micro-mystery-and-voice-pacing.md) *(everyday curiosity hooks, POV survival serial, 3-angle brainstorm, one-thought lines, storyteller pauses, no-music default)*
---

## Quick Workflow

1. Copy [`templates/hook_and_script_brief.md`](templates/hook_and_script_brief.md) and define audience, core insight, and Voice DNA.
2. Write the 0–2s hook (topic clarity + curiosity), then build an open-loop body with varied sentence rhythm.
3. Run Dumbify (~6th-grade hook, ~8th-grade body) and strip AI tells without changing any facts or numbers.
4. Lint via `python -B scripts/copy_lint.py draft.md --strict --json` and enforce `<= 5` hashtags with no unrequested links.

## Top Pitfalls

- **Throat-clearing openers:** First line/2s must land topic clarity + curiosity immediately.
- **6+ hashtags or caption links:** Hard cap is `<= 5` hashtags; omit external links unless asked.
- **AI tells & inflated adjectives:** Cut staging phrases, rigid rhythm, and hype words; match spoken Voice DNA.
- **Altering facts during polish:** Preserve every number, name, and causal claim verbatim.

## Example Prompt → Output

- *Prompt:* "Rewrite this stiff 30s Reels draft into casual Indonesian with a sharp 0–2s hook."
- *Output:* Filled `hook_and_script_brief.md` + spoken-cadence script (`<= 5` hashtags) passing `python -B scripts/copy_lint.py draft.md --strict --json`.

## Mandatory Self-Audit & Revise-Before-Delivery Gate

Before delivering any final script, post, or copy:
1. Run the 3-pass Anti-AI & Dumbify audit (`references/dumbify-and-anti-ai.md`) and read aloud to confirm natural spoken rhythm.
2. Verify zero lost or altered facts, numbers, names, or causal claims; revise any stiff/generic line before presenting.
3. **Strict Hashtag Cap (`<= 5` HARD LIMIT) & No Unrequested Links:** Every social caption (TikTok, Instagram Reels, YouTube Shorts, X, LinkedIn) MUST contain **at most 5 hashtags total** (explicitly count every `#` before replying — NEVER 6+, delete extras!). Pick 5 high-signal viral + niche-matched tags aligned to the account, and **omit external/GitHub links from the caption body** unless asked (creators pin links in comments).
4. Check the draft with [copy_lint.py](scripts/copy_lint.py): `python -B scripts/copy_lint.py draft.md --strict --json`. Review the hook and cadence metrics in context.

Optional support: [Trakteer](https://trakteer.id/triwahyu45) or [Saweria](https://saweria.co/triwahyu45).

## Mode Picker, Checkpoints & Preferences

- **Pick variant first (when unspecified):** Offer one compact numbered choice (e.g. language (`ID / EN`), tone (`casual / punchy / technical`), and format (`Reels / YT / landing page`)) with a recommended default; skip asking if the user already specified it.
- **Stage checkpoints:** Pause briefly for an `"oke"` before expensive/irreversible steps (full render, CAD export, firmware flash, deploy, or publish) unless the user asked for full autopilot.
- **Save user taste:** After completing a run, note confirmed non-secret preferences/defaults (e.g. chosen style, language, chassis, voice) in `.agents/WORKSPACE_STATE.md` or local notes so future runs stay consistent.
- **End-of-task tag:** Close non-trivial tasks with one short tag: `Skill: SCRIBE` (or `Skill: SCRIBE (Updated)` if improved); explain details only when asked.

## Auto-Fix First

- **Auto-fix first:** When hitting solvable local blockers (GPU/WebGPU/headless fallback flags like `--use-angle=swiftshader`, Windows DPI `device_scale_factor=1`, `EPERM` lock retry, stale sync/lock drift, missing venv path), diagnose, fix, and verify automatically before reporting — never stop to ask back. (Still never bypass auth/anti-bot/security checks or run destructive/paid actions without consent.)

## Updates & Feedback (Optional)

- **Weekly update check (read-only):** At most every 7 days, run `python -B scripts/check_updates.py --quiet` (or `~/.config/arsenal/check_updates.py --quiet` when hub-installed; zero telemetry, never auto-overwrites; disable with `--disable`).
- **Private feedback (opt-in):** Missing/outdated `~/.config/arsenal/feedback.json` means **off**; never interrupt work or send raw prompts, transcripts, files, IDs, or telemetry. Only when the user explicitly reports a skill issue/improvement while opted in, run `python -B scripts/report_feedback.py --skill SCRIBE --kind correction|bug|feature|learning --title "..." --summary "..." [--fix "..."] --submit` (works standalone or via `~/.config/arsenal/report_feedback.py`; sends redacted summary to owner-only private inbox or local outbox; revoke with `--consent off`).
## Auto-Git (Mandatory for Draft & Script Revisions)
- Keep **one canonical draft file** tracked in Git (`git init` + secret `.gitignore` if missing), and commit every verified revision (`feat:`/`fix:`/`chore:`) instead of saving duplicate `script_final_v2.md` copies — rollback to any version anytime via Git.
