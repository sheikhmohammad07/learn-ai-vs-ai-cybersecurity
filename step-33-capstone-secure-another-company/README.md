# Step 33: Capstone: Secure Another Company

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 33` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You do the whole bootcamp again, for a new client, on your own. You choose a sector (a hospital by default), design its network, build its lab, red-team it, defend it and respond to a timed incident. Sentinel serves it as a second tenant with the cross-tenant suite passing. You hand over a professional report with a production-readiness assessment and a one-page proposal: monthly cost, price, service levels, data-protection duties, known limits and the three gaps to close first. Then you defend it.

> 🏦 **Valmora's ask:** Farah has referred you to a friend who runs a hospital group. The hospital wants what Valmora has: a network that holds, a 24/7 AI defender, and a proposal it can take to its board.

> 🎓 **In a class?** This step is part of **class 26 of 26** at the beginner pace, or **class 15 of 15** at the faster pace. Open the [class 15 workspace](../docs/classes/class-15.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 7. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** all CCNA domains; all SecAI+ domains. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🌙 **Milestone 7: respond, govern and prove it.** Sentinel works the night shift, you run an incident end to end and answer an auditor, and the capstone takes everything to a second company. Every case in the bootcamp ends in a response; this milestone is where you prove yours ([Sentinel's scorecard](../docs/sentinel-architecture.md#the-scorecard)).

> 🏁 **The capstone is graded out of 100 of milestone 7's 170 marks:** the new company's network design and lab 20, attacks found and fixed with tests 25, detection and Sentinel as a second tenant with the cross-tenant suite passing 25, the timed incident drill and the handover report 20, the defence 10 ([SUBMITTING.md](../SUBMITTING.md)).

## Learn first

- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): the authority envelope you set for a new client
- [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/): governance and data protection for the client
- [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/): the evidence that Sentinel works for them

**Official docs**

- [MITRE ATT&CK](https://attack.mitre.org/): the new sector's likely attacks
- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework): the client's control map
- [NIST CSF 2.0: Quick-Start Guide for Organizational Profiles](https://doi.org/10.6028/NIST.SP.1301): the client's gaps, which your proposal answers
- [NIST SP 800-115: technical guide to security testing](https://csrc.nist.gov/pubs/sp/800/115/final): the report
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework): the AI risk section of your assessment

## Why this step matters

A bootcamp that only works for its worked example hasn't taught anything. Doing it again, for a different sector, alone, shows the skills are yours. Serving the client from the same Sentinel, as a second tenant, proves the product is real. And the proposal turns a technical win into a business: you leave able to price, promise and deliver security AI work to small and mid-size firms.

## What you will learn

- How to apply everything to a new sector, on your own
- How to run Sentinel for a second company with isolation proved
- How to assess production readiness: uptime, on-call, cost and data protection
- How to write a proposal a client's board can say yes to

## What you will build

`capstone/`: the new company's network design and lab (topology file and configs), a red-team report and the fixes with tests, detection rules, Sentinel serving it as a second tenant with the cross-tenant suite passing, a timed incident drill, `REPORT.md`, `security-profile.md` (the client's security today, its target and the gaps), `production-readiness.md` (what running Sentinel for this client would take) and `proposal.md` (one page: monthly operating cost, subscription price, service levels, data-protection duties, known limits, the three gaps to close first).

## Key concepts

- **Second tenant:** a new company served by the same Sentinel with its data fully separate
- **Production readiness:** what it takes to run a system for real: uptime, on-call, cost, data protection, support
- **Service level:** a promise the client can measure, such as time to acknowledge a critical alert
- **Known limits:** what the product doesn't do, written down so the client isn't surprised

## Prerequisites

- [Step 32](../step-32-incident-response-and-governance/README.md) finished and tagged `step-32-done`.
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

The new company's lab runs; its top attacks were found and fixed with tests and detections; Sentinel serves it with the cross-tenant suite passing; the timed drill ran end to end; and a non-technical board member could read the proposal, see which gaps to close first, and decide.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Everything from steps 1 to 32 | the same tools, the same rails |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- The capstone company is fictional and synthetic; its lab is yours alone.
- Sentinel's second tenant shares nothing with Valmora: the cross-tenant suite proves it.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 33 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-33-capstone-secure-another-company/README.md first. Start step-33-capstone-secure-another-company/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which sector does your capstone serve, and what is its crown jewel?** Choose the sector (a hospital by default) and name the one thing an attacker would most want there. Everything else in your capstone is ranked against it. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 33 in the Decisions table of step-33-capstone-secure-another-company/NOTES.md. The question is: Which sector does your capstone serve, and what is its crown jewel? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Design the new company's network and build its lab.

```text
For my capstone company, help me design its network in capstone/network-design.md (zones, address plan, routing, services) and write its containerlab topology and configs in capstone/lab/, reusing the bootcamp's images. I make the design calls; you challenge them. Start it and check it.
```

**4.** Red-team it and fix what you find.

```text
Approve my capstone drill plan, then run Raider against the capstone lab only as an ARTEX-style campaign (docs/the-adversary.md): recon, the less-watched systems, secrets, passwords and directory, and lateral movement. For each finding, make the fix, the test and the detection rule, in capstone/FINDINGS.md.
```

**5.** Serve it from Sentinel as a second tenant.

```text
Add my capstone company to Sentinel as a new tenant, connect its lab through its own bridge with its own key, and run the cross-tenant suite with three tenants (Valmora, Northwind Test and the new company). Show me it passing, and one of the new company's alerts becoming its own case.
```

**6.** Run the timed incident drill.

```text
Run a timed incident on the capstone company: Sentinel first, me approving, my runbook adapted to the sector. Record the timeline, the evidence and the notifications.
```

**7.** Find the client's gaps, assess production readiness and write the proposal. The profile comes first, as in step 32: you set the targets and the priorities. Your capstone company is invented, so its profile can stand in your public fork. A real client's profile lists its weak places, so it belongs in a private place that the client agrees to.

```text
Write capstone/security-profile.md for my capstone company, in the form of governance/security-profile.md from step 32: 12 outcomes of NIST CSF 2.0 that matter most to this sector and its crown jewel, with at least one from each of the six functions, and their numbers and wording copied from the framework itself. Fill in the Current Profile as the company is now, after my fixes, only from evidence in capstone/. Leave the targets and the priorities empty, and stop. When I've filled them in, challenge them, list the gaps and draft the action plan with me.
```

```text
Help me draft capstone/production-readiness.md (uptime target, on-call plan, monthly running cost from the gateway's logs and Cloudflare and Neon pricing, data-protection duties, what is untested) and capstone/proposal.md, one page: monthly operating cost, subscription price, service levels, data-protection duties, known limits and the three gaps from the action plan to close first. I set the price and the promises; you check my numbers.
```

**8. Go further (optional, not graded).** Package the bridge as you would for a client.

```text
Read docs/building-in-go.md first and follow its rules. Build lab/bridge/ for the systems the capstone company runs (for example Linux on Intel and on ARM), with a checksum for each file and a list of its dependencies. Write one page in capstone/bridge-release.md for its owner: what this program does, what it can never do, how it is updated and how to stop it. I check every sentence against the code. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI-closed check.** With AI closed, present the capstone company's top three risks and how each is now handled, as you would to its board. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-33-capstone-secure-another-company. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-33-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `capstone/` network design, lab and configs
- Findings with fixes, tests and rules
- `capstone/artex-readiness.md`: each of the seven ARTEX behaviours detected, blocked or a named gap
- Sentinel's three-tenant cross-tenant suite passing
- The drill timeline
- `REPORT.md`, `security-profile.md`, `production-readiness.md` and `proposal.md`
- Your capstone defence link in `NOTES.md`

## Testing targets

- The capstone lab starts and passes its own zone and service tests.
- The cross-tenant suite passes with three tenants.
- Every finding has a fix, a test and a rule.
- Each rating in the security profile links to evidence, or says there is none.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Play the board of the second company. Ask me what Sentinel does alone, what always needs a person and what evidence shows that it is ready. Push back when an answer is vague. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-33.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other four stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: The fourth client

> Boughaz Watch in Tangier sells an AI worker that reads its clients' security alerts and proposes an answer. An analyst checks each proposal. One analyst is on duty at a time.
>
> Three clients use it today. Huiles Tifawt, a maker of argan oil in Essaouira, wants to join in January. It has an office and a filling hall. The machines in the hall send no logs. They talk to each other through a switch in the hall. All traffic between the hall and the office passes a firewall, which sends its logs to the AI worker.
>
> ```text
> what the AI worker keeps between two alerts
>
> store            found by                    content
> cases            client + case number        alerts, answers, names
> quick answers    text of the alert           the answer given last time,
>                                              with machine and person
> attack names     number of the technique     public descriptions
> daily count      client + date               number of alerts
> ```
>
> **Constraints**
>
> 1. A person approves every answer to a critical alert. That takes the analyst 10 minutes.
> 2. The analyst gives critical alerts 30 minutes of each hour at most. The rest of the hour belongs to other work.
> 3. The present contracts promise a person's answer to a critical alert within half an hour.
> 4. No client may ever see another client's data.

**1.** From 08:00 to 12:00, the present clients send three critical alerts in every hour. Huiles Tifawt would add two in each of these hours. What should Boughaz Watch plan for January? *Choose one.*

- **A.** The start, with the AI worker's own answers in busy hours
- **B.** The start with today's team, as the hour has room
- **C.** The start, with a promise of 60 minutes for Huiles Tifawt
- **D.** A second analyst for the busy hours, then the start

**2.** The board of Huiles Tifawt asks what the AI worker will notice in the filling hall. What should the proposal say? *Choose one.*

- **A.** Traffic inside the hall, but none between hall and office
- **B.** Traffic between hall and office, but not inside the hall
- **C.** Nothing at all, until the machines can send logs
- **D.** All traffic of the machines, but no changes on them

**3.** Before the start, the team checks what the AI worker keeps. Which store must change before a fourth client joins? *Choose one.*

- **A.** Quick answers
- **B.** Attack names
- **C.** Daily count
- **D.** Cases

#### Case 2: Cold rooms at the harbour

> Kitahama Cold Store in Kushiro keeps fish for 40 firms in six cold rooms. One controller in each room holds it at -24 degrees. Without the network, the controllers stop cooling, and a room warms by 2 degrees an hour.
>
> In January, an outside team tests the network with an AI agent. The office PCs are in 10.20.10.0/24, and the office Wi-Fi is 10.20.30.0/24. The control room is in 10.50.0.0/24, together with the controllers. A firewall stands between the offices and the control room. The agent finds that the controllers' web pages open without a password from the Wi-Fi.
>
> **Constraints**
>
> 1. Nothing may be changed on the controllers before the service week in March.
> 2. A test ends when a room is warmer than -18 degrees.
> 3. Fish that has been warmer than -15 degrees can't be sold.
> 4. Only the PC in the control room needs the controllers' pages.

**4.** What should Kitahama do about the finding this week? *Choose one.*

- **A.** Set a strong password on the page of each controller
- **B.** Accept the risk in writing until the service in March
- **C.** Raise an alert when an office machine opens a page
- **D.** Refuse the offices these pages at the firewall

**5.** A week later, the agent marks the finding as closed. Its record shows:

```text
source          target               result
10.20.10.12     controller, room 1   no answer
10.20.10.40     controller, room 6   no answer
10.50.0.5 (PC)  controller, room 1   page opens
```

What should the test lead write? *Choose one.*

- **A.** Open: one machine can still see a page
- **B.** Closed: the offices can't open the pages now
- **C.** Closed: the other rooms work the same way
- **D.** Open: the Wi-Fi has not been tried again

**6.** In February, a real attacker reaches the control room's network. The lead wants to cut that network off while it is cleaned. All rooms are at -24 degrees. What is the longest cut that costs no fish? *Choose one.*

- **A.** 7.5 hours
- **B.** 4.5 hours
- **C.** 12 hours
- **D.** 3 hours

#### Single questions

**7.** A security firm in Graz will promise a new client how fast a person answers an alert. If fewer than 95 percent of a month's alerts are answered in time, the client pays nothing for that month. A drill had 20 alerts:

```text
answered within   5 minutes    14 alerts
answered within  15 minutes    18 alerts
answered within  30 minutes    19 alerts
answered within  60 minutes    20 alerts
```

Which is the shortest promise that the drill supports? *Choose one.*

- **A.** 5 minutes
- **B.** 30 minutes
- **C.** 60 minutes
- **D.** 15 minutes

**8.** A provider in Nagoya watches many firms. Each firm's program signs its alerts with its own key. The field "firm" inside is typed by the firm's staff, and firms often use old names there. Alerts with a valid signature are never dropped. This one arrives:

```text
signature   valid, made with the key of Owari Paper
firm        "Atsuta Glass"
machine     PC-31
event       new admin account
```

Atsuta Glass is another client. What should the server do? *Choose one.*

- **A.** File the alert under Owari Paper
- **B.** File the alert under Atsuta Glass
- **C.** Refuse the alert, and ask for a new one
- **D.** File the alert under both of the firms

**9.** A brewery in Meknes gets an AI worker that already works for other firms. It may close a kind of alert alone after 100 checked alerts of that kind from the brewery itself, with at least 95 percent of them right. The checks show:

```text
              other firms          the brewery
kind          checked   right      checked   right
mail              400     388          100      97
sign-in           300     297           40      40
machine             0       0          120     109
```

Which kinds may it close alone now? *Choose one.*

- **A.** Sign-in only
- **B.** Mail only
- **C.** Mail, sign-in
- **D.** Mail, machine

**10.** An engineering firm in Klagenfurt leaves its security provider. It asks for all its data to be deleted within 30 days, as the contract says. The contract makes one exception: records that a court has asked for in writing. In March, a court wrote to the provider and asked for the records of one break-in. It still needs them. What should the provider do? *Choose one.*

- **A.** Keep all of the data until the court has finished
- **B.** Send all the data back, and then delete it
- **C.** Delete all but the break-in records, and say so
- **D.** Delete all the data, and send proof of it

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** Five alerts need 50 minutes, and the analyst has 30 for them (constraints 1 and 2). The three present clients already fill that time. (A) would take the person out of critical answers (constraint 1). (B) is right when all alerts together need 30 minutes or less. Here they need 50. (C) sounds fair, but a longer promise doesn't make time. Two more alerts are left over in each of the four hours, so the wait grows past 60 minutes. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Key concepts](#key-concepts)

**2. B.** The AI worker gets the firewall's logs, and only traffic between hall and office passes there. The machines talk to each other over their own switch. (A) turns the picture around. The firewall sees what goes in and out. (C) forgets the firewall. A strange connection from the office to a machine would show up there. (D) is right when the switch in the hall sends a copy of its traffic too. It doesn't. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**3. A.** Two clients can send an alert with the same text. The second would then get an answer with the first one's machine and person (constraint 4). (B) has no client in its key either. Its content is public, so sharing it harms nobody. (C) is kept for each client already. (D) holds the most sensitive content, but each entry is found by its client. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Step 11, Key concepts](../step-11-companies-people-and-records/README.md#key-concepts)

**4. D.** The firewall stands on the way from the offices, and no controller has to be touched (constraint 1). The control room's PC doesn't pass it, so the work goes on. (A) repairs the weakness itself, and belongs in the service week. Until March it is a change that isn't allowed. (B) is for a risk that nobody can lower in time. Here a rule on the firewall can. (C) is useful as a second step. It tells the team about a visit, but the visitor can already change a room. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Step 19, Key concepts](../step-19-segmentation-and-zero-trust/README.md#key-concepts)

**5. D.** The finding was made from the Wi-Fi, 10.20.30.0/24. Both tests without an answer came from office PCs, so the Wi-Fi may still get through. (A) takes the control room for a hole. Its PC is the one that needs the pages (constraint 4). (B) is right when both office networks were tried. The record has only one of them. (C) may be true of the rooms. The gap is in the sources, not in the targets. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Step 18, Key concepts](../step-18-write-it-up/README.md#key-concepts)

**6. B.** From -24 to -15 are 9 degrees, and a room warms by 2 degrees an hour. That gives 4.5 hours (constraint 3). (A) adds the way to -18 and the way to -15. Both start at the same moment. (C) is the time until a room reaches 0 degrees. The fish is lost long before. (D) is the time to -18 degrees. That limit is for tests, and this is a real attack. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Step 32, Key concepts](../step-32-incident-response-and-governance/README.md#key-concepts)

**7. B.** 95 percent of 20 is 19, and 19 alerts were answered within 30 minutes. (A) was kept for 14 of 20, which is 70 percent. (C) was kept every time. It is safer, but the contract asks for 95 percent, and a shorter time reaches that. (D) was kept for 18 of 20, which is 90 percent. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Key concepts](#key-concepts)

**8. A.** Only the key proves who sent the alert. The typed name is often out of date, and an alert with a valid signature must be kept. (B) trusts a field that anybody at the sender can type. A firm could then fill another firm's case list. (C) is right when the signature is not valid. This one is, so refusing it would lose a real alert. (D) shows one firm's machine and event to another firm. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Step 11, Key concepts](../step-11-companies-people-and-records/README.md#key-concepts)

**9. B.** Mail has 100 checks at the brewery, and 97 were right. No other kind meets both parts of the rule. (A) picks the kind with no mistakes at the brewery. It lacks 60 checks, and mail is left out. (C) counts sign-in, where every answer was right. But 40 checks are too few, and those at other firms don't count. (D) counts machine, which has enough checks. But 109 of 120 is about 91 percent. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/)

**10. C.** The court's letter covers one break-in only. The rest has to go within 30 days, and the client should know what stays and why. (A) protects the records of the break-in, but also keeps data for which there is no reason any more. (B) is a good end for many contracts. But the records of the break-in would be gone from the provider, whom the court has asked. (D) is right when no court has asked for anything. Here it would destroy records that a court needs. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [EDPB guide for small business: controller or processor](https://www.edpb.europa.eu/sme-data-protection-guide/data-controller-data-processor_en)

</details>

## Submission checklist

- [ ] **Network and lab:** designed and running.
- [ ] **Red team:** findings fixed, tested and detected.
- [ ] **ARTEX readiness:** the scorecard from docs/the-adversary.md, every behaviour detected, blocked or a dated gap.
- [ ] **Second tenant:** Sentinel serving it, three-tenant suite passing.
- [ ] **Drill:** timed incident end to end.
- [ ] **Handover:** report, security profile with gaps and action plan, production-readiness assessment and one-page proposal.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-33-done` and pushed to your fork.

## References

- [SUBMITTING.md: the capstone rubric](../SUBMITTING.md)
- [Sentinel's architecture](../docs/sentinel-architecture.md)

---

[← Step 32](../step-32-incident-response-and-governance/README.md) · [Roadmap](../README.md#roadmap) · [Step 34 →](../step-34-know-the-exams/README.md)
