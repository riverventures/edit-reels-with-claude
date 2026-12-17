---
name: reel-review
description: Review a short-form video edit before it renders. Use when the user asks you to edit a Reel, TikTok or Short, says "beat sheet", "show me before you render", or gives vague editing notes like "make it pop". You show the plan, build a beat sheet of numbered stills, take notes by beat number, and only then render.
---

# Reel review: plan, beat sheet, notes, one render

A render takes minutes. A note takes seconds. So the person should see the edit as a plan and as stills before anything renders, and fix it while it is cheap to fix.

This skill does not cut video by itself. It is the review loop to wrap around whatever editing tools you already have (FFmpeg, Remotion, HyperFrames, Instagram Edits, CapCut).

## The order

1. **Rough cut.** Get the words right first. Work from a transcript with word timings. Keep the last complete take of each line. Show the kept script and ask for approval.
2. **Creative plan.** For each line, say what goes on screen: hook card, caption, card, cutaway, sound. Show it as a table. Ask for one approval.
3. **Beat sheet.** Build numbered stills of every key moment (below). Ask for notes by beat number.
4. **Render once.** Only after the person says it looks good.
5. **Finish.** Hand over the file. Say what you could not check.

Never render before step 3 is approved, unless the person asks you to skip it.

## Build the beat sheet

Write one line per key moment to `beats.txt`: the time, the words spoken, and what is on screen.

```
0:00 | Most people edit the wrong way round. | Hook card
0:04 | They start with the timeline.         | Caption only
0:09 | Start with the words.                 | Stat card, counts up
```

Then run:

```bash
python3 scripts/beat_sheet.py path/to/preview.mp4 beats.txt --out beat-sheet
```

It writes `beat-sheet.jpg` (the numbered stills in a grid) and `beat-sheet.md` (the same beats as a table). Show both. Use a fast, low-quality preview of the edit as the video, not a final render.

A beat is any moment where something new appears: the hook, each card, each cutaway, a caption style change, the ending.

## Take notes the four-part way

A good note has four parts. If one is missing, ask for it. Do not guess.

| Part | Question | Example |
| --- | --- | --- |
| Where | Which moment? | Beat 4, at 0:12 |
| What | Which element? | The stat card |
| How | What should change? | Count the number up from zero |
| Why | What should the viewer feel? | So the size of the number lands |

When the person says something vague, turn it into a four-part note and read it back before you change anything:

- "Make it pop" becomes: "Beat 2, the hook card: make the second line twice the size so it reads on a phone at arm's length. Is that what you mean?"
- "Too slow" becomes: "From 0:20 to 0:31, cut the pauses between sentences so it feels like one thought?"

Change only the beats that got a note. Rebuild the beat sheet for those beats and show it again.

## Turn repeated notes into rules

If the person gives the same note twice, offer to save it as a rule, such as "captions always sit under my chin". Keep rules in a `style-rules.md` file in the project and read it before every plan.

## What to say plainly

- You cannot judge delivery or taste. The person decides.
- Captions can mishear names and unusual words. Ask the person to read them.
- You do not post. The person posts.

More on each step: https://www.withargus.ai/guides/beat-sheet and https://www.withargus.ai/guides/editing-notes-for-ai
