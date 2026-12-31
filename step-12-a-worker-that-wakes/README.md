# Step 12: A Worker That Wakes

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 12` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Sentinel stops being something you ask and becomes something that watches. Alerts arrive on a queue and wake it; a watch desk per company keeps its open cases and limits; a sweep every 15 minutes looks for what no single alert shows; and a Pi Durable harness runs each investigation so it survives a crash. You give it a recorded day of alerts, and it explains and files them as cases. You also choose its model.

> 🏦 **Valmora's ask:** Farah's team goes home at six. She wants something that reads every alert all night, files what matters, and wakes a person only when it should.

> 🎓 **In a class?** This step is part of **class 12 of 26** at the beginner pace, or **class 7 of 15** (with steps 11 and 13) at the faster pace. Open the [class 7 workspace](../docs/classes/class-07.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🛡️ **Sentinel starts here.** Steps 9 to 12 build Sentinel, Valmora's security AI Worker, on the Agent Factory Stack, and are time-boxed at about 20 hours together. Each starts from the stack's official scaffold plus the bootcamp's [Sentinel setup checklist](../sentinel/SETUP.md) (configuration, not solution code): Sentinel's tools, schemas and harness are yours ([Sentinel's architecture](../docs/sentinel-architecture.md)).

> 🚦 **Stack checkpoint.** To go on to step 13, show three things: Sentinel files a case from a recorded alert, its tools refuse a caller who isn't signed in, and the cross-tenant suite passes. If you stall, take the slower path: an extra week on steps 9 to 12 with the weekly help session, then rejoin ([fast track and slower path](../docs/fast-track.md)).

## Learn first

- [Chapter 22: Agent SDKs](https://agentfactory.panaversity.org/building-ai-workers/agent-sdks/): agent harnesses, and how a worker runs a loop with tools

**Official docs**

- [Cloudflare Queues](https://developers.cloudflare.com/queues/): alerts arrive on a queue
- [Cloudflare Durable Objects](https://developers.cloudflare.com/durable-objects/): one watch desk per company
- [Cloudflare cron triggers](https://developers.cloudflare.com/workers/configuration/cron-triggers/): the 15-minute sweep
- [Pi Durable README](https://github.com/earendil-works/pi/blob/main/packages/durable/README.md): the Pi Durable harness
- [Earendil: Pi Durable announcement](https://earendil.com/posts/pi-durable/): why a durable harness

## Why this step matters

Attacks happen at night, at machine speed. A worker that only answers questions can't defend anything. Queues give at-least-once delivery, so Sentinel must handle duplicates; a Durable Object gives each company one consistent place for its state; a durable harness lets an investigation survive a restart. Flooding it with duplicates in the same step teaches the rule that matters most for a watcher: never act twice, and never wake forever. A watcher must also notice silence: when a message that always comes doesn't come, something may be wrong.

## What you will learn

- How a queue wakes a worker, and why every consumer must be idempotent
- How a Durable Object per company keeps open cases, rate limits and who is on call
- How a scheduled sweep finds patterns single alerts miss
- How a durable harness runs an investigation that survives a crash, and how to choose a model for it

## What you will build

An alert queue with a dead-letter queue, a consumer that files each alert once; a `WatchDesk` Durable Object per company named from the verified company; a 15-minute cron sweep that groups related alerts; Sentinel's investigation loop on Pi Durable, using its MCP tools to explain each alert and file a case; and a recorded day of 500 synthetic alerts replayed through it.

## Key concepts

- **At-least-once delivery:** a queue may deliver the same message twice, so processing it twice must change nothing
- **Idempotency key:** an id recorded before acting, so a repeat is recognised and skipped
- **Durable Object:** a single, strongly consistent object per key, here one per company
- **Durable harness:** an agent loop whose progress is saved, so a crash resumes instead of restarting

## Prerequisites

- [Step 11](../step-11-companies-people-and-records/README.md) finished and tagged `step-11-done`.
- [ETHICS.md](../ETHICS.md) signed and [SCOPE.md](../SCOPE.md) filled in (Step 00).

## Build it with your agent

> 🧭 **Your agent** is Claude Code or OpenCode, whichever you choose for this step ([how to work in each](../docs/working-with-your-agent.md)).
>
> - **Claude Code:** a new thread in Claude Desktop's **Code** tab, on your fork's folder.
> - **OpenCode:** a new session on the top folder of your fork.
>
> Everything after that is the same. You never type in a terminal: your agent runs every command, you approve each one and ask it to explain anything you can't. Paste each prompt as written, then question the answer. When a result fails a test, don't move on: ask your agent why and fix it first ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). An instruction marked **Go further** is optional and not graded.

> 🤝 **Use Claude Code or [OpenCode](../docs/set-up-opencode.md) for this step.** The prompts, the evidence and the grading are the same. **Did Claude switch to an older model, or stop?** [What to do](../docs/when-claude-switches-models.md).

### What good looks like

The recorded day replays into Sentinel and every alert is filed or grouped exactly once, explained in plain words, in the right company; replaying it a second time files nothing new; and a run killed halfway resumes and finishes.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Cloudflare Queues, Durable Objects, cron, Workflows | through Sentinel's code and the Cloudflare CLI |
| Pi Durable | library, in Sentinel's TypeScript |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Every queue message carries the company, user and request id, and the consumer re-checks it before touching data.
- No action that changes a system yet: Sentinel only reads, explains and files.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 12 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-12-a-worker-that-wakes/README.md first. Start step-12-a-worker-that-wakes/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which model runs Sentinel, and what may it do without a person?** Choose the model (Claude by default; a free or local one if you can show it holds up) and write what Sentinel may do alone in this step. The sharp question: what does your choice cost per thousand alerts? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 12 in the Decisions table of step-12-a-worker-that-wakes/NOTES.md. The question is: Which model runs Sentinel, and what may it do without a person? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Add the alert queue and a consumer that files each alert once.

```text
Add a Cloudflare Queue for alerts, with a dead-letter queue after three failures, to sentinel/. The ingest endpoint from step 9 sends each normalised alert with the tenant envelope (orgId, requestId). The consumer re-checks the company and files a case using an idempotency key from the alert id, so a duplicate changes nothing. Write tests that send the same alert five times and show one case.
```

**4.** Give each company a watch desk.

```text
Add a WatchDesk Durable Object named org:<orgId> from the verified company, never from input. It holds open cases, a per-company rate limit for how many investigations run at once, and who is on call. Show me why one object per company keeps this consistent.
```

**5.** Run investigations on Pi Durable.

```text
Add Sentinel's investigation loop on Pi Durable: for each new case, it calls Sentinel's own MCP tools to look up the asset and explain the alert, writes a plain-words summary and a severity to the case, and stops. Use the model from my design call, named in one config line. Show me how a run that is killed halfway resumes.
```

**6.** Add the 15-minute sweep.

```text
Add a cron trigger every 15 minutes that, per company, groups alerts from the same source or against the same asset in the last hour into one case, and notes the pattern. Test it with a burst of 40 failed logins from one synthetic address.
```

**7.** Replay a recorded day, then flood it.

```text
Replay sentinel/test/samples/recorded-day.jsonl (500 synthetic alerts for Valmora and 50 for Northwind Test) through ingest. Show me how many cases were filed, grouped and refused, and three explanations. Then replay the same day again and show that nothing new is filed. Then send 5,000 duplicates in a minute and show the queue, the dead-letter queue and the cost.
```

**8. Go further (optional, not graded).** Build a worker that wakes, in Go. For learning only, never deployed: Sentinel itself stays in TypeScript. The Go Sentinel stops here; only the TypeScript one gets approvals and the night shift in step 31.

```text
Read docs/building-in-go.md first and follow its rules. Add a worker to the Go Sentinel: a fixed number of goroutines take alerts from a Neon table used as a queue, file each alert once even when it arrives twice, and give up after three failures into a dead-letter table. Add the 15-minute sweep with a ticker, and a small investigation loop with the official Anthropic Go SDK, with a limit on steps and a daily budget. Replay the recorded day, stop the process halfway and start it again, and show me that nothing was lost or filed twice. Then list what Queues, Durable Objects and Pi Durable did for us that we now had to write. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI versus AI drill.** Sentinel explains a recorded day of alerts (milestone 2 has no attacker yet).

