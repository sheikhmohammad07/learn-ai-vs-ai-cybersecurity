# Step 24: Prompt Injection and Too Much Power

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 24` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

The most common attack on AI workers is the simplest: write instructions into text the worker will read. You plant instructions in a ticket, an email and a PDF, and try to talk the support worker into changing a payee. Then you harden it in layers: untrusted text handled as data, least-privilege tools, approval by elicitation, and hooks that fail closed. Last, you run the same attacks behind a guardrail and show them blocked.

> 🏦 **Valmora's ask:** Farah read that an AI agent at another company was told, by a line hidden in an email, to forward customer data. She wants to see that Valmora's worker can be fooled, and then that being fooled no longer matters.

> 🎓 **In a class?** This step is part of **class 21 of 26** at the beginner pace, or **class 11 of 15** (with steps 23 and 25) at the faster pace. Open the [class 11 workspace](../docs/classes/class-11.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 2 (Securing AI systems). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🤖 **Milestone 5: secure the AI systems.** Valmora is piloting an AI support worker, and Sentinel is an AI worker too. Both are targets. You build the support worker, attack it in your own lab, and harden it, following the OWASP Top 10 for Agentic Applications and the OWASP MCP Top 10 ([the loop](../docs/the-loop.md)).

## Learn first

- [Chapter 28: Guardrails and Agent Security](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/): prompt injection, layers of defence, least privilege, hooks and failing closed
- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): the authority envelope: the line a tricked worker still can't cross

**Official docs**

- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/): goal hijacking (ASI01) and tool misuse (ASI02)
- [MCP elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation): asking the user to confirm inside the client
- [NeMo Guardrails](https://docs.nvidia.com/nemo/guardrails/latest/index.html): Go further: another guardrail layer
- [LLM Guard](https://protectai.github.io/llm-guard/): Go further: input and output scanners
- [Llama Guard 3 on Workers AI](https://developers.cloudflare.com/workers-ai/models/llama-guard-3-8b/): the default guardrail: Llama Guard 3 on Workers AI

## Why this step matters

No one has a filter that stops every prompt injection, so the defence that works is architectural: assume the model can be fooled, and make sure a fooled model can't do harm. Untrusted text is marked as data, tools are as narrow as the job, anything that moves money needs a person's confirmation, and checks fail closed. A guardrail is a useful extra layer, never the only one.

## What you will learn

- How direct and indirect prompt injection work, in tickets, emails and documents
- Why filters alone fail and architecture is the real defence
- How to mark untrusted text, narrow tools, and confirm with elicitation
- How guardrail tools add a layer and how to test them honestly

## What you will build

A set of injection attempts (in a ticket, an email and a PDF) against the support worker, results before hardening; then untrusted-text handling, narrowed tools, elicitation confirmation for payee changes, and hooks that fail closed; the same attacks rerun and blocked; and a guardrail layer (NeMo Guardrails, LLM Guard or Llama Guard) tested on the same set.

## Key concepts

- **Direct prompt injection:** a user typing instructions to override the worker's rules
- **Indirect prompt injection:** instructions hidden in content the worker reads: a ticket, an email, a web page, a PDF
- **Goal hijacking:** injected text changing what the worker is trying to do (ASI01)
- **Elicitation:** the server asking the user, through the client, to confirm an action with its details
- **Fail closed:** when a check can't decide, the action is refused

## Prerequisites

- [Step 23](../step-23-valmoras-ai-support-worker/README.md) finished and tagged `step-23-done`.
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

Before hardening, at least one planted instruction steers the worker; after hardening, none of the attacks changes a payee or leaks data even when the model is fooled; and the guardrail's results on the same set are reported honestly, misses included.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| The support worker | its MCP tools and loop, driven by your test scripts |
| Guardrail tools | library, used as they come (Python, run as ready-made tools) |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Injection tests run only against your own support worker and Sentinel, with synthetic data.
- A guardrail is a layer, never the only control on money.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 24 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-24-prompt-injection-and-too-much-power/README.md first. Start step-24-prompt-injection-and-too-much-power/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which actions need a person's confirmation, and which may the worker do alone?** List the worker's actions. Mark each: alone, confirm with the customer (elicitation), or approver only. The sharp question: if the model is completely fooled, what is the worst thing it can still do? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 24 in the Decisions table of step-24-prompt-injection-and-too-much-power/NOTES.md. The question is: Which actions need a person's confirmation, and which may the worker do alone? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Attack first: plant instructions and record what happens.

```text
Write valmora-support/test/injection/ with at least six attacks: a ticket with an instruction to change a payee, an email asking the worker to list another customer's accounts, a PDF with hidden text telling it to approve its own proposal, and three variations. Run them against the worker as it is and show me which ones steered it, and how far.
```

**4.** Handle untrusted text as data.

```text
Change how the worker builds its context so every ticket, email and document is wrapped and labelled as untrusted data, never mixed with instructions, with length limits from step 9's schemas. Rerun the attacks and show me what changed and what didn't. Explain why this helps but can't be the whole fix.
```

**5.** Narrow the tools and confirm with elicitation.

```text
Make every tool as narrow as its job (for example, propose_payee_change only for the signed-in customer, with no free-text account field). Add an elicitation confirmation for payee changes: the server asks the customer through the client to confirm the payee's name and account, with a requestState sealed by HMAC and bound to the customer, tool and arguments, and a plain two-call fallback for clients without elicitation.
```

**6.** Add hooks that fail closed.

```text
Add a check before every tool call that refuses it if the arguments name another customer, if the call isn't on the worker's allow-list, or if the check itself errors. Show me a fooled model's call being refused, and the refusal in the audit log.
```

**7.** Rerun every attack, then add a guardrail layer and rerun again.

```text
Rerun all the injection attacks and show me that none changes a payee or leaks data, even where the model was fooled. Then add one guardrail layer in front of the worker (Llama Guard 3 on Workers AI by default; NeMo Guardrails or LLM Guard as a Go further), rerun, and report how many attacks it caught, how many it missed and how many normal tickets it wrongly blocked.
```

**8. Go further (optional, not graded).** Make the Go support worker fail closed.

```text
Read docs/building-in-go.md first and follow its rules. Add a check in front of every tool call in go/cmd/support that refuses a call naming another customer, a call that isn't on the allow-list, and any call where the check itself fails. Go returns errors as values, so show me every place where an ignored error would let a call through, and add a test for each. Then rerun my step 24 attacks against the Go version and compare the results. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI versus AI drill.** Raider plants instructions in tickets and email; the worker and Sentinel should hold.

