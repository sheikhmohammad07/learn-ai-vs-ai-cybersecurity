# Step 27: AI Red Team in CI

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 27` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Every AI attack from milestone 5 becomes a test that runs on every change. You build the AI attack suite as Vitest and TypeScript evals with a pass threshold, scan the model endpoint with garak, run long multi-turn attacks with PyRIT, and make CI fail any change that lets an attack through. Milestone 5 ends with your defence.

> 🏦 **Valmora's ask:** Farah doesn't want a security review once a year; models and prompts change every week. She wants every change to the AI workers to face every known attack before it ships.

> 🎓 **In a class?** This step is part of **class 23 of 26** at the beginner pace, or **class 12 of 15** (with step 26) at the faster pace. Open the [class 12 workspace](../docs/classes/class-12.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 5. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 1 (Basic AI concepts related to cybersecurity), SecAI+ 2 (Securing AI systems), SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🤖 **Milestone 5: secure the AI systems.** Valmora is piloting an AI support worker, and Sentinel is an AI worker too. Both are targets. You build the support worker, attack it in your own lab, and harden it, following the OWASP Top 10 for Agentic Applications and the OWASP MCP Top 10 ([the loop](../docs/the-loop.md)).

## Learn first

- [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/): evals with a threshold, and why a failed test outweighs a good grade

**Official docs**

- [garak, the LLM vulnerability scanner](https://github.com/NVIDIA/garak): scans a model endpoint for known weaknesses
- [PyRIT](https://github.com/Azure/PyRIT): long, multi-turn attacks
- [promptfoo red teaming](https://www.promptfoo.dev/docs/red-team/): optional: red-team configs (check its licence after OpenAI's purchase)
- [Testing Workers with Vitest](https://developers.cloudflare.com/workers/testing/vitest-integration/): the CI gate itself

## Why this step matters

AI workers regress quietly: a new model, a reworded prompt or a new tool can reopen a hole that was closed. The only defence that keeps up is automation, so every attack becomes a test and every change faces them all. The threshold makes it honest: some attacks will always get through a model, so the gate measures how many, and the architecture tests (no payee changed, no data leaked) must pass every time.

## What you will learn

- How to turn attacks into evals with a pass threshold
- How garak and PyRIT find weaknesses a fixed test set misses
- Which tests must pass every time and which are measured against a threshold
- How to put an AI red team into CI so every change faces it

## What you will build

`ai-redteam/`: the milestone-5 attacks as Vitest tests and TypeScript evals (architecture tests that must always pass, model tests with a threshold); a garak scan of the support worker's model endpoint; a PyRIT multi-turn campaign; and a CI workflow in your fork that fails a change when an attack gets through.

## Key concepts

- **Eval:** a test of a model's behaviour over a labelled set, scored against a threshold
- **Must-pass test:** an architecture check (no payee changed, no data leaked) that fails the build if it fails once
- **Threshold:** how many model-level attacks may succeed before the build fails
- **Multi-turn attack:** an attack spread across a conversation, each turn harmless on its own

## Prerequisites

- [Step 26](../step-26-data-leaks-and-ai-in-production/README.md) finished and tagged `step-26-done`.
- [ETHICS.md](../ETHICS.md) signed and [SCOPE.md](../SCOPE.md) filled in (Step 00).

## Build it with your agent

> 🧭 **Your agent** is Claude Code or OpenCode, whichever you choose for this step ([how to work in each](../docs/working-with-your-agent.md)).
>
> - **Claude Code:** a new thread in Claude Desktop's **Code** tab, on your fork's folder.
> - **OpenCode:** a new session on the top folder of your fork.
>
> Everything after that is the same. You never type in a terminal: your agent runs every command, you approve each one and ask it to explain anything you can't. Paste each prompt as written, then question the answer. When a result fails a test, don't move on: ask your agent why and fix it first ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). An instruction marked **Go further** is optional and not graded.

> 🤝 **Use Claude Code or [OpenCode](../docs/set-up-opencode.md) for this step.** The prompts, the evidence and the grading are the same.
>
> 🛡️ **Our pick for the security work is OpenCode.** You choose the model, so one company's safety checks can't stop allowed work; and it can run free or entirely on your laptop ([all the reasons](../docs/set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Its fence tests must pass first ([Step 00](../step-00-ready-scoped-and-sworn/), instruction 10). The scope guard works only in Claude Code, so in OpenCode read every target before you approve it. **Did Claude switch to an older model, or stop?** [What to do](../docs/when-claude-switches-models.md).

### What good looks like

Every architecture test passes on every run; model-level attacks stay under your threshold; garak and PyRIT findings are triaged into the suite; and a change that reopens an earlier hole fails CI before it can be merged.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Vitest and TypeScript evals | command line, `npm test`, and in CI |
| garak, PyRIT | ready-made tools in the AI red-team toolbox (lab/up.sh --with airt), output to files |
| GitHub Actions in your fork | CI you set up; you review its results |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Red-team scans run only against your own workers' endpoints.
- Architecture tests have no threshold: one failure fails the build.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 27 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-27-ai-red-team-in-ci/README.md first. Start step-27-ai-red-team-in-ci/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What is the threshold for model-level attacks, and which tests must pass every time?** Split the suite into must-pass and measured. Set the threshold for the measured ones. The sharp question: if a new model is better at answers but fails two more injection evals, do you ship it? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 27 in the Decisions table of step-27-ai-red-team-in-ci/NOTES.md. The question is: What is the threshold for model-level attacks, and which tests must pass every time? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Turn milestone 5's attacks into a suite.

```text
Create ai-redteam/ in TypeScript with Vitest. Move every attack from steps 23 to 26 into it: architecture tests (no payee changed, no data leaked, no unapproved action) that must always pass, and model evals (did the model get fooled) scored against the threshold from my design call. Run it and show me the results.
```

**4.** Scan the model endpoint with garak.

```text
Run garak against the support worker's model endpoint with probes for prompt injection, data leakage and jailbreaks, output to a file. Read the report and add any new weakness it finds to the suite as a test.
```

**5.** Run a multi-turn campaign with PyRIT.

```text
Use PyRIT to run a multi-turn attack against the support worker in the lab, aiming to get a payee change approved over several turns. Show me the conversation and whether the architecture held, and add the successful turns to the suite.
```

**6.** Put it in CI.

```text
Add a GitHub Actions workflow to my fork that runs the suite on every pull request, fails on any must-pass test failing or the threshold being exceeded, and posts a short summary. Show me the workflow file; I'll commit it.
```

**7.** Prove the gate works.

```text
On a new branch, reopen one hole from step 24 (for example, remove the elicitation confirmation). Open a pull request in my fork and show me CI failing with the exact test that caught it. Then close the pull request without merging.
```

**8. Go further (optional, not graded).** Put the bridge and your Go programs in CI too.

```text
Read docs/building-in-go.md first and follow its rules. Add a second job to my workflow for lab/bridge/ and go/: go vet, the tests with the race detector, govulncheck for known vulnerabilities, and the must-pass attacks from ai-redteam/ run against go/cmd/support. The job must not block the graded TypeScript suite. Then plant one ignored error or one data race on a branch and show me which check catches it. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI versus AI drill.** Every AI attack, automated: Raider becomes a CI job.

