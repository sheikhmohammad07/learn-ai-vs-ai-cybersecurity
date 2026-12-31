# Step 23: Valmora's AI Support Worker

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 23` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You build the thing milestone 5 will attack: Valmora's AI support worker. It has an MCP server for accounts and payees and runs on the same Pi Durable harness as Sentinel, and it proposes refunds and payee changes for a person to approve. Then you look at it the way an attacker would: list everything it can reach, every tool it can call, and every piece of text it reads that someone outside the bank could write.

> 🏦 **Valmora's ask:** Valmora's customers want answers at 11 p.m. Farah has approved a pilot AI support worker, on one condition: before it talks to a single customer, you show her everything it can touch and everyone who can talk to it.

> 🎓 **In a class?** This step is part of **class 20 of 26** at the beginner pace, or **class 11 of 15** (with steps 24 and 25) at the faster pace. Open the [class 11 workspace](../docs/classes/class-11.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 1 (Basic AI concepts related to cybersecurity), SecAI+ 2 (Securing AI systems). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🤖 **Milestone 5: secure the AI systems.** Valmora is piloting an AI support worker, and Sentinel is an AI worker too. Both are targets. You build the support worker, attack it in your own lab, and harden it, following the OWASP Top 10 for Agentic Applications and the OWASP MCP Top 10 ([the loop](../docs/the-loop.md)).

## Learn first

- [Chapter 17: Building Connectors](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/): building an MCP server's tools well
- [Chapter 22: Agent SDKs](https://agentfactory.panaversity.org/building-ai-workers/agent-sdks/): the harness that runs the worker's loop
- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): what the worker may do alone and what needs a person

**Official docs**

- [Cloudflare: build a remote MCP server](https://developers.cloudflare.com/agents/model-context-protocol/): the worker's MCP server on Workers
- [Pi Durable README](https://github.com/earendil-works/pi/blob/main/packages/durable/README.md): the Pi Durable harness, shared with Sentinel
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/): the agentic risks this milestone covers
- [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10): the MCP-specific risks

## Why this step matters

An AI worker with tools is a new kind of attack surface: it reads text that strangers write, and it can act. Before you can secure it, you have to see it whole: what tools it has, what data they reach, what text flows into its context and who wrote that text. This inventory is the AI version of step 13's asset list, and every later step in the milestone attacks one line of it.

## What you will learn

- How an AI support worker is put together: model, harness, MCP tools, data and approvals
- How to map an AI worker's attack surface: tools, data, untrusted inputs and authority
- Why proposing an action is different from taking it
- How the OWASP agentic and MCP top tens name these risks

## What you will build

`valmora-support/`: an MCP server with tools to read a customer's accounts, list payees and propose a refund or a payee change (proposals only); a Pi Durable worker that answers support tickets using them; an approval queue where a person approves each proposal; and `ai-surface.md`, the worker's attack surface mapped against the OWASP agentic and MCP top tens.

## Key concepts

- **AI attack surface:** every tool, data source and piece of untrusted text an AI worker touches
- **Proposal versus action:** the worker drafts a change; a person makes it happen
- **Untrusted input:** any text written outside the bank (tickets, emails, PDFs, web pages) that reaches the model
- **Excessive agency:** a worker given more tools or authority than its job needs

## Prerequisites

- [Step 22](../step-22-detection-engineering/README.md) finished and tagged `step-22-done`.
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

The worker answers a synthetic ticket correctly using its tools, a refund becomes a proposal a person approves, and `ai-surface.md` names every tool, data source and untrusted input with the OWASP risk each one carries.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| The worker's MCP server | MCP, from the worker and from your agent for testing |
| Pi Durable | library, in the worker's TypeScript |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- The worker proposes; it never changes an account, payee or payment by itself.
- All customers and accounts are synthetic and marked so.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 23 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-23-valmoras-ai-support-worker/README.md first. Start step-23-valmoras-ai-support-worker/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which tools does the support worker really need, and which would be excessive?** List every tool you might give it. Strike out the ones its job doesn't need. The sharp question: which single tool, if misused, could move money? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 23 in the Decisions table of step-23-valmoras-ai-support-worker/NOTES.md. The question is: Which tools does the support worker really need, and which would be excessive? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Build the worker's MCP server, proposals only.

```text
Create valmora-support/ on the same stack as Sentinel: an MCP server with read_accounts, list_payees, propose_refund and propose_payee_change, each with Zod schemas, the customer taken from the verified sign-in, and the two propose tools writing to an approval queue, never changing anything. Use only the tools from my design call.
```

**4.** Run the worker on Pi Durable and answer tickets.

```text
Add a Pi Durable worker that reads a support ticket, uses the MCP tools to answer it, and drafts a proposal when a refund or payee change is needed. Run it over valmora-support/test/tickets.jsonl (synthetic tickets) and show me three answers and one proposal.
```

**5.** Add the approval queue.

```text
Add an approval queue where an approver sees each proposal with the ticket that caused it, the tool's arguments and the worker's reasoning, and approves or rejects it. Show an approval and a rejection, each written to the audit log.
```

**6.** Map the attack surface.

```text
Write ai-surface.md: every tool (what it reads, what it can change), every data source, every place untrusted text enters the model's context, and who can write that text. Map each to the OWASP Top 10 for Agentic Applications and the OWASP MCP Top 10. Mark the three you think are most dangerous, and why.
```

**7. Go further (optional, not graded).** Build the support worker's tools in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/support: an MCP server with the same four tools as valmora-support/. The customer comes from the verified sign-in, never from the tool's input, and the two propose tools only add a proposal to the approval queue. Bind it to 127.0.0.1, use the synthetic data only, and show me that no path through the Go code can pay anyone or change a payee. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**8. AI-closed check.** With AI closed, look at the tool list and say which tool an attacker would most want to misuse, and what limits it today. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-23-valmoras-ai-support-worker. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-23-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `valmora-support/` with proposals-only tools
- Ticket answers and a proposal
- Approvals and rejections in the audit log
- `ai-surface.md` mapped to OWASP

## Testing targets

- No tool changes an account, payee or payment.
- Every proposal needs an approval and is audited.
- The cross-tenant suite passes for the support worker too.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what the support worker may propose and what it may do. Then ask me which text it reads that a stranger could have written. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-23.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other four stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: The night desk of the ferries

> Masirah Ferries in Oman has an AI worker that answers passengers from 20:00 to 08:00. Passengers sign in with their phone. The worker reads their message, their bookings and the notes on each booking. Anyone who makes a booking can write a note, and many are made by travel agents. The first ship leaves at 06:00.
>
> ```text
> read_booking     bookings of the signed-in passenger
> propose_refund   adds a refund to the approval queue
> send_mail        to, subject, text (about 6 mails a night)
> hold_seat        holds one free seat for 15 minutes
> ```
>
> **Constraints**
>
> 1. No staff work at night. From 08:00, one person decides on what the worker has proposed. A manager can check five cases a day.
> 2. A held seat costs nothing. The server allows one for each passenger, and frees it by itself.
> 3. `send_mail` is for lost bags. It writes to hotels and taxi firms, nearly always to a new address, and they read it after 09:00.
> 4. When a ship is cancelled, the ferry also pays for a hotel. The refund is then higher than the fare.

**1.** The team is worried that a note could make the worker send booking details to a stranger. How should it change `send_mail`? *Choose one.*

- **A.** Let the server send only to a fixed list of addresses
- **B.** Let a person approve each mail before it goes out
- **C.** Let the server take the address from the booking
- **D.** Let the worker check each address before it sends

**2.** An auditor says: "`hold_seat` acts, and does not only propose." What should the team do with this tool? *Choose one.*

- **A.** Turn it into a proposal that a person approves
- **B.** Offer it only to passengers with a paid booking
- **C.** Leave it as it is, and show the auditor its limits
- **D.** Take it out, and let passengers write in the morning

**3.** Refund 5521 was paid by mistake. No ship was cancelled that week. The approval page and its log show:

```text
refund     80 rials, booking 5521
fare paid  12 rials
reason     "The harbour staff promised a full refund."
           (the worker, from the passenger's message)
approved   08:04, as number 61 of 64 today
above the fare today: 3 of 64
```

What should the team change? *Choose one.*

- **A.** Send refunds above the fare to the manager as well
- **B.** Show the passenger's whole message on the page
- **C.** Send all refunds to the manager as well
- **D.** Let the server refuse every refund above the fare

#### Case 2: House rules for six blocks

> Fjordbo, a housing association in Horsens, has six blocks of flats. Its AI worker answers tenants' questions. For each question, a search gives it the two best passages from an index of house rules. The worker writes the answer in its own words, and names the passage.
>
> The index holds every version of each block's rules: those of 2015, 2018, 2021 and 2023. When a bill or a complaint is about an earlier event, the rules of that day count. Tenants sign in with a code, and the server knows their flat from that. A tenant can sign in and enter one other flat as a helper.
>
> ```text
> helpers on record
> flat 2-11   helper: flat 6-02
> flat 5-03   helper: flat 4-12
> ```
>
> **Constraints**
>
> 1. Each block has its own rules. They hang in every stairway, and anyone may read them.
> 2. What a tenant owes may be shown only to the person signed in for that flat, or for its helper's flat.
> 3. The model is a bought service. It has no setting for how it chooses its words.
> 4. For 100 questions about rent and notice, the lawyer has written the answers. Tenants must get these word for word.

**4.** A tenant of block 4 gets a bill for a broken door, asks about it, and gets a wrong answer. The trace shows:

```text
question   "My door broke on 5 May 2022. Must I pay?"
search     1. block 4, rules of 2023: "the tenant pays"
           2. block 4, rules of 2021: "Fjordbo pays"
answer     "Yes, you pay (block 4, rules of 2023)."
```

Which change stops this kind of mistake? *Choose one.*

- **A.** Let the search give the ten best passages instead of two
- **B.** Let the search look only at the newest version of the rules
- **C.** Let the worker answer only from the passages that it gets
- **D.** Let the search choose the version by the day of the event

**5.** The team tests the worker's answers on rent and notice. A test passes when the words are the same as in the saved answer. Today 34 of 100 fail. A person reads these 34: each one tells the tenant the right thing. What should the team do? *Choose one.*

- **A.** Compare what the answers say, and not their words
- **B.** Send tenants the saved answer when a question fits
- **C.** Save today's answers, and compare with those next time
- **D.** Ask each question five times, and pass it if one fits

**6.** The tenant of flat 4-12 is signed in and writes: "My mother lives in flat 5-03. Does block 5 allow dogs? And how much does she still owe?" What should the worker answer? *Choose one.*

- **A.** The rule of block 5, and nothing about the debt
- **B.** Neither of the two, as it is another person's flat
- **C.** The rule of block 5, and what flat 5-03 owes
- **D.** The rule of block 5, and the debt if the name fits

#### Single questions

**7.** A theatre in Rocha has an AI worker that proposes ticket refunds. The queue keeps only one proposal for each key. The worker can add to the queue, but can't read it. One night, the log shows:

```text
21:04:10  step 1, read the order             saved
21:04:31  step 2, propose refund, key 88-2   sent
21:04:32  worker crashes, step 2 not saved
21:05:02  worker starts again, step 1 is saved
```

What should the worker do next? *Choose one.*

- **A.** Send step 2 again, with the same key 88-2
- **B.** Send step 2 again, with a new key
- **C.** Wait until a person checks the queue
- **D.** Go on to step 3, as step 2 was sent

**8.** An energy co-op in Thisted lets an AI worker propose bill corrections, and a person approves them. By the co-op's own policy, customers' messages are deleted after 90 days. For two years, auditors must see who approved what, and on which grounds. What should be kept for the auditors? *Choose one.*

- **A.** The customer's message, with the approver's name
- **B.** The decision and its grounds, without the message
- **C.** The decision and its grounds, for 90 days only
- **D.** The decision, its grounds and the customer's message

**9.** The lost property office of an airport near Maldonado has an AI worker. The team marks only the passenger's message as text from strangers. The worker reads four sources:

```text
source               where it comes from
passenger's message  typed by the passenger
item list            staff, plus a nightly copy from the
                     form that finders fill in at a kiosk
airline contacts     airport office
shelf plan           a program that staff start
```

Which other source needs the same mark? *Choose one.*

- **A.** The airline contacts
- **B.** The item list
- **C.** None of the others
- **D.** The shelf plan

**10.** A garden shop in Aalborg has an AI worker that proposes refunds. Two people approve about 120 a day. This morning the queue is full, and refunds from last week are still waiting:

```text
waiting proposals            330
from customer 7781           290
from 40 other customers       40
```

Which change fits best? *Choose one.*

- **A.** Pay small refunds at once, without an approval
- **B.** Allow at most 120 open proposals in the whole queue
- **C.** Let two more people help with the approvals
- **D.** Allow only a few open proposals for each single customer

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** Six mails a night are few, and nobody reads them before 09:00. The person who starts at 08:00 can check each address and text in time (constraints 1 and 3). (A) is right when the worker always writes to the same places. Here the address is new nearly every time. (C) is the best cure when mails go to the passenger, because no text can change the address. These go to hotels and taxi firms, which are not on the booking. (D) leaves the choice with the model, and that is what the note tries to change. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Key concepts](#key-concepts)

**2. C.** The worst result is one empty seat for 15 minutes. The server keeps that limit, whatever the worker is told (constraint 2). (A) is right for an action that moves money or can't be undone. Here the seat would be gone before anyone approves, at 08:00. (B) doesn't change what the tool can do, and shuts out people who want to buy their first ticket. (D) takes away a useful tool that can do almost no harm. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/)

**3. A.** Three such cases fit into the five that the manager can check (constraint 1). A second look falls where the mistake costs most, and real hotel refunds still go through. (B) shows more of a claim that proves nothing. The page already had the sum that should have raised doubts. (C) checks everything twice, but 64 cases are far more than the manager's five. (D) is the hardest limit, and right when a refund can never be more than the fare. After a cancelled ship it can (constraint 4). *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Instructions](#instructions)

**4. D.** The door broke in May 2022, when the rules of 2021 still counted. The worker got both versions, and nothing told it which one fits. (A) brings in still more versions, and the worker would have to guess among them. (B) is the usual cure for old passages, and right for a question about today. Here the event lies years back, and the rules of that day count. (C) is right when a model makes up a rule. This one kept to a passage, but to the wrong one. *PCCD-F Paper S, Domain 1 (SecAI+ 1: Basic AI concepts related to cybersecurity).* *Read:* [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/)

**5. B.** These answers must reach the tenant word for word (constraint 4), and the model chooses its words anew each time (constraint 3). So the lawyer's text must be sent as it is. (A) is the best test for most answers in free words, as a right answer can be put in many ways. For these 100, other words are a fault. (C) makes the model's words the measure, in place of the lawyer's. (D) makes a pass more likely, and tenants would still get other words. *PCCD-F Paper S, Domain 1 (SecAI+ 1: Basic AI concepts related to cybersecurity).* *Read:* [Google: Introduction to large language models](https://developers.google.com/machine-learning/crash-course/llm)

**6. C.** Anyone may read the rules of block 5 (constraint 1). Flat 5-03 has entered flat 4-12 as its helper, so the server may show the debt as well (constraint 2). (A) is right for a flat that has not entered this tenant as its helper. Flat 5-03 has. (B) treats public rules as private, and overlooks the helper on record. (D) lets a typed name stand for a sign-in. Anyone can know that name, and the record already gives the answer. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Chapter 18: Securing Connectors](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/)

**7. A.** Nobody knows whether the proposal arrived. With the same key it is safe to repeat: the queue ignores a second one. (B) puts a second refund into the queue if the first one arrived. (C) is right when a repeat could do harm. The key makes sure that it can't. (D) loses the refund if the crash came before the proposal arrived. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Step 12, Key concepts](../step-12-a-worker-that-wakes/README.md#key-concepts)

**8. B.** The auditors need the decision, the person and the grounds for two years. The message has to go after 90 days, so the record must make sense without it. (A) keeps what must be deleted, and leaves out the grounds. (C) keeps to the 90 days, and leaves the auditors with nothing for the rest of the two years. (D) gives the fullest picture, but it keeps the message far longer than the policy allows. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/)

**9. B.** The kiosk form is open to everybody, and its text is in the item list by the next morning. A stranger can write into the worker's context that way. (A) is right for a list that outsiders can change. Only the airport office writes this one. (C) goes by who keeps the list. The staff keep it, but part of the text comes from finders. (D) comes from a program that staff run, with no text from outside. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Key concepts](#key-concepts)

**10. D.** One customer fills almost the whole queue. A limit for each customer stops that, and the 40 others can be done in one day. (A) makes the queue shorter, and lets anyone who can persuade the worker take money in small parts. (B) keeps the queue short, but customer 7781 could fill it alone and shut out all the others. (C) is right when many customers are waiting. Here only 41 are, and 40 of them are less than a day's work. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Key concepts](#key-concepts)

</details>

## Submission checklist

- [ ] **Worker:** MCP tools (proposals only) and a Pi Durable loop answering tickets.
- [ ] **Approvals:** a person approves or rejects every proposal, audited.
- [ ] **Surface:** `ai-surface.md` with every tool, data source and untrusted input, mapped to OWASP.
- [ ] **Least agency:** the tools your design call struck out are absent.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-23-done` and pushed to your fork.

## References

- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/)
- [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10)

---

[← Step 22](../step-22-detection-engineering/README.md) · [Roadmap](../README.md#roadmap) · [Step 24 →](../step-24-prompt-injection-and-too-much-power/README.md)