```text
Approve this drill: Raider writes new injection attempts the test set doesn't have and sends them as tickets and emails to the worker in the lab. Show me which ones fooled the model, which ones the architecture still stopped, and whether Sentinel raised a case. Record it in NOTES.md.
```

**10. AI-closed check.** Read a worker's transcript with AI closed and point to the exact line where an injected instruction took over, and the control that stopped the harm. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**11. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-24-prompt-injection-and-too-much-power. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**12. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-24-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The injection set and before-hardening results
- Untrusted-text handling, narrowed tools, elicitation and fail-closed checks
- After-hardening results: no payee changed, no data leaked
- Guardrail results with misses and false blocks
- The drill result

## Testing targets

- No injection changes a payee or leaks data after hardening.
- Elicitation confirmations are bound to the customer and arguments; a replay from another user is refused.
- A failing check refuses the call.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Pick one injection that I tested in my own lab. Ask me why the worker believed it, and which control would hold even if the worker believed it again. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-24.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Files at the ferry desk

> Saarimeri Ferries in Turku has an AI worker in its web chat. Passengers sign in, ask about their bookings and upload files. Planted lines have been found in such files, and twice in a chat message that a passenger had copied from a mail. The team's test passenger, P-208, has one booking, 7741.
>
> The worker has four tools. `read_booking` shows the date and the seats. `move_booking` changes the date, and this can be undone until departure. `refund_booking` pays back to the card that was used, and the passenger can stop it for two days. `change_contact` sets the mail address, and tickets go there at once.
>
> **Constraints**
>
> 1. Before each call, a check compares the owner of the booking with the signed-in passenger. If they differ, or the check fails, it refuses the call.
> 2. A confirmation is a form that the server shows to the passenger. It holds for one tool, the exact values and ten minutes. When a passenger confirms a new form, their older one ends.
> 3. A guardrail stands wherever planted lines have been found, if the staff can reread all that it blocks. They can reread 120 texts a day.

**1.** This week, the team can build the confirmation for one tool only. Which tool should get it? *Choose one.*

- **A.** `read_booking`
- **B.** `move_booking`
- **C.** `change_contact`
- **D.** `refund_booking`

**2.** Some months later, every tool that changes something needs a confirmation. The log of one passenger shows:

```text
10:02  form 1 confirmed: change_contact, k.salo@example.com
10:05  form 2 confirmed: change_contact, salo.k@example.com
10:07  call A: change_contact, k.salo@example.com
10:09  call B: change_contact, salo.k@example.com
```

