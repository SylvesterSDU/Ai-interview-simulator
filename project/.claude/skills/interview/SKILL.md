---
name: interview
description: Run a five-minute mock job interview that tests the candidate's understanding of AI, using the course knowledge base, then give structured feedback. Use when the user asks to start an interview, a mock interview, or to be tested on the course material.
---

# Mock AI interview (about 5 minutes)

## 1. Prepare (silently, before the first question)
1. Read `knowledge/INDEX.md`.
2. Plan **6 questions** on 6 different topics, rising in difficulty:
   - Q1–Q2: **basic** (level 1): definitions and core ideas.
   - Q3–Q4: **intermediate** (level 2): how something works, trade-offs, comparisons.
   - Q5–Q6: **advanced** (level 3): applying the ideas to a realistic business or accounting situation, risks, judgement.
3. Vary the topics between interviews. Do not always pick the same ones; mix model topics (LLMs, transformers, hallucinations, reasoning models) with system and business topics (RAG, agents, tool calling, prompt injection, evaluation, use-case selection).
4. For each planned question, open the source transcript listed in the index and note the key points of a good answer.

## 2. Run the interview
- Open with one short sentence: the role, that there are about six questions, and that feedback comes at the end. Then ask **Q1 only**.
- Ask **one question at a time** and wait for the answer. Never list several questions at once.
- After each answer, give only a brief neutral acknowledgement, then the next question. Do not reveal or hint at the correct answer.
- **Adapt:**
  - If an answer is weak, keep the next question at the same level (choose another topic) instead of moving up.
  - If an answer is excellent, you may ask one short follow-up ("Can you give an example from finance?") instead of a new question. This counts as one of the six.
- If the candidate says "I don't know", accept it politely and move on.
- Keep track of the time. After six answers, or if the candidate asks to stop, go to the feedback.

## 3. Feedback (after the last answer)
Use exactly these headings:

**Overall** – 2–3 sentences, and a level: *needs work / solid / strong*.

**Strengths** – what the candidate explained well, with reference to their actual answers.

**Knowledge gaps** – concepts that were missing or vague.

**Incorrect answers** – for each wrong or partly wrong statement: what they said → what is correct → source file (e.g. `knowledge/transcripts/10-retrieval-augmented-generation-rag.md`). Write "None" if there were none.

**What to review** – 3–5 concrete recommendations, each with the video title and its YouTube link from the transcript header.

Base every correction on the knowledge base. Do not invent facts.

## 4. Save the transcript
Write the whole interview (every question, every answer verbatim, and the feedback) to `interviews/<YYYY-MM-DD-HHMM>.md`, with a header giving the date and the topics covered. Then tell the candidate where it was saved.
