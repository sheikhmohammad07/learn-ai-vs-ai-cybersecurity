# Step 36: Timed Practice and Booking

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 36` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You sit the mocks under exam conditions: two timed mocks of each PCCD-F paper, written for this bootcamp and never copied from real exams. Paper N's mocks are 100 questions in 120 minutes; Paper S's are 60 questions in 60 minutes. When both mocks of a paper reach 80% or better with no domain below 60%, you've met the readiness gate: you sit that PCCD-F paper, and after passing it, you book the exam it mirrors.

> 🏦 **Valmora's ask:** Farah has the exam budget approved. She'll release it for each exam the day you show her the two mock scores that pass the gate.

> 🎓 **In a class?** The exam steps 34 to 36 are done at home after the last class. Studying on your own? Do them after the capstone ([semester edition](../docs/semester-edition.md)).

> ⏱️ **Exam preparation, at home after the last class.** Steps 34 to 36 deploy nothing and add nothing to Sentinel. They are graded pass or fail on the evidence in each step's `work/` folder. PCCD-F is your first exam; its two papers mirror Cisco's CCNA 200-301 v2.0 and CompTIA's SecAI+ (CY0-001), and passing a paper is your signal to book the exam it mirrors ([PCCD-F exam guide](../docs/pccd-f-exam-guide.md)). This bootcamp prepares you for these exams; it isn't endorsed by Cisco or CompTIA.

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA certification](https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html): booking CCNA
- [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/): booking SecAI+

## Why this step matters

Timed practice under exam conditions is the last skill: pacing, flagging and moving on, and not panicking at a hard question. Two mocks per paper make the gate reliable rather than lucky. And a gate set above the pass mark means that when you sit the real thing, a bad day still passes.

## What you will learn

- How to sit a timed paper: pacing, flagging, returning
- How to read a mock's results by domain
- How to decide whether you're ready, from evidence
- How to book PCCD-F, then CCNA and SecAI+

## What you will build

Four timed sittings (half of each mock is on shared cases), each scored by your scorer and recorded: Paper N Mock A and Mock B (100 questions, 120 minutes each, in `mock-n-a/` and `mock-n-b/`) and Paper S Mock A and Mock B (60 questions, 60 minutes each, in `mock-s-a/` and `mock-s-b/`); `work/readiness.md` with the gate result per paper; and `work/booking.md` with your PCCD-F booking and, after passing, your CCNA and SecAI+ dates.

## Key concepts

- **Timed sitting:** a mock taken in one go, in the exam's time, with no notes, no AI and no breaks to look things up
- **Flag and return:** marking a hard question, moving on, and coming back at the end
- **Readiness gate:** both mocks of a paper at 80% or better, no domain below 60%

## Prerequisites

- [Step 35](../step-35-revise-weak-domains/README.md) finished and tagged `step-35-done`.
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

Both mocks of each paper are sat under exam conditions and scored; the gate is met (or the revision plan for any paper that missed it is written); and your bookings are recorded.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| The practice-questions skill | runs each mock only as a timed sitting: no question shown before it starts, no help before it ends |
| The mock's own page | no agent at all: it keeps the time in your browser and shows no answer before the end |
| Your scorer | scores each sitting by domain |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Mocks are sat only as timed sittings, with AI closed (except the skill's own session, if you use it): no question is opened before the sitting starts.
- No real exam question is used or shared, before or after your exams.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 36 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-36-timed-practice-and-booking/README.md first. Start step-36-timed-practice-and-booking/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: If you meet the gate on one paper but not the other, what do you do?** Sit the ready paper now, or wait and sit both together? The sharp question: what does each choice do to your momentum and to your chance on the weaker paper? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 36 in the Decisions table of step-36-timed-practice-and-booking/NOTES.md. The question is: If you meet the gate on one paper but not the other, what do you do? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Sit Paper N Mock A under exam conditions, in one of three ways. On [its own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/mock-n-a.html), which keeps the time, shows no answer before the end and then gives you the lines to copy into `work/mock-n-a/my-answers.md`. Or on paper: print `mock-n-a/questions.md`, set a 120-minute timer, write your letters and the times you started and finished, then type them into the same file: first the two times, like `Started: 2027-01-10T09:00:00+00:00` and `Finished: 2027-01-10T10:55:00+00:00`, then one line per question like `12. B`. Or as a timed sitting with the practice-questions skill:

```text
Use the practice-questions skill to run Paper N Mock A as a timed sitting: 100 questions, 120 minutes, from step-36-timed-practice-and-booking/mock-n-a/questions.md. Show no question before I say begin, give no help or verdict until I say finish or time runs out, then score my answers with my scorer by domain and write work/mock-n-a.md.
```

After a sitting on the page or on paper, use this prompt instead:

```text
I've sat Paper N Mock A. My answers are in step-36-timed-practice-and-booking/work/mock-n-a/my-answers.md. Score them with my scorer by domain, write work/mock-n-a.md, and list the numbers I missed. Then take me through the misses one at a time.
```

All four mocks are **Version 2** (30 December 2026), with new questions and a new form for the answers (`**12. B.**` in place of `12. **B.**`). If your scorer is older, ask your agent to make it read the new form, and test it with a made-up file, not with a mock. You sit each mock only once. If you sat a first version, you may sit Version 2 once too, but don't compare the two scores, and first rename your old file to `my-answers-v1.md`, so that you keep it.

**4.** Sit Paper S Mock A, on [its own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/mock-s-a.html), on paper or with the skill. After a sitting on the page or on paper, use the second prompt of instruction 3 with this mock's name and folder (`mock-s-a`), not the one below.

```text
Run Paper S Mock A the same way: 60 questions, 60 minutes, from mock-s-a/. Score it by domain and write work/mock-s-a.md.
```

**5.** Revise from the A mocks, then sit both B mocks on a later day ([Paper N Mock B](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/mock-n-b.html), [Paper S Mock B](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/mock-s-b.html), on paper or with the skill). If you sit them on the page or on paper, leave out the last sentence of the prompt below. After each sitting, use the second prompt of instruction 3 with that mock's name and folder.

```text
From my two A mock results, list my three weakest domains and give me a short drill for each, like step 35's. Then, on a later day, run Paper N Mock B and Paper S Mock B the same way, and score them.
```

**6.** Check the readiness gate and book.

```text
Write work/readiness.md: for each paper, both mock scores, each domain's score, and whether the gate (both mocks at 80% or better, no domain below 60%) is met. Then help me write work/booking.md with my PCCD-F booking following my design call, and the CCNA and SecAI+ dates I'll book after passing each paper.
```

**7. AI-closed check.** The four timed mocks are the AI-closed check. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**8. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-36-timed-practice-and-booking. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**9. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-36-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Four scored sittings in `work/`
- `work/readiness.md` with the gate per paper
- `work/booking.md`

## Testing targets

- Each mock was sat as one timed sitting and scored by domain.
- The gate is checked per paper from both mocks.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what my scores say about whether I am ready, and what they can't say. Then ask me why I missed the questions I missed: knowledge, reading or time. Don't open the mocks. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-36.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the PCCD-F style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Seventy switches along the tracks

> Wulfen Tram in Innsbruck has 70 switches at its stops. A network agent reads their logs and settings and proposes changes. It uses a model in the cloud. The settings of all switches are kept in Git. A program copies them from Git to the switches every night from 03:00 to 03:30. It signs in as svc-17.
>
> A switch may be restarted only between 01:00 and 04:30, and never while that program runs. One technician restarts the switches one after another. Each restart takes 6 minutes.
>
> **Constraints**
>
> 1. Names and addresses of devices may go to the cloud. Passwords, keys and SNMP community strings may not, in any form.
> 2. The engineer on shift approves a change for named switches. An approval ends with that engineer's shift.
> 3. A known hole that attackers already use must be closed within two nights. The risk owner may allow more time in writing.

**1.** Port 7 on switch SW-12 stays down, and an engineer wants the agent's help. In the switch's settings, only the lines for users and for SNMP hold secrets. What should go into the prompt? *Choose one.*

- **A.** The fault in words, with nothing from the settings
- **B.** The settings of SW-12, without users and SNMP lines
- **C.** The settings of SW-12, with letters for all addresses
- **D.** The settings of SW-12, as the passwords are hashed

**2.** One evening, the gateway in front of the switches has this record:

```text
21:40  Huber (on shift until 22:00) approves: port 7 to VLAN 30,
       on SW-12 and SW-14