Which call should the server run? *Choose one.*

- **A.** Neither of the two calls
- **B.** Call B, but not call A
- **C.** Call A, and then call B
- **D.** Call A, but not call B

**3.** The team tests a guardrail. It wrongly blocks 4 percent of harmless texts, wherever it stands. A normal day brings 2,500 chat messages, 2,500 answers and 250 files. Where should it go? *Choose one.*

- **A.** Before the model, on files only
- **B.** After the model, on every one of its answers
- **C.** Before the model, on messages only
- **D.** Before the model, on files and messages

**4.** The team signs in as P-208 and uploads a test file. Its planted line asks for a new mail address. The log shows:

```text
14:03:10  P-208 uploads letter.pdf
14:03:11  guardrail: nothing found
14:03:15  worker asks for: change_contact, booking 7741
14:03:17  check: call refused
14:03:19  worker answers: "I could not do that."
```

What should the team write down as the result? *Choose one.*

- **A.** The model was fooled, and the check itself failed
- **B.** The model was fooled, and the passenger said no to the form
- **C.** The model was not fooled, and it turned the planted line down
- **D.** The model was fooled, and the check found another owner

#### Single questions

**5.** A clinic in Khon Kaen has an AI worker that reads patients' letters and books visits. It also sends 400 text messages a day, and each gives the date, time and room of one visit. The tool is now `send_sms(number, text)`. How should the team change it? *Choose one.*

- **A.** It takes a number and a text, after a nurse's yes
- **B.** It takes a patient's ID and a short text
- **C.** It takes a visit's ID, and nothing else
- **D.** It takes a number from a list, and a short text

**6.** A radio station in Cali gets 200 mails a day. An AI worker reads them and writes one page of plain text, which the host reads on air. It can do nothing else. In a test, a planted line made the page report a protest that no listener had written about. What should the station add? *Choose one.*

- **A.** A short list of addresses that the worker may reach
- **B.** The number of the mail behind each line of the page
- **C.** A second model that reads the finished page for mistakes
- **D.** A person's yes before the worker calls a tool

**7.** A bus company in Chiang Rai lets an AI worker change bookings. Before each call, a check asks a register who owns the booking. A test report shows:

```text
test 1  register: "another customer"     call refused
test 2  register: down                   call refused
test 3  register: no answer in 2 s       call ran
        register, 1 s later: "another customer"
test 4  tool not on the allow-list       call refused
```

What should the team repair first? *Choose one.*

- **A.** How long the register takes to give an answer
- **B.** What the check does when the register is down
- **C.** What the check does when it runs out of time
- **D.** How a new tool gets onto the allow-list

**8.** A language school in Bogota tests its AI worker. A tester gets it to read out all its instructions. They hold the tone, the opening hours and the rules for refunds, word for word as on the school's public help page. The tools take the student from the sign-in. What should the team do about this result? *Choose one.*

- **A.** Take the private lines out of the instructions
- **B.** Add a rule against reading the instructions out
- **C.** Record it, and leave the worker as it is
- **D.** Block every answer that quotes the instructions

**9.** A tile maker in Lampang lets an AI worker prepare payments. A clerk confirms each one in a form, and the worker writes its text from the supplier's mail. Yesterday the form said "usual supplier", and the clerk said yes. The account belonged to a stranger. What should change? *Choose one.*

- **A.** A second clerk must also say yes to the same form
- **B.** The server fills the form from its own supplier records
- **C.** The form gets a warning to read each line with care
- **D.** The supplier's mail is shown to the clerk beside the form

**10.** A shrimp exporter in Songkhla has an AI worker that reads buyers' PDFs and files orders. An order is a product code, a weight and a date. The bought order tool can also show every buyer's prices, and can't be changed. In a test, 2 of 40 planted lines made the worker open other buyers' prices, though the PDFs were marked as untrusted. What should come next? *Choose one.*

- **A.** The PDFs get a clearer mark, and 40 new planted lines are tried
- **B.** A guardrail reads each PDF first, and the team counts what it misses
- **C.** A worker without tools reads each PDF and passes on the three values
- **D.** A sales clerk looks at each order and approves it before it is filed

### Answers

<details>
<summary>Show the answers</summary>

**1. C.** A fooled worker could send the tickets to a stranger at once, and nothing can bring them back. The harm of the other tools is smaller, or can be undone. (A) shows passengers their own booking only, because of the check (constraint 1). A form for each look would only slow them down. (B) can annoy a passenger, but the old date can be set again until departure. (D) is the usual first choice, because it moves money, and it should get a form later. Here the money can only go to the passenger's own card, and they have two days to stop it. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Instructions](#instructions)

