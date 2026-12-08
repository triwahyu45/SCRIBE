# YouTube & Instagram Content Growth Playbook

> Sub-module for `SCRIBE` covering YouTube packaging/retention/chapters/EDL/Shorts and Instagram caption/carousel/repurposing/analytics workflows.

---

## 1. YouTube Packaging, Retention & SEO

> **Executable YouTube CLI & Full Channel Ops -> [`SIGNAL`](../../SIGNAL/SKILL.md)**: For scored 21-formula EN/ID hooks (`hookscore.py`), paired title+thumbnail linting (`title.py`), SRT/VTT/Whisper EDL (`deadair.py`), validated chapters (`chapters.py`), Studio retention CSV diagnosis (`retention.py`), and channel-relative outlier mining (`collect_channel.py` + `swipe.py`), use **`SIGNAL`** as primary orchestrator (while `SCRIBE` handles spoken Voice DNA & Anti-AI polish).

- **Title + Thumbnail Pairing**: Audit title & thumbnail together as one unit — keep titles < 60 chars (avoid mobile truncation), never duplicate thumbnail text inside the title, and replace vague teasers with concrete tension/specificity.
- **First 15s Hook Scoring**: Generate hook candidates across distinct curiosity/contrast/proof formulas, score for Topic Clarity + On-Target Curiosity, and mark spoken retention beats every 15–25s.
- **Audience Retention Diagnosis**: Read retention curves/CSV exports to locate exact drop spikes (slow intro, re-explaining title, flat visual transition, premature payoff) and prescribe structural fixes before pacing tweaks.
- **YouTube Chapters Validation**: Extract section timestamps from transcript and enforce YouTube's rendering rules (`00:00` start mandatory, minimum 3 chapters, each chapter >= 10s, concise scannable labels).
- **Edit Decision List (EDL) & Dead-Air Cuts**: Flag dead air, filler cues, stumbles, and retakes with exact timecodes so footage tightens before export.
- **Shorts Extraction & Outlier Spy**: Extract self-contained 30–55s moments from long-form transcripts; rank competitor videos by view-to-subscriber outlier multiplier to isolate repeatable topic + packaging formulas.
- **Search-Query-First SEO**: Build descriptions, first-2-lines hook, and tags around exact queries real viewers type rather than keyword-stuffed spam.

---

## 2. Instagram Reels, Captions, Carousels & Viral Outlier Research

- **Outlier-Multiple Viral Research (Monthly Swipe File)**:
  - Rank competitor Reels strictly by **outlier multiple = views ÷ account's own recent median** (never raw views): **`>= 3.0×`** = repeatable signal worth decoding; **`< 1.5×`** = baseline noise.
  - Sample **6–12 accounts within ~10× of your own size**: **4 direct** (same niche, slightly ahead) + **4 adjacent** (different niche, same audience — earliest source of transferable formats) + **2–4 outsized** (macro trend ceiling). Decode the hook formula used and rewrite in your own Voice DNA.
- **Reels Hook Scoring & Timed Beat Sheet**:
  - Ground every Reel in **one specific true thing** (what happened, to whom, what it cost or returned — zero padding).
  - Score hook candidates before recording (pair with `SIGNAL`'s `hookscore.py`), keep spoken script separate from concise on-screen text, and time a beat sheet to target runtime (`~30s`) before filming.
- **Instagram Caption Linting (Job A vs Job B + 125-Char Cutoff)**:
  - Decide caption job BEFORE writing:
    - **Job A (Reel already hooked in 0–2s)**: Do NOT compete with the video hook; use the visible first **125 characters** (before `... more`) for the plain ask/CTA + search context.
    - **Job B (Photo / Carousel)**: First **125 characters** IS the hook — concrete, sharp cliff cutoff, never a greeting, never a leading hashtag, never an emoji as character 1.
  - Body: 2–6 short paragraphs separated by blank lines, **ONE** clear CTA, natural search keywords, max **3** targeted hashtags.
- **1080×1350 Carousel Architecture (6–10 Slides + Slide-2 Re-Impression Rule)**:
  - **Carousel vs Reel Gate**: Use Carousel for step-by-step frameworks/lists meant to be re-read or screenshotted; use Reel for motion, face, or visual payoff.
  - **Structure (`6–10` slides; `<5` fails swipe momentum, `20` becomes an unread book)**:
    - **Slide 1 (Cover):** `<= 6` words legible at 3-column grid thumbnail size + 1-line promise.
    - **Slide 2 (The Stake / Second Cover):** Instagram re-serves carousels starting at Slide 2 to non-engagers — must stand alone with why it matters in 1 punchy sentence (never weak setup).
    - **Slides 3..N (Body):** 1 idea per slide (`3–7` word headline + `<= 25` words body; split into 2 slides if it needs a paragraph).
    - **Slide N+1 (Recap):** Complete checklist/summary on 1 dedicated **screenshot/save slide**.
    - **Last Slide (CTA):** Strictly ONE action (save, keyword comment, or follow).
- **1-to-Many Repurposing**: Turn 1 long asset (YouTube video, podcast, newsletter, client call) into a week of native Reels scripts + Carousels without sounding copy-pasted.
- **Content Post-Mortem Audit**: Sort past Reels/posts by watch time, saves, and shares-per-reach — double down on top outlier formats and kill consistent low-retention templates.