```text
Compare Sentinel's explanations of the recorded day with the answer file in sentinel/test/samples/recorded-day-key.md. Score each case right, partly right or wrong, list every wrong one with why, and record the score and the model cost in NOTES.md.
```

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-12-a-worker-that-wakes. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-12-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Queue, dead-letter queue and consumer with idempotency tests
- `WatchDesk` Durable Object
- The Pi Durable investigation loop and a resumed run
- Replay results, duplicate flood results and the drill score

## Testing targets

- Duplicates file nothing new; a replayed day files nothing new.
- A killed run resumes and finishes.
- The cross-tenant suite still passes with the queue and the watch desk.
- The stack checkpoint: a case filed from a recorded alert, tools refuse an unsigned caller, cross-tenant suite passes.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what happens when the same alert arrives twice, and when the worker stops in the middle of a case. Then ask me what wakes Sentinel when nothing arrives. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-12.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Fourteen boats on one queue

> Havlys Ferries in Bodo runs 14 boats along the coast of Norway. A box on each boat watches its network and sends alerts to a queue on land. Each message wakes an AI worker. The worker explains the alert, files it as a case, and can phone the person on call.
>
> In a deep fjord, a boat can be without a link for up to three hours. Its box keeps the alerts, and sends them all when the link returns. Each alert carries the boat's name, a message number, the time when it was seen, and a text.
>
> **Constraints**
>
> 1. The boxes number their messages, not their alerts. If no receipt comes, a box sends the same alert again under its next number. No box ever sees two alerts in one second.
> 2. Each box also sends "all well" every ten minutes while it has a link. In harbour and on the open sea, the link never drops.
> 3. The phone service takes a request and reports nothing afterwards. A call for a case marked high must not be lost.