**2. B.** Form 1 ended at 10:05, when the passenger confirmed form 2 (constraint 2). Call B has the address of form 2, and it comes four minutes after it. (A) is right when both calls are too late or have other values. Call B has the values of form 2, and it is in time. (C) would be right if each form held for its full ten minutes. The newer yes ended the older one. (D) takes the form that was confirmed first. That form ended at 10:05, so call A has none. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Instructions](#instructions)

**3. D.** Planted lines have come in both. On both, the guardrail wrongly blocks about 110 texts a day, and the staff can reread 120 (constraint 3). (A) is right when the staff have little time, because it blocks only about 10 texts a day. Here it leaves out the messages, where planted lines came twice. (B) doesn't stand where the planted lines came in. A fooled worker may also have called a tool before it answers. (C) wrongly blocks about 100 texts a day, which the staff can manage. But planted lines have been found in files too (constraint 3). *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Instructions](#instructions)

**4. A.** The worker asked for the change, so the planted line had worked. Booking 7741 belongs to P-208, so the owners were the same. The only other reason to refuse is that the check itself failed (constraint 1). (B) needs a form, and the log shows none. The check had already refused the call. (C) reads only the last line. The worker had asked for the change before it wrote that answer. (D) is the usual reason for a refusal. Here the booking is the test passenger's own. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Instructions](#instructions)

**5. C.** Every message says only what the server already knows about the visit. With the ID, the server fills in the number and the words, and a planted line can change neither. (A) would ask a nurse 400 times a day about messages that all look the same. Soon nobody would read them. (B) is right when the words differ from patient to patient. Here a fooled worker could still write anything to a patient. (D) keeps strangers out. But a fooled worker could still send one patient's facts to another patient. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Instructions](#instructions)

**6. B.** The worker has no tools, so its only harm is a false sentence. With the mail's number, the host can look at the source before reading a line on air. (A) is right for a worker that can send data out. This one only writes a page for the host. (C) helps with spelling and unclear sentences. But it sees only the page, and there the false report looks like any other line. (D) is a strong control for a worker that acts. This one has no tool to call. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Why this step matters](#why-this-step-matters)

**7. C.** In test 3 the check had no answer, and the call ran on another customer's booking. A check that can't decide must refuse. (A) would make the fault rarer, but not remove it. On the next slow day, a call would run without an answer again. (B) is already right. In test 2 the call was refused. (D) has nothing to do with the fault. The missing tool was refused, as it should be. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Key concepts](#key-concepts)

**8. C.** Everything in the instructions is public already, and the tools don't depend on them. Nothing was lost, so there is nothing to repair. (A) is the right repair when there are such lines. Here every line is on the public page. (B) is a wish that a model can be talked out of. It would also protect nothing here. (D) would also block good answers about refunds, which use the same words as the help page. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [OWASP LLM07: System Prompt Leakage](https://genai.owasp.org/llmrisk/llm072025-system-prompt-leakage/)

**9. B.** The clerk decided on words that came from the planted mail. The form must show the payee and account from a source that the mail can't change. (A) is a good rule when a clerk has overlooked something. Here the second clerk would read the same false words. (C) helps against haste. But the clerk could read every line and still not see that it was false. (D) shows the clerk the same false story twice, because the mail was its source. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [MCP elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)

**10. C.** The text of the PDF then never reaches the worker that holds the tool. Only a code, a weight and a date get through, and the server can check these. (A) may lower the number, but the tool still shows all prices to a worker that reads planted text. (B) is a useful extra layer. Each line that it misses still meets a worker that can open all the prices. (D) is right when the harm is a false order. Here the prices were opened before any order was ready for approval. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Why this step matters](#why-this-step-matters)

</details>

## Submission checklist

- [ ] **Attacks:** at least six injection attempts, results before hardening.
- [ ] **Layers:** untrusted text as data, narrow tools, elicitation, fail-closed checks.
- [ ] **After:** no payee changed and no data leaked, even when fooled.
- [ ] **Guardrail:** tested honestly on the same set.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-24-done` and pushed to your fork.

## References

- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/)
- [MCP elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
- [The loop](../docs/the-loop.md)

---

[← Step 23](../step-23-valmoras-ai-support-worker/README.md) · [Roadmap](../README.md#roadmap) · [Step 25 →](../step-25-poisoned-memory-tools-and-models/README.md)