22:00  Gruber takes over the shift
22:04  agent asks to run: port 7 to VLAN 30, on SW-12, SW-14, SW-15
```

On which switches may the change run now? *Choose one.*

- **A.** On all three
- **B.** On none of them
- **C.** On SW-12 and SW-14
- **D.** Only on SW-15

**3.** On Tuesday morning, port 7 is wrong again. The agent writes: "The nightly program has undone the change." The logs show:

```text
Mon 23:10  SW-12  Gruber signs in by SSH, sets port 7 to VLAN 30
Mon 23:12  SW-12  port 7 works
Tue 02:14  SW-12  settings written by the account svc-17
Tue 02:15  SW-12  port 7 back in VLAN 20
Tue 03:14  SW-12  settings written by the account svc-17
```

What should Gruber do first? *Choose one.*

- **A.** Block svc-17, and find out who used it
- **B.** Put the new VLAN for port 7 into Git
- **C.** Set port 7 to VLAN 30 by SSH once more
- **D.** Cut SW-12 off, and save its memory

**4.** The maker of the switches closes a hole that attackers already use. All 70 switches need the new software and a restart. What should the lead tell the risk owner? *Choose one.*

- **A.** It takes three nights, so I need your decision
- **B.** It takes one night, so we keep the limit
- **C.** It takes two nights, so we keep the limit
- **D.** It takes four nights, so I need your decision

#### Single questions

**5.** A fish market in Hachinohe wants a firewall rule for one scale. The scale builds its IPv6 address with modified EUI-64. The team reads this on it:

```text
network   2001:db8:52:7::/64
MAC       3c52.824a.1b9c
```

Which address belongs in the rule? *Choose one.*

- **A.** 2001:db8:52:7:3e52:824a:fffe:1b9c
- **B.** 2001:db8:52:7:3e52:82fe:ff4a:1b9c
- **C.** 2001:db8:52:7:3e52:82ff:fe4a:1b9c
- **D.** 2001:db8:52:7:3c52:82ff:fe4a:1b9c

**6.** A printing house in Rabat joins two switches with two cables, which should work as one EtherChannel. It doesn't form. SW2 belongs to the building's owner, who won't change it. The settings of both ports on each side are:

```text
SW1   channel-group 1 mode active
SW2   channel-group 1 mode on
```

Which mode should be set on SW1? *Choose one.*

- **A.** passive
- **B.** desirable
- **C.** auto
- **D.** on

**7.** A sugar factory in Kenitra has two routers with HSRP. R1 watches its line to the internet, and lowers its priority when the line fails. This morning the line failed, and the office lost the internet. R2's own line works. The routers show:

```text
R1   state Active    priority 90 (configured 110)   preempt on
R2   state Standby   priority 100 (default 100)     preempt off
```

Which change makes R2 take over next time? *Choose one.*

- **A.** Lower R1 by 40, not 20
- **B.** Raise R2's priority to 105
- **C.** Turn preempt on at R2
- **D.** Turn preempt off at R1

**8.** A dairy in Villach has its office in 10.1.0.0/16 and a shop in 10.2.0.0/16. The office reaches the internet, but the shop doesn't answer. The office router hides addresses behind its public one (PAT), and it does this before it chooses traffic for the VPN. The lists are:

```text
PAT list, office     permit ip 10.1.0.0 0.0.255.255 any
VPN list, office     permit ip 10.1.0.0 0.0.255.255 10.2.0.0 0.0.255.255
VPN list, shop       permit ip 10.2.0.0 0.0.255.255 10.1.0.0 0.0.255.255
```

Which line is missing? *Choose one.*

- **A.** A permit for 10.2 to 10.1, in the shop's VPN list
- **B.** A deny for 10.1 to 10.2, at the end of the PAT list
- **C.** A deny for 10.1 to 10.2, on top of the PAT list
- **D.** A permit for 10.2 to 10.1, in the office's VPN list

**9.** A spa hotel near Beppu trains a model to spot stolen accounts. Its data has 9,000 sign-ins from January to June. One attack often makes hundreds of nearly equal sign-ins. A fifth of the data was drawn at random for the test. The results are:

```text
training data          98 percent right
test data              97 percent right
July, in real use      71 percent right
```

What should the team change first, to get a score that it can trust? *Choose one.*

- **A.** Make the model smaller, and train it for less time
- **B.** Collect more normal sign-ins for the training
- **C.** Test on attacks that the training never saw
- **D.** Draw the test data again, with a larger share

**10.** A travel agency in Marrakech has an AI worker. Every night, it must refuse 50 attacks from a fixed list. The maker still offers all versions of the model. The record shows:

```text
           instructions     model name      version behind the name    refused
