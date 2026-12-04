# AI Interview Simulator

This repository holds two interview simulators that test understanding of AI for an entry-level business role. They were built for *AI in Accounting and Business* (SDU), case 4.

**Live website:** https://ai-interview-simulator-tau-sage.vercel.app/

## 1. Website (`web/`)
A simple page that asks **one question, waits for the answer, asks a second question, waits again, and then gives feedback**.
- `web/index.html` is the page; you can download the transcript at the end.
- `web/api/interview.py` is a Vercel serverless function (Python standard library only) that calls Google's `gemini-3.5-flash-lite`.
- The API key is stored only as the Vercel environment variable `GEMINI_API_KEY`. It never reaches the browser or this repository.
- To deploy: import the repository in Vercel, set **Root Directory = `web`**, and add `GEMINI_API_KEY`.

## 2. Project version (`project/`)
A local, roughly five-minute interview that runs in Claude Code (or another agent that reads `AGENTS.md`).
- `AGENTS.md` sets the interviewer role and rules; `CLAUDE.md` imports it for Claude Code.
- `.claude/skills/interview/SKILL.md` is the interview skill. It asks six questions, one at a time and rising from basic to applied, then gives feedback (strengths, knowledge gaps, incorrect answers, what to review) and saves the transcript to `interviews/`.
- `knowledge/INDEX.md` maps the course topics, their levels and their source files.
- The Anthropic Academy lesson texts (*AI Capabilities and Limitations*, Coursera, lessons C1–C9) are kept in `knowledge/coursera/` locally and are not committed; they require course enrolment.
- The video transcripts (Karpathy, IBM Technology) are not committed because of copyright. Rebuild them with:
  ```
  cd project
  pip install youtube-transcript-api
  python3 scripts/fetch_transcripts.py
  ```
- To run it: `cd project`, then `claude`, then type **"start interview"**.

## Transcripts
One complete interview from each version (4 December 2026):
- `transcripts/web-version-2026-12-04.md`: website, two questions and feedback (Gemini 3.5 Flash-Lite).
- `transcripts/project-version-2026-12-04.md`: project version, six questions and feedback (Claude Code with the `interview` skill).
