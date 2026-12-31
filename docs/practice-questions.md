# The practice-questions skill

The **practice-questions** skill (in [`skills/practice-questions/`](../skills/practice-questions/)) comes with your fork, in `.claude/skills/`. Ask for it by step:

```text
Practice questions for step 11.
```

**Without an AI:** every step's questions also have [their own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/), and so do the AI basics and the four mocks. A case stays on the screen beside its questions, and you see the answer and the reasons after each one (in a mock, only at the end). A step's page also gives you the two lines for `NOTES.md`. Use the page to answer, and the skill when you want an explanation, more questions or the book's quizzes.

## How it works

1. It finds the step's ten practice questions, each tagged with its PCCD-F paper and domain.
2. It asks them one at a time, exactly as written, and waits for your letter. A question that belongs to a case comes with its case.
3. It says whether you are right, why, why each other option is wrong, and which paper and domain it practises.
4. It never shows the next question, or any answer, before you have answered.
5. At the end you get your score by paper and domain, and two lines for the step's `NOTES.md` ([the layout](notes-template.md)): what you scored and what you missed.

The practice questions aren't graded. Answer each on your own first: the point is to find what you don't know yet. Your Missed lines show where to revise in step 35.

**In the chat tab.** If you aren't at your clone, upload `skills/practice-questions-skill.zip` in **Settings → Capabilities**, turn on code execution, and start a new chat; it works the same way with the step's README attached. Sit the mocks on their own pages, on paper or in a session in your fork, not in the chat tab, because it can't save your answers in your fork.

## More questions, and a new mock

- **New questions.** Ask for more ("write 10 more questions for step 7") and your agent writes a set on that step's content only, with its key written first and checked by code before you see a question. They are Claude-written, and their keys aren't checked by an expert.
- **A new mock.** Ask for one ("write a new Paper S mock") and it writes a full paper in the right domain counts, saved in `step-36-timed-practice-and-booking/work/mock-s-c/` (or `mock-n-c/`), and runs it timed. A Claude-written mock never counts toward step 36's readiness gate.

## The AI basics bank

Step 35 has [40 extra questions](../step-35-revise-weak-domains/ai-basics/questions.md) on SecAI+ Domain 1, *Basic AI concepts related to cybersecurity*. Answer them on [their own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/ai-basics.html), or say "Use the practice-questions skill on step-35-revise-weak-domains/ai-basics". If AI itself is new to you, start them as early as step 23, when you begin securing AI systems. They aren't timed or graded.

## The four mocks, timed

It runs step 36's mocks as timed sittings: **Paper N** Mock A and B (100 questions, 120 minutes each) and **Paper S** Mock A and B (60 questions, 60 minutes each). Say "Sit Paper N Mock A now" when you are ready. It shows no question before the sitting starts, gives no verdict or help until it ends, and writes your answers to `step-36-timed-practice-and-booking/work/mock-n-a/my-answers.md` (and the same for each mock) for your scorer. You may also sit a mock with every AI app closed, on its own page ([Paper N Mock A](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/mock-n-a.html), [Paper N Mock B](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/mock-n-b.html), [Paper S Mock A](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/mock-s-a.html), [Paper S Mock B](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/mock-s-b.html)) or on paper. The page keeps the time, and at the end it gives you the lines to copy into the same file.

---

[Back to the README](../README.md) · [PCCD-F exam guide](pccd-f-exam-guide.md)