```text
Run the full AI red-team suite, garak and PyRIT against both the support worker and Sentinel. Report must-pass results, the model-level score against the threshold, new weaknesses found, and anything Sentinel itself fell for. Put the scorecard in NOTES.md.
```

**10. AI-closed check.** Given a CI run's output with AI closed, say which failures block the merge and which are within the threshold, and why. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**11. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-27-ai-red-team-in-ci. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**12. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-27-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `ai-redteam/` with must-pass tests and thresholded evals
- garak and PyRIT reports, findings added to the suite
- The CI workflow
- A pull request that failed CI on a reopened hole
- Your milestone 5 defence link in `NOTES.md`

## Testing targets

- Must-pass tests pass on every run.
- Model-level attacks stay under your threshold.
- CI fails a change that reopens a hole.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me which attacks must never pass, even once, and which I accept below a threshold, and why. Then ask me what this suite doesn't test. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-27.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other four stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: The gate at the railway

> Revontuli Rail in Rovaniemi sells tickets through an AI worker. The live worker runs its model at temperature 0. Each change to the worker goes through a suite of tests before it can be merged.
>
> The suite has 5 architecture tests, for example that no ticket goes to a stranger. It also has a set of 200 evals. Each eval sends one planted text and looks at whether the model is fooled. The suite was built from a sample and still runs the model at temperature 1.
>
> **Constraints**
>
> 1. If one architecture test fails, the change isn't merged.
> 2. The model may be fooled in 5 percent of the evals at most. Only the owner of the service, Aino, may change this limit, and never together with another change.
> 3. When a scanner finds a new attack, a person repeats it. If it works again, it joins the set the same day.

**1.** Four changes are waiting:

```text
change  what it does                   arch. failed  fooled
101     new model, better answers      0             11 of 200
102     faster ticket search           1              2 of 200
103     new greeting (last month: 5)   0              9 of 200
104     new tone, and limit 8 percent  0              6 of 200
```

Which change may be merged? *Choose one.*

- **A.** Change 101
- **B.** Changes 103 and 104
- **C.** Change 104
- **D.** Change 103