**1.** The worker must file each alert only once. What should it store as the key of an alert? *Choose one.*

- **A.** The boat's name and the text of the alert
- **B.** The boat's name and the message number
- **C.** The boat's name and the time when it was seen
- **D.** The id that the queue gave to the message

**2.** A sweep starts every 15 minutes and looks for alerts that belong together. It picks them by the time when they were seen. How far back must it read, at least, so that every alert is in some sweep? *Choose one.*

- **A.** 15 minutes
- **B.** 180 minutes
- **C.** 195 minutes
- **D.** 60 minutes

**3.** The worker's harness saves each step of a case. One night, its record shows:

```text
02:10:03  step 1  look up the boat              saved
02:10:41  step 2  explain, severity high        saved
02:10:43  step 3  file the case                 saved
02:10:44  step 4  phone the person on call      sent
02:10:44  process stopped
02:12:00  process running again
```

What should the worker do now? *Choose one.*

- **A.** Ask the phone service what became of the call
- **B.** Begin again at step 1, with a new case
- **C.** Save step 4 as done, since it was sent
- **D.** Request the call once more, and save the step

**4.** It is 04:00, and the queue is empty. The worker compares the last messages with the timetable:

```text
boat      last message   where it is
Tinden    03:20          in harbour since 02:50
Skarven   01:10          in a deep fjord since 01:05
Ternen    02:45          in a deep fjord since 02:40
Alken     03:55          on the open sea
```

For which boat should the person on call be woken? *Choose one.*

- **A.** No boat
- **B.** Skarven
- **C.** Ternen
- **D.** Tinden

#### Single questions

**5.** A fruit exporter in Piura has an AI worker that files alerts from a queue, each under its own key. In the morning, the dead-letter queue shows:

```text
messages    212
first       01:05
last        01:40
error       database: connection refused  (all 212)
check       alert format valid            (all 212)
database    up again since 01:42
```

