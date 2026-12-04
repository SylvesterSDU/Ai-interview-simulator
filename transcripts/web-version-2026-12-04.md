# AI Interview Simulator – transcript (4.12.2026, 10.11.54)

**Interviewer:** Welcome to your interview—we will go through two questions today followed by feedback. 

To start us off, could you explain in simple terms what an AI embedding is and how it represents data?

**You:** an embedding in AI is a list of numbers (a dense vector) that represents complex data—such as text, images, audio, or graph nodes—in a continuous mathematical space

**Interviewer:** Thank you.

Imagine you are working as a junior financial analyst, and your team is considering two ways to automate monthly expense report compliance checks: one is a traditional software system using deterministic business rules (like *“if amount > $500 and no receipt attached, flag for review”*), and the other is an AI agent system powered by an LLM that can read messy receipt descriptions, infer intent, and decide whether an expense complies with vague company policy guidelines. 

Can you explain the main trade-offs between using a deterministic business rule approach versus an AI agent for this specific business process, and in what kind of scenario would an AI agent actually introduce unacceptable risks?

**You:** The best is to start with the normal deterministic business rule, and then if you get problems with that, you can have the AI take over because it can handle more complex task, whereas the business rule is better for easier tasks as its cheaper to run and more efficient if the rules are clear

**Feedback:** **Overall**
The candidate demonstrates a solid conceptual grasp of foundational AI terms, such as embeddings, but struggles to provide a thorough, business-aligned trade-off analysis for automation tools. Level: needs work.

**Strengths**
- Accurately defined embeddings as dense numerical vectors representing complex data in a continuous space.
- Correctly recognized that deterministic rules are more efficient and cheaper for clear, straightforward tasks.

**Knowledge gaps**
- Lacks depth in analyzing business risk, specifically missing the failure modes of AI agents (e.g., hallucinations, unpredictable compliance decisions, and auditing challenges in finance).
- Did not address the specific scenario requested where an AI agent would introduce *unacceptable* risks (such as regulatory non-compliance, legal liability, or severe hallucinations on strict tax/expense policies).

**Incorrect answers**
- None -> While the candidate's intuition about starting with deterministic rules is practical, stating "if you get problems with that, you can have the AI take over" is incorrect for high-stakes finance; unstructured AI should not simply override deterministic financial compliance without robust human-in-the-loop controls.

**What to review**
1. Selecting AI use cases and risk assessment (evaluating when deterministic software is strictly required vs. where LLMs add value).
2. AI reliability and hallucinations in regulated environments (finance/accounting).
3. Hybrid architectures (combining deterministic guardrails with LLMs).