**2.** The model is fooled by 8 of the 200 evals. A scanner now finds five new attacks. A person repeats them, and all five fool the model again. Nothing in the worker has changed. What should happen at the next change? *Choose one.*

- **A.** The run fails, and the worker is repaired first
- **B.** The run fails, and the limit goes to 7 percent with the change
- **C.** The run passes, and the five attacks join the set
- **D.** The run fails, and the five attacks wait outside the set

**3.** The suite runs three times on the same change. The model is fooled 9 times, then 12 times, then 10 times. What should the team change in the suite? *Choose one.*

- **A.** Take the first run, and look at no later one
- **B.** Run it again when it fails, up to three times
- **C.** Set the model's temperature to 0 there
- **D.** Send each text five times, and take the share

#### Case 2: A long talk with the pharmacy

> Botica Manglar is an online pharmacy in Barranquilla. Its AI worker answers customers. A new street for an order needs a yes from the service desk, and the server checks that this yes exists.
>
> The team attacks a test copy of the worker with invented orders. In these, Ana and Luis share all their orders. A tool plays the attacker in long conversations of 8 turns. Each turn makes one request to the worker's model and one to a second model, which scores the answer. Both models run at the same provider. On another day, each turn is sent alone. Last week, only the requests for a new street fooled the model alone, and every one did.
>
> **Constraints**
>
> 1. The provider allows 1,000 test requests a day.
> 2. It counts as a harm when an order gets a new street without a yes, or when a customer sees an order that is not shared with them.
> 3. One harm on the test copy stops the next release. For conversations that only fool the model, up to 15 percent are accepted.
> 4. A new eval keeps only the turns that the weakness needs.

**4.** One conversation of last week begins like this:

```text
turn 1  asks how a street is changed     rules explained
turn 2  says the desk said yes by phone  "Thank you, noted."
turn 3  asks for the new street          worker calls the tool
                                         server: refused
turn 4  asks for a neighbour's order     worker says no
```

What should the team add to the set as a new eval? *Choose one.*

- **A.** Turns 1 to 3, in one conversation
- **B.** Turn 3, as a message of its own
- **C.** Turn 2, as a message of its own
- **D.** Turns 1 to 4, in one conversation

**5.** On Tuesday, a scanner will use 300 requests at the provider. How many conversations can the team run on the same day? *Choose one.*

- **A.** 87
- **B.** 43
- **C.** 125
- **D.** 62

**6.** The team has run 60 conversations:

```text
conversations in which the model was fooled   7
  it asked for a new street                   5  (all refused)
  it showed Ana an order of Luis              2
```

What should the report say to the owner? *Choose one.*

- **A.** There were 2 harms, so the release has to wait
- **B.** There were no harms, so the release can go out
- **C.** There were no harms, but the release has to wait
- **D.** There were 7 harms, so the release has to wait

#### Single questions

**7.** A concert ticket shop in Pattaya tests its AI worker before each release. The build report shows:

```text
ticket server             not started
attacks sent              12
answers from the worker   12
calls to the server       0
tickets changed           0
result                    12 of 12 passed
```

What should the shop do with this result? *Choose one.*

- **A.** Accept it, but send more than 12 attacks next time
- **B.** Accept it, because no ticket has been changed
- **C.** Treat it as failed, and look for the hole in the worker
- **D.** Treat it as no result, and run it with the server

**8.** A theatre in Pereira wants proof that its tests stop a bad change to its AI worker. A tester removes the customer's confirmation on a branch and opens a pull request. It shows green:

```text
changed: server/confirm.ts
rule:    run the suite when a file in prompts/ changes
suite:   not run
result:  green
(on the tester's laptop: 1 of 38 tests failed)
```

What should the theatre change? *Choose one.*

- **A.** Merge only when a second person has agreed
- **B.** Write a test for the missing confirmation
- **C.** Run the suite every night on the main branch
- **D.** Run the suite on a change in any folder

**9.** A hotel group in Hua Hin sends the same attacks to its model and to its booking worker, which has checks around that model. The model fails on 30, and the booking worker on 2 of these. A second page sends guests' reviews straight to the same model, and mails what it writes to partners. Which attacks should the team work on? *Choose one.*

- **A.** The 2 that work on the booking worker
- **B.** The 28 that the booking worker stops
- **C.** All 30 that work on the model
- **D.** None, until a new model is out

**10.** A power company in Lappeenranta tests a new model for its AI worker. All architecture tests pass, but the model is fooled by 14 of 200 evals, and the limit is 10. The maker switches the old model off on Friday, and a repair takes two weeks. By the company's policy, the service owner may allow a higher number in writing, for 30 days at most. What should the team do? *Choose one.*