What should the team do with the 212 messages? *Choose one.*

- **A.** File the serious ones by hand and drop the rest
- **B.** Read them one by one before any is sent back
- **C.** Keep them there as a record of the failed night
- **D.** Send them all back to the alert queue now

**6.** A copper mine in Moquegua chooses a model for its AI security worker. In a test, no model closed a real attack. What a model isn't sure of goes to a person, who needs 4 minutes at $12 an hour. For 1,000 alerts:

```text
            model cost   sent to a person
Model A     $18          25
Model B     $4           90
Model C     $0           140   (runs on the mine's own computer)
```

Which choice costs the mine least? *Choose one.*

- **A.** Model C, for all alerts
- **B.** Model B, for all alerts
- **C.** Model B by day, A by night
- **D.** Model A, for all alerts

**7.** A radio station in Cusco has an AI worker that calls a model for each alert. Last night the bill rose twentyfold in ten minutes. The log shows:

```text
alerts        3,000
alert ids     3,000 different ones
rule          "port probed"
source        203.0.113.77  (all)
targets       12 machines of the station
```

What change keeps the next such night cheap, and still files it? *Choose one.*

- **A.** Skip an alert before the model if its id has been seen before
- **B.** Put alerts with one rule and source into one case before the model
- **C.** Move alerts that wait over a minute to the dead-letter queue
- **D.** Let more investigations run at once, so that the queue empties sooner

**8.** A group of clinics in Kandy has an AI worker with a sweep every 15 minutes. Its messages carry the group's id and the identity "sweep", which may read alerts and file cases. Nimali wrote the schedule. They left the firm today, and their account is closed. The next sweep message arrives. What should the consumer do? *Choose one.*

- **A.** Refuse it until another person has taken over the schedule
- **B.** Check the group's id and what "sweep" may do, then run it
- **C.** Run it without a check, as no person stands behind it
- **D.** Run it with the rights of the person who follows Nimali

**9.** A security firm in Alesund runs one AI worker for many fish farms, with a case list for each farm. By contract, a farm sees whatever its own sensors report within minutes. The ingest service has checked the signature on this alert:

```text
signed with key of   Laksvik Farm
alert text           "sign-in refused, source host fjordgard-pc7"
company field        "Fjordgard Farm"  (free text from the sender)
host fjordgard-pc7   on Fjordgard Farm's own machine list
```

Where should the case go? *Choose one.*

- **A.** Into neither, until someone asks
- **B.** Into both lists, with a link
- **C.** Into Laksvik's list only
- **D.** Into Fjordgard's list only

**10.** A hospital in Huancayo lets its AI worker close a kind of alert alone when three things hold: at least 400 were tested, at most 1 in 100 was closed wrongly, and a wrong close can be put right the same day. The test shows:

```text
kind of alert          tested   closed wrongly   put right same day
old certificate        600      3                yes
scan of guest Wi-Fi    120      0                yes
new admin account      900      2                no
mail marked as spam    500      9                yes
```

Which kind may the worker close alone? *Choose one.*

- **A.** Mail marked as spam
- **B.** Scan of guest Wi-Fi
- **C.** Old certificate
- **D.** New admin account

### Answers

<details>
<summary>Show the answers</summary>