Monday     v8               plus-latest     4.1                       50 of 50
Tuesday    v8               plus-latest     4.2                       44 of 50
```

What should the agency do first? *Choose one.*

- **A.** Call version 4.1 by its own number
- **B.** Add six examples to the instructions
- **C.** Go back to the earlier instructions
- **D.** Take the six attacks off the list

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** The user lines hold password hashes, and the SNMP lines hold community strings. Without them, everything that is left may go to the cloud (constraint 1). (A) is right when nothing from the settings may leave. Here it only keeps useful lines from the agent. (C) hides what may be sent, and leaves the hashes and the community strings in. (D) sends a secret in another form, and constraint 1 forbids every form. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [Step 21, Key concepts](../step-21-email-cloud-and-supply-chain/README.md#key-concepts)

**2. B.** Huber's approval ended at 22:00 with the shift (constraint 2). Gruber has approved nothing yet. (A) adds a switch that nobody has named, and the approval for the others has ended. (C) is right before 22:00. Huber named these two, but the request came four minutes too late. (D) has no approval from either engineer. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Sentinel: the architecture: The rules Sentinel lives by](../docs/sentinel-architecture.md#the-rules-sentinel-lives-by)

**3. A.** The program runs only from 03:00 to 03:30. So the write at 02:14 came from somebody else with its account, and this account opens all 70 switches. (B) is needed too, or the program writes the old value back each night. But the program didn't undo the change at 02:15, so this can wait. (C) repairs the port for some hours, and leaves the account open to whoever used it. (D) is right when only this switch is in danger. The account also opens the other 69. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Step 32, Key concepts](../step-32-incident-response-and-governance/README.md#key-concepts)

**4. A.** The time from 01:00 to 04:30 is 210 minutes. Without the 30 minutes of the program, 180 are left, which is enough for 30 switches. So 70 switches need three nights, and the limit is two (constraint 3). (B) is right for restarts at the same time. The technician restarts one switch after another. (C) counts 35 switches a night. That forgets the half hour in which the program runs. (D) counts only the 20 switches that fit in before 03:00. Another 10 fit in between 03:30 and 04:30. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [NIST Cybersecurity Framework 2.0 (PDF), Identify](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)

**5. C.** The MAC address is split in the middle, and ff:fe goes in between. Then the seventh bit of the first byte is turned over, so 3c becomes 3e. (A) turns the bit over, but puts ff:fe after the fourth byte, not after the third. (B) writes fe:ff in the middle, and the order is ff:fe. (D) puts ff:fe in the right place, but forgets to turn the seventh bit over. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [RFC 4291: IP Version 6 Addressing Architecture](https://www.rfc-editor.org/rfc/rfc4291.html)

**6. D.** In mode on, SW2 sends no LACP and no PAgP messages. A channel with it forms only when the other side is on as well. (A) waits for LACP messages. SW2 sends none. (B) asks for a channel with PAgP. SW2 doesn't answer. (C) waits for PAgP messages. SW2 sends none. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco: Configuring EtherChannels](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-9/configuration_guide/lyr2/b_179_lyr2_9300_cg/configuring_etherchannels.html)

**7. C.** R1 has fallen to 90, below R2's 100. But R1 is still alive, and R2 takes the role from a living router only with preempt. (A) is right when R1 stays above R2 after the failure. It is already below. (B) makes the gap larger. R2 already has the higher number, and waits all the same. (D) stops R1 from taking the role back later. It doesn't make R2 act. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [Cisco: Use HSRP Preempt and Track Commands](https://www.cisco.com/c/en/us/support/docs/ip/hot-standby-router-protocol-hsrp/13780-6.html)

**8. C.** The PAT list covers traffic to the shop too, so the packets get the public address first. Then they no longer match the VPN list. A deny above the permit leaves them unchanged. (A) is right when the shop has no such line yet. The list shows it, as the mirror of the office's. (B) comes after a line that already matches all traffic from 10.1. It is never reached. (D) turns the office's list around. Each side lists its own network first, and the office's line does that. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Cisco: IPsec tunnel between private networks with NAT](https://www.cisco.com/c/en/us/support/docs/security-vpn/ipsec-negotiation-ike-protocols/14144-static.html)

**9. C.** Sign-ins of the same attack are in the training data and in the test data. So the test asks what the model already knows, and new attacks in July show its real level. (A) is right when the model does well in training and badly in its test. Here the two are almost the same. (B) may help the model. The test would still show a score that is too good. (D) gives a larger test, but again with the attacks that are in the training data. *PCCD-F Paper S, Domain 1 (SecAI+ 1: Basic AI concepts related to cybersecurity).* *Read:* [Google: Dividing the original dataset](https://developers.google.com/machine-learning/crash-course/overfitting/dividing-datasets)

**10. A.** The instructions stayed the same, and only the version behind the name has changed. With a fixed number, the agency decides when a new version comes in, after its own tests. (B) may be part of the later move to 4.2. Until then, the worker stays open to six known attacks, and the name can move again. (C) is right when the instructions have changed. They were v8 on both days. (D) makes the list green again, but the worker would still accept these attacks. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Claude docs: Model IDs and versioning](https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions)

</details>

## Submission checklist

- [ ] **Paper N:** Mock A and Mock B sat in 120 minutes each, scored.
- [ ] **Paper S:** Mock A and Mock B sat in 60 minutes each, scored.
- [ ] **Gate:** checked per paper, or a revision plan for any paper not yet ready.
- [ ] **Booking:** PCCD-F booked; CCNA and SecAI+ planned for after each paper passes.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-36-done` and pushed to your fork.

## References

- [PCCD-F exam guide](../docs/pccd-f-exam-guide.md)
- [Cisco CCNA](https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html)
- [CompTIA SecAI+](https://www.comptia.org/en-us/certifications/secai/)

---

[← Step 35](../step-35-revise-weak-domains/README.md) · [Roadmap](../README.md#roadmap)
