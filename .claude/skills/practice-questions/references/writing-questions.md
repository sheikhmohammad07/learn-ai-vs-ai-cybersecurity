# Writing new questions

Use this when the learner asks for more practice questions or a new mock. You write the whole set and its key **before** the learner sees any of it, save both, and run `validate` until it passes. The verdicts then come from the saved key, never from a judgement made after the learner answers.

## Where to save

- **More questions for a step:** `step-NN-<name>/work/extra/set-N/questions.md` and `answers.md` (the next free N).
- **A new mock:** `step-36-timed-practice-and-booking/work/mock-n-c/` for Paper N or `work/mock-s-c/` for Paper S (then `-d`, and so on), with `questions.md` and `answers.md`. Its sitting answers go in the same folder.

## What to write about

**Never ask the learner what to cover.** The scope is already set:

- **For a step:** only that step's topics: its **What you will learn**, **Key concepts**, **The rails**, and the lessons and docs its README links. Test the ideas the existing questions cover least, and never copy or lightly reword an existing question.
- **For a mock:** the paper's own counts (`docs/pccd-f-exam-guide.md`). Paper N: 100 questions, Domains 1 to 5 at 25, 25, 20, 20 and 10, mirroring CCNA 200-301 v2.0. Paper S: 60 questions, Domains 1 to 4 at 10, 24, 14 and 12, mirroring CompTIA SecAI+ (CY0-001). Mixed order: put a few single questions after each case. One right answer each, tagged with paper and domain. Never copy or reconstruct a real exam question.
- **How many:** 10 by default for a step, or what the learner asks for, up to 20 a set.

## The questions file

Open with these lines, then the questions:

```markdown
# Extra practice questions: step NN, set N        (or: # Generated Paper S Mock C)

> 🤖 Claude-written on <date> for extra practice. Its keys haven't been checked by an expert: if one looks wrong, check the lesson it names.
```

Each question:

```markdown
**N.** <a short scenario at a bank, a branch, a SOC or an AI system, then the question> *Choose one.*

- **A.** <option>
- **B.** <option>
- **C.** <option>
- **D.** <option>
```

A question may show an exhibit (a routing table, a log, a config, a rule) in a ```` ```text ```` block between the scenario and the question. Don't tell the learner how to read it.

### Questions that share a case

Exams in this style can also ask several questions on one longer case. Write about half of a set this way when it has eight questions or more, and the rest as single questions. In a step's set, put the cases first. In a mock, put a few single questions after each case, under their own `#### Single questions` heading:

```markdown
#### Case 1: <a short title>

> <the case: who it is about, what they have built, what is going on, in 80 to 210 words>
>
> **Constraints**
>
> 1. <a limit that holds for every question>
> 2. <another>

**1.** <this question's own facts, then what it asks> *Choose one.*

- **A.** ...

**2.** ...

#### Single questions

**5.** ...
```

- **The case must decide the answer.** For each question, name the one fact or constraint *in the case* that decides it, and the option that would be right if that fact were different. If no option would, the question doesn't need its case: rewrite it, or make it a single question.
- **Hide the case and read the question again.** If you can still pick the right answer with confidence, move the deciding fact out of the question and into the case.
- **Don't print the deciding fact twice.** The question doesn't repeat it, and neither does another question's text.
- **Three to five questions on a case,** each on a different decision, and never one whose answer gives away the next.
- **The answer names the fact:** "The case says that the radio carries this traffic (constraint 2), so ...".

## The answers file

```markdown
**N. B.** <why B is right, in one or two sentences>. <why each other option is wrong, naming it: (A) ..., (C) ..., (D) ...>. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [<page or section title>](<a link copied from a step README>)

For Paper S: *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).*
```

## The style rules (the same as the bootcamp's own questions)

- **Scenarios from many kinds of organisation** (a hospital, a retailer, an insurer, a school), not only Valmora Bank, so the idea transfers.
- **Four options, one right**, and every wrong option a mistake a network engineer or defender could really make: trusting administrative distance before prefix length, a standard ACL near the source, a limit in a prompt instead of in code, a tenant taken from tool input, a detection rule nobody replayed, an AI verdict accepted without evidence. No joke options, and none that argue against themselves.
- **No giveaways.** The right answer is the longest option in no more than about a quarter of the questions, and not the shortest much more often. "Always", "never" or a two-part "X, and Y" shape must not mark the right or wrong options. Spread the right letters across A to D.
- **Plain English,** short sentences, for learners who may read English as a second language.
- **Defensive and high level.** Attack questions ask what an attack is, how it is spotted and how it is stopped, never step-by-step how to carry it out.
- **Never invent a URL.** Every **Read:** link is copied from a step README.
- **Never copy** a question from the four mocks, the steps, the AI basics or any real exam.

## Before the first question

Run `validate` on the folder (`--mock` for a mock). If it says NOT READY, fix every problem in the files and run it again. Then tell the learner: how many questions, that they are Claude-written with keys not checked by an expert, and that a key they doubt is worth checking against its lesson.