**1. C.** An alert that is sent again keeps the time when it was seen, and one box never sees two alerts in the same second (constraint 1). (A) would drop a real second alert that has the same words as one last week. (B) is the usual key. Here the same alert comes back under a new number, so it would be filed twice (constraint 1). (D) catches a message that the queue delivers twice, but not an alert that the box sends twice. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**2. C.** An alert can be three hours old when it arrives. If it comes just after one sweep, it is 15 minutes older at the next: 180 + 15. (A) is right when every alert arrives at once. A boat in a deep fjord may keep its alerts for hours. (B) covers the longest time without a link, but not the wait until the next sweep. (D) is a common choice, but it misses all that a boat kept for longer than that. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**3. D.** Nobody can tell if the call went out, and it must not be lost (constraint 3). A second call only costs the person a minute. (A) is the best first move when the service can answer. This one reports nothing afterwards (constraint 3). (B) throws away three saved steps, pays for the model again and files a second case. (C) is right when a repeat does more harm than a gap. Here a lost call leaves a serious case unread until morning. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**4. D.** In harbour the link never drops, so "all well" should have come at 03:30, 03:40 and 03:50 (constraint 2). Silence there means that something is wrong. (A) is right when every silence has a normal cause. The fjord explains two of them, but not the one in harbour. (B) has been silent for longest, but a fjord can cut the link for three hours, and only 2 hours and 50 minutes have passed. (C) went silent just after it entered the fjord, which is what one expects. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Why this step matters](#why-this-step-matters)

**5. D.** The messages are sound. The database was down, and it is up again, so the same work now succeeds. The key protects against filing one twice. (A) does by hand what the worker can do in minutes, and loses alerts that only look harmless. (B) is right when the message itself is the fault. All 212 have one cause, and it lies outside them. (C) leaves 212 alerts that nobody has looked at. The logs already show the fault. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Cloudflare Queues: Dead Letter Queues](https://developers.cloudflare.com/queues/configuration/dead-letter-queues/)

**6. D.** One check costs 4/60 of $12, so $0.80. Model A costs 18 + 20 = $38, B costs 4 + 72 = $76, and C costs $112. (A) has no price, but 140 checks cost $112. (B) looks cheaper because its price is lower. The 90 checks cost $72 more. (C) always lands between $38 and $76, however the alerts are spread over the day. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**7. B.** These are 3,000 different alerts about one event. Grouped by rule and source, they need one explanation. (A) is right for the same alert delivered again. Here every id is new, so nothing would be skipped. (C) saves money by leaving alerts unread, and a serious one may be among them. (D) clears the queue faster, and makes the same 3,000 calls. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**8. B.** The sweep acts under its own identity, with its own small rights. Nimali's account plays no part in it, so its closing changes nothing. (A) is right for work that runs in a person's name. Here it would leave the clinics without a sweep for no reason. (C) trusts whatever arrives on the queue. The message may name a company that is no longer a customer. (D) gives the sweep more than it needs, and ties it to the next person who may leave. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [The rails](#the-rails)

**9. C.** Only the key proves who sent the alert. It tells what Laksvik's system has seen, so it is Laksvik's record. (A) keeps Laksvik waiting for its own alert, against the contract. The signature has already settled whose it is. (B) shows Fjordgard what happened in Laksvik's network. The firm may speak to both farms, but the lists stay apart. (D) trusts a field and a name that any sender can write. In that way, a farm could put cases into another farm's list. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Instructions](#instructions)

**10. C.** Its 3 wrong closes in 600 are 0.5 percent, the sample is large enough, and a mistake can be put right the same day. (A) has 9 in 500, which is 1.8 percent. (B) has no wrong close yet, but 120 tests are too few under the hospital's rule. (D) has the lowest measured rate of the large samples, but a wrong close there can't be put right in time. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/)

</details>

## Submission checklist

- [ ] **Queue:** idempotent consumer, dead-letter queue, tenant envelope re-checked.
- [ ] **Watch desk:** one Durable Object per company, named from the verified company.
- [ ] **Harness:** investigations on Pi Durable, surviving a crash.
- [ ] **Sweep:** grouping every 15 minutes.
- [ ] **Recorded day:** replayed, scored against the key, cost recorded.
- [ ] **Checkpoint:** the three stack-checkpoint proofs in `NOTES.md`.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-12-done` and pushed to your fork.

## References

- [Cloudflare Queues](https://developers.cloudflare.com/queues/)
- [Durable Objects](https://developers.cloudflare.com/durable-objects/)
- [Sentinel's architecture](../docs/sentinel-architecture.md)

---

[← Step 11](../step-11-companies-people-and-records/README.md) · [Roadmap](../README.md#roadmap) · [Step 13 →](../step-13-valmora-hq-start-map-harden/README.md)