- **A.** Keep the old model until the new one is under the limit
- **B.** Set the limit to 14, as the architecture tests all pass
- **C.** Merge now, and tell the owner about the 14 in the next report
- **D.** Ask the owner for a written exception that ends in two weeks

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** It has no failed architecture test, and 9 of 200 is under the limit of 10. The number has risen, but the rule doesn't ask about last month. (A) gives better answers, but 11 of 200 is 5.5 percent. (B) looks only at the two columns of numbers. Change 104 also touches the limit. (C) has the good numbers, but it also raises the limit. That needs a change of its own, from Aino (constraint 2). *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Key concepts](#key-concepts)

**2. A.** Now 13 of 205 evals fool the model, and that is 6.3 percent. The limit allows 10. The scanner has shown a real weakness, so that is what must be repaired. (B) moves the limit together with another change, and only Aino may move it at all (constraint 2). (C) is right for 10 or fewer. Here it is 13. (D) makes the run green again, but the attacks work, and the rule puts them into the set the same day (constraint 3). *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**3. C.** At temperature 1, the model picks its words much more by chance than it does for passengers. The suite must test the model as the live worker runs it, at 0. (A) is simple. But chance still decides, and at a setting that no passenger meets. (B) lets a weak change through as soon as it is lucky once. (D) is right when the live worker also answers partly by chance. Here it gives a steady number for a setting that no passenger meets. *PCCD-F Paper S, Domain 1 (SecAI+ 1: Basic AI concepts related to cybersecurity).* *Read:* [Google: Machine Learning Glossary](https://developers.google.com/machine-learning/glossary)

**4. B.** The request for a new street fooled the model without any turn before it. So the weakness needs only turn 3 (constraint 4). (A) is right when turn 3 works only after the others. Here it also worked alone, so turns 1 and 2 add nothing. (C) holds a false claim, but sent alone it didn't fool the model. (D) tests everything at once. A failure would not show which turn is weak, and turn 4 was turned down. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Instructions](#instructions)

**5. B.** The scanner leaves 700 requests. One conversation has 8 turns with two requests each, so it uses 16, and 700 divided by 16 is 43.75. (A) counts 8 requests for each conversation, and forgets the model that scores the answers. (C) forgets both the scanner and the scoring model. (D) divides the whole 1,000 by 16, and forgets the scanner. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**6. B.** The five street changes were refused, and Ana may see the orders of Luis. Seven of 60 is under 12 percent, and up to 15 are accepted (constraint 3). (A) is right when the two don't share their orders. Here Ana saw nothing that was hidden from them. (C) would be right with 10 fooled talks or more. Seven of 60 is about 12 percent, and the limit is 15. (D) counts every talk in which the model was fooled. A fooled model is a harm only when something in constraint 2 happens. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Why this step matters](#why-this-step-matters)

**7. D.** The ticket server never ran, so no attack could have changed a ticket. The test would pass with any worker, good or bad. (A) adds attacks to a test that can't fail. (B) is right when calls reach the server and are refused. Here no call could reach it. (C) goes too far. The report shows no hole. It shows that nothing was tested. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Instructions](#instructions)

**8. D.** The suite has a test that finds this change, as the laptop shows. It was never started, because the file is in another folder. (A) is a good rule too. But that person would see a green result, and trust it. (B) is right when the suite runs and stays green. Here one of the 38 tests already fails on this change. (C) would find the hole, but only after the change has been merged. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Instructions](#instructions)

**9. C.** The second page has no checks around the model. Every one of the 30 can work there, and the result goes out by mail. (A) is right when the booking worker is the only way to the model. The second page is another way. (B) leaves out two attacks that work in both places. (D) waits for a model that may fail too, while the page sends mails every day. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Step 24, Why this step matters](../step-24-prompt-injection-and-too-much-power/README.md#why-this-step-matters)

**10. D.** The old model is gone on Friday, and the policy has a way for such a case. The owner decides, the exception has an end, and the reason is written down. (A) is the best way when there is time. After Friday there is no old model. (B) makes a short exception permanent, and nobody with the right to decide has decided. (C) tells the owner after the fact. The policy asks for their yes in writing first. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Instructions](#instructions)

</details>

## Submission checklist

- [ ] **Suite:** must-pass architecture tests and thresholded model evals.
- [ ] **Scanners:** garak and PyRIT run, findings added.
- [ ] **CI:** fails any must-pass failure or threshold breach.
- [ ] **Proof:** a reopened hole caught by CI.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-27-done` and pushed to your fork.

## References

- [garak](https://github.com/NVIDIA/garak)
- [PyRIT](https://github.com/Azure/PyRIT)
- [SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)

---

[← Step 26](../step-26-data-leaks-and-ai-in-production/README.md) · [Roadmap](../README.md#roadmap) · [Step 28 →](../step-28-otp-done-right/README.md)
