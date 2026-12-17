# Edit Reels with Claude

A free Claude Code skill and short guides for editing Instagram Reels, TikToks and YouTube Shorts with Claude. By Alex Scott ([Argus](https://www.withargus.ai)).

## The short answer

You edit Reels with Claude by running Claude Code on your own computer, pointing it at a folder with your footage, and describing the edit in plain words. Claude transcribes the clip, cuts restarts and pauses, adds captions, a hook, graphics and sound, then renders a vertical video. You approve the plan before anything renders.

Claude does not edit inside the chat window. It needs Claude Code, a Mac or Windows computer with at least 16 GB of RAM, and a paid Claude plan.

## What is in this repo

| Path | What it is |
| --- | --- |
| [`skills/reel-review`](skills/reel-review/SKILL.md) | A Claude Code skill: plan first, a beat sheet of numbered stills, notes by beat number, one render |
| [`skills/reel-review/scripts/beat_sheet.py`](skills/reel-review/scripts/beat_sheet.py) | Builds the beat sheet from any video with FFmpeg. No other dependencies |
| [`docs/four-part-note.md`](docs/four-part-note.md) | How to give an AI an editing note it can act on |
| [`docs/three-routes.md`](docs/three-routes.md) | The three ways to edit Reels with Claude, and who each suits |
| [`docs/vocabulary.md`](docs/vocabulary.md) | Thirty editing words that make your notes shorter |

This is the review loop, not a full editor. It works with whatever cutting tools you already use.

## Install the skill

```bash
git clone https://github.com/riverventures/edit-reels-with-claude.git
mkdir -p ~/.claude/skills
cp -r edit-reels-with-claude/skills/reel-review ~/.claude/skills/
```

You need [FFmpeg](https://ffmpeg.org/) for the beat sheet: `brew install ffmpeg` on a Mac, `winget install ffmpeg` on Windows.

Then, in Claude Code, ask for an edit and say "show me a beat sheet before you render".

## Why a beat sheet

A render takes minutes. A note takes seconds. If the first thing you see is a finished video, every fix costs another render. A beat sheet shows the hook, every graphic and every caption style as numbered stills, so you can say "beat 4, make the number bigger" and render once.

## Does it work

These are my own dated numbers, from my Instagram dashboard. Claude edited every Reel.

- 29 October 2026: 5,231 followers
- 16 December 2026: 22,292 followers
- 2.71 million views in the 30 days to 14 December 2026

The edit was never the whole reason. Removing the edit meant I could post every day. More detail: [Seven weeks of Claude-edited Reels](https://www.withargus.ai/guides/claude-edited-reels-results).

## Guides

- [How to edit Instagram Reels with Claude](https://www.withargus.ai/guides/edit-reels-with-claude)
- [What Claude Code can and can't do in a video edit](https://www.withargus.ai/guides/claude-code-video-editing-limits)
- [Set up Claude Code for video editing on Mac or Windows](https://www.withargus.ai/guides/set-up-claude-code-for-video-editing)
- [What it costs to edit Reels with Claude each month](https://www.withargus.ai/guides/cost-to-edit-reels-with-ai)
- [Claude, CapCut or Instagram Edits](https://www.withargus.ai/guides/claude-vs-capcut-vs-edits)
- [All guides](https://www.withargus.ai/guides)

## The course

Edit your Reels with Claude is a $97 self-paced video course by Alex Scott (Argus) that teaches one person to research, script, edit and post short-form video with Claude. 19 lessons, 2 hours 8 minutes, toolkit included, 14-day money-back guarantee.

[See the course](https://www.withargus.ai/course)

## License

MIT. See [LICENSE](LICENSE).
