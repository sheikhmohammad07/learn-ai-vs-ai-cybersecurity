# Step 32: Incident Response and Governance

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 32` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You run a live incident on Valmora HQ from the first alert to the last report: the kill switch that turns off the app while branches keep working, isolating machines, capturing memory and disk with a chain of custody, notifying the regulator, the police and customers, and the post-mortem. Then you face the auditor: Valmora's controls mapped to ISO 27001, NIST CSF 2.0 and your country's banking regulator (the State Bank of Pakistan's framework as the worked example), a risk register, a profile that shows what is still missing, and a questionnaire answered with evidence.

> 🏦 **Valmora's ask:** When the rival bank was robbed, it took them three days to say what happened. Farah wants Valmora to know in an hour, tell the regulator on time, and show any auditor, with evidence, that the bank's controls work.

> 🎓 **In a class?** This step is part of **class 25 of 26** at the beginner pace, or **class 14 of 15** (with step 31) at the faster pace. Open the [class 14 workspace](../docs/classes/class-14.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 3 (AI-assisted security), SecAI+ 4 (AI governance, risk and compliance). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🌙 **Milestone 7: respond, govern and prove it.** Sentinel works the night shift, you run an incident end to end and answer an auditor, and the capstone takes everything to a second company. Every case in the bootcamp ends in a response; this milestone is where you prove yours ([Sentinel's scorecard](../docs/sentinel-architecture.md#the-scorecard)).

## Learn first

- [Chapter 11: When the Worker Goes Wrong](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/): handling an incident and running the post-mortem
- [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/): the first hour after data goes where it should not

**Official docs**

- [NIST SP 800-61r3: incident response](https://csrc.nist.gov/pubs/sp/800/61/r3/final): incident response, NIST SP 800-61r3
- [Velociraptor documentation](https://docs.velociraptor.app/): capturing evidence from machines
- [TheHive documentation](https://docs.strangebee.com/): Go further: a dedicated case-management server
- [MISP documentation](https://www.misp-project.org/documentation/): its JSON event format, which you export indicators in
- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework): the framework you map controls to
- [NIST CSF 2.0: Quick-Start Guide for Organizational Profiles](https://doi.org/10.6028/NIST.SP.1301): how to compare today's security with the security you want
- [ISO/IEC 27001](https://www.iso.org/standard/27001): the security management standard
- [State Bank of Pakistan: Enterprise Technology Governance and Risk Management Framework](https://www.sbp.org.pk/bprd/2017/C5.htm): the worked example: the State Bank of Pakistan's technology risk framework

## Why this step matters

Every case in this bootcamp ends with a response, and the response is where reputations are won or lost. A good one stops the harm fast, keeps evidence usable, tells the right people on time and learns without blame. Stopping early can be right even before you know everything: in December 2026, Bank of India suspended online transfers as a precaution while it investigated an attempted attack ([real cases](../docs/real-cases.md#the-december-2026-attacks-on-indias-banks)). Governance is the same discipline on a calendar: controls mapped to standards, risks in a register, and evidence ready before the auditor asks. Regulators judge banks on both. A control map starts from what you built, so it can't show what is missing. For that, you compare the bank's security today with the security it needs.

## What you will learn

- How to run an incident: contain, preserve evidence, eradicate, recover, report
- How to capture memory and disk with a chain of custody
- Who must be told, when, and how: regulator, police, customers
- How to map controls to ISO 27001, NIST CSF 2.0 and a regulator's rules, and answer an audit with evidence
- How to find what is still missing, and turn it into an action plan

## What you will build

An incident runbook with a kill switch (app off, branches on); a timed live drill on Valmora HQ run from Sentinel's incident case, with evidence captured by Velociraptor under a chain of custody; draft notifications to the regulator, the police and customers; a blameless post-mortem; and `governance/`: a control map to ISO 27001, NIST CSF 2.0 and your regulator's framework, a risk register, a security profile (today, target, the five biggest gaps and an action plan), and an auditor's questionnaire answered with links to evidence in your fork.

## Key concepts

- **Containment:** stopping an incident spreading while keeping evidence
- **Chain of custody:** a record of who handled evidence, when and how, so it stays usable
- **Kill switch:** a prepared way to turn off one service (the app) while the rest of the bank keeps running
- **Blameless post-mortem:** a review that finds causes in systems and processes, not in people
- **Control map:** each control linked to the standard clauses it satisfies and the evidence that proves it
- **Current and Target Profile:** two descriptions of a company's security in the same outcomes of NIST CSF 2.0, one of today and one of where it should be; the difference is the gap

## Prerequisites

- [Step 31](../step-31-sentinel-on-the-night-shift/README.md) finished and tagged `step-31-done`.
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

The drill runs from first alert to closure inside its time box, with the kill switch used, evidence captured with a chain of custody, notifications drafted on time and a post-mortem written; every answer in the auditor's questionnaire links to real evidence in your fork, or says that there is none; and you can name the bank's five biggest gaps and what closes each one.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Velociraptor | its API and command line, on lab machines only |
| MISP format | indicators exported as a MISP JSON event file; TheHive and a MISP server are a Go further |
| Sentinel | the first hour of the drill |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Notifications are drafts sent to no one.
- Evidence is captured only from lab machines.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 32 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-32-incident-response-and-governance/README.md first. Start step-32-incident-response-and-governance/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Who may press the kill switch, and when?** Name the roles and the conditions. The sharp question: what does it cost Valmora per hour if the app is off, and who carries that decision at 2 a.m.? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 32 in the Decisions table of step-32-incident-response-and-governance/NOTES.md. The question is: Who may press the kill switch, and when? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write the runbook and the kill switch.

```text
Write governance/incident-runbook.md: roles, the first hour minute by minute, the kill switch from my design call (turn off the mobile app and internet banking in the lab while branches and ATMs keep working), containment options, evidence rules and who is told when. Build the kill switch in the lab and show it working.
```

**4.** Run a timed live drill.

```text
Approve this drill plan: Raider runs an attack on Valmora HQ that reaches a server. Sentinel works the first hour; I lead the response from Sentinel's incident case. Start Velociraptor with lab/up.sh --with ir. Isolate the machine, capture its memory and disk with Velociraptor, record the chain of custody, and use the kill switch if my design call says so. Keep the timeline in the incident case and export it to timeline.md.
```

**5.** Draft the notifications.

```text
Read the Hargreaves Lansdown section of docs/real-cases.md first, and docs/reading-the-wave.md on telling confirmed facts from claims, forecasts and misframings, so each notification says only what the evidence supports and never overstates what is known. Then draft the notifications this incident needs: to the regulator (my country's, with the State Bank of Pakistan as the example), to the police cybercrime unit, and to affected (synthetic) customers, each with what to say and the deadline. Mark them as drafts sent to no one.
```

**6.** Write the blameless post-mortem.

```text
Help me structure the post-mortem: timeline, what went well, what didn't, causes in systems and processes (never people), and actions with owners. I'll write the conclusions myself.
```

**7.** Map the controls, find what is missing, and answer the auditor. The map comes first.

```text
Create governance/control-map.md linking each control built in this bootcamp to ISO 27001 Annex A, NIST CSF 2.0 functions and my regulator's framework, with the evidence file in my fork for each. Add a risk register.
```

Now compare the bank's security today with the security it needs. Change any outcome in the table that doesn't belong there, then fill in the targets and the priorities yourself, before you ask your agent about them. A target isn't always 5: choose the level that fits the risk, the regulator's rules and what the bank can pay for, and write one line on why.

```text
Write governance/security-profile.md, as NIST's quick-start guide for Organizational Profiles describes (https://doi.org/10.6028/NIST.SP.1301). Make a table of the 12 outcomes of NIST CSF 2.0 that matter most to Valmora, with at least one from each of the six functions. Copy each outcome's number and wording from the framework itself (https://doi.org/10.6028/NIST.CSWP.29), not from memory. Fill in the Current Profile only from my fork: what we do today, a rating from 1 (not started) to 5 (done and tested), and the evidence file or "no evidence". Leave the target, the priority and the reason of each outcome empty, and stop. I fill them in.
```

```text
I've filled in the targets and the priorities in governance/security-profile.md. Challenge any that doesn't fit the risk register, but don't change it. Then list the five biggest gaps and draft an action plan: for each action its priority, its owner (a role at Valmora, not a real person), its deadline and what it needs. I decide what goes into the plan.
```

Then face the auditor.

```text
Write the 15 questions that an auditor would ask Valmora, based on my regulator's framework, in governance/auditor-questionnaire.md, and show them to me. After my yes, answer them one by one, each answer linking to evidence. Mark any question where we have no evidence, and link it to its gap in governance/security-profile.md if it has one.
```

**8. AI-closed check.** Given an incident timeline with AI closed, say what should have happened in the first fifteen minutes that didn't, and why. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-32-incident-response-and-governance. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-32-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The runbook and the kill switch shown working
- The drill timeline exported from the incident case
- Evidence captured with a chain of custody
- Draft notifications
- The post-mortem
- `governance/` with the control map, risk register, security profile with its action plan, and answered questionnaire

## Testing targets

- The drill closes inside its time box, with every step recorded.
- Every questionnaire answer links to evidence, or says there is none.
- The security profile covers all six CSF functions, and each rating links to evidence or says there is none.
- The kill switch turns off the app and leaves branches working.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Take me back to one moment of the incident. Ask me what I knew, what I decided and what I would have lost by waiting. Then ask me how the report helps without blaming anyone. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-32.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Ski passes after midnight

> Firnwald Lifts, near Schladming, sells ski passes in a web shop and at six desks. The shop sells for 200 euros an hour at night, and for 9,000 euros an hour from 07:00.
>
> The shop's server holds names and email addresses. Card numbers stay with a card service, and the shop never sees them. One switch closes only the shop. The server room has a battery for 30 minutes.
>
> At 02:00 on Saturday, an AI worker reports that somebody is inside the shop's server. The firewall's log shows that a file, customers.csv, left it for an address abroad at 01:55.
>
> **Constraints**
>
> 1. The lead on duty may close the shop alone when the closure will cost less than 5,000 euros in all. Above that, the sales director decides, and always answers within 15 minutes.
> 2. A full copy of a server's memory takes 40 minutes, and is useless if it breaks off. A list of running programs and open connections takes 3 minutes. The disk keeps its data without power.
> 3. The card service must hear about a break-in within 24 hours after a person at Firnwald has confirmed that customer data was read.

**1.** The AI worker proposes to close the shop. The lead expects that it must stay shut from 02:00 to 08:00. What should the lead do first? *Choose one.*

- **A.** Close the shop, and then tell the director
- **B.** Accept the proposal, and log who agreed
- **C.** Call the director, and act on the answer
- **D.** Watch the server until the director is at work

**2.** At 02:20, the power in the server room fails. The AI worker lists four next steps for the shop's server. Which one should the lead approve first? *Choose one.*

- **A.** The full copy of the server's memory
- **B.** The full copy of the server's disk
- **C.** A clean shutdown of the server
- **D.** The list of programs and connections

**3.** In the morning, the AI worker writes: "The card data of 3,100 customers was stolen." It names this evidence:

```text
01:52  shop server  query on table customers, 3,100 rows returned
01:53  shop server  the rows saved as customers.csv
```

What should the report say, with all that is known? *Choose one.*

- **A.** A query ran, but no customer data was read
- **B.** Names and emails were read and copied out
- **C.** Names and emails were read; copying is not known
- **D.** Card numbers were read; copying is not known

**4.** The query ran at 01:52. The AI worker reports a theft at 02:05. The lead checks the logs, and at 05:40 agrees that customer data was read. The director reads the lead's report at 09:00. Until when on Sunday may Firnwald inform the card service? *Choose one.*

- **A.** 09:00
- **B.** 02:05
- **C.** 01:52
- **D.** 05:40

#### Single questions

**5.** A pharmacy wholesaler in Linz belongs to a group that shares signs of attacks. Every member blocks a shared entry at once, for 90 days. After an attack, the AI worker prepares four entries:

```text
a  198.51.100.20         sent the bad file; also serves 4,000 other sites
b  invoice-lnz.example   made two days before the attack, seen only in it
c  10.4.8.15             the first PC that was infected
d  203.0.113.77          test scanner of the wholesaler's own hired testers
```

Which entries should go out to the group? *Choose one.*

- **A.** a and b
- **B.** Only b
- **C.** b and d
- **D.** a, b and c

**6.** An airline office in Casablanca is asked by its auditor: "Did you check admin rights in 2026 as often as your policy asked?" The files show:

```text
Policy v1   until 30 June 2026     once in every quarter
Policy v2   from 1 July 2026       once in every half-year
Check 1     14 February 2026       signed by the finance lead
Check 2     11 May 2026            signed by the finance lead
Check 3     9 November 2026        signed by the finance lead
```

What should the office answer? *Choose one.*

- **A.** Yes, after a late check for the summer
- **B.** No, since the third quarter has no check
- **C.** Yes, with the three checks and both policies
- **D.** Yes, with the three checks and policy v2

**7.** A tile maker in Fez keeps its mail with a cloud provider. The staff also open it from home. Samira was in the office all day. The AI worker must propose the next step from this record:

```text
09:58  mail   Samira's mailbox: session opened from 203.0.113.50 (abroad)
10:02  PC-7   bad program found (Samira's PC)
10:05  PC-7   cut off from the office network
10:26  mail   Samira's password changed
10:41  mail   900 messages read, in the session of 09:58
```

Which step stops the reading? *Choose one.*

- **A.** End every open session of the mailbox
- **B.** Take PC-7 off the network once again
- **C.** Change the mailbox password once more
- **D.** Block 203.0.113.50 at the office firewall

**8.** A ferry company in Kagoshima wants every attack contained within 60 minutes. Two managers must agree before a machine is cut off. The review of the last three attacks shows, in minutes after the alert:

```text
            opened by    first manager   second manager   machine
            an analyst   agrees          agrees           cut off
attack 1        4             11               96            101
attack 2        6             15               81             84
attack 3        3              9               88             92
```

Which change should the review propose? *Choose one.*

- **A.** Prepare a button that cuts a machine off
- **B.** Name a deputy for each of the managers
- **C.** Let the AI worker raise its alerts earlier
- **D.** Put a second analyst on every shift

**9.** A port in Tangier holds copies of an attacked server's disk. The server itself was built new at 12:30. The record shows:

```text
09:10  copy A from the server's disk    hash 7c1e   put in the safe
09:40  copy B made from A               hash 7c1e
10:30  copy C made from B               hash 7c1e   put in a drawer, signed
11:00  the AI tool reads B, and writes its notes on it
13:30  check: A hash 91aa (disk damaged), B hash 44d0, C hash 7c1e
```

The police ask for a copy of the evidence. From what should it be made? *Choose one.*

- **A.** From copy C
- **B.** From copy A
- **C.** From copy B
- **D.** From the server

**10.** A software house in Vienna runs a booking system for 30 dental clinics. The patients are the clinics' patients, and the house works only on the clinics' orders. A stranger has read the bookings of four clinics. Under the GDPR, whom must the house inform without undue delay? *Choose one.*

- **A.** The four clinics
- **B.** All of the 30 clinics
- **C.** The four clinics' patients
- **D.** The data authority

### Answers

<details>
<summary>Show the answers</summary>

**1. C.** Five hours at 200 euros and one hour at 9,000 make 10,000 euros. That is over the lead's limit, and the director can be reached in minutes (constraint 1). (A) is right when the whole closure stays under 5,000 euros. The hour from 07:00 alone costs more than that. (B) treats a proposal as a decision. The lead's own limit still holds, whoever proposed the step. (D) leaves the intruder inside for hours, although the director answers the phone at night too. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Instructions](#instructions)

**2. D.** The full copy needs 40 minutes, and the battery ends after 30. The short list still saves a useful part of what is in the memory (constraint 2). (A) is the usual first step, and gives more. Here it breaks off after 30 minutes, and nothing usable is left. (B) saves what the power cut can't harm. The memory would be lost in the meantime. (C) keeps the disk safe, but everything in the memory is gone. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [RFC 3227: guidelines for evidence collection](https://www.rfc-editor.org/rfc/rfc3227.txt)

**3. B.** The query returned the customers' rows, and the shop holds only names and email addresses. The firewall's log shows the same file on its way out two minutes later. (A) takes the query for a try that failed. The first line shows that the rows were returned. (C) is right when only the server's own lines are known. The firewall's log adds what happened to the file. (D) repeats the AI worker's mistake. The shop never has the card numbers. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Reading the wave: confirmed, claimed, and misframed: How to read each line](../docs/reading-the-wave.md#how-to-read-each-line)

**4. D.** The time runs from the moment when a person at Firnwald has confirmed the reading (constraint 3). The lead did that at 05:40. (A) starts with the director. The constraint asks for a person at Firnwald, and the lead was the first. (B) starts with the AI worker's alert. The AI worker is not a person at Firnwald. (C) starts with the event itself, before anybody at Firnwald knew of it. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Instructions](#instructions)

**5. B.** The members block every entry at once. Only b belongs to the attacker and to nobody else. (A) adds an address that did take part in the attack. But blocking it would cut the members off from 4,000 other sites. (C) adds the wholesaler's own testers, who did nothing to the other members. (D) adds the shared address, and an internal address that means nothing in another network. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [NIST SP 800-150: Guide to Cyber Threat Information Sharing](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-150.pdf)

**6. C.** Version 1 asked for a check in each of the first two quarters, and version 2 for one after June. All three exist, and the auditor needs both versions to see that. (A) adds a check that no policy asked for. The one in November covers the whole half-year. (B) applies v1 to the summer, when it was no longer in force. (D) has the right answer, but v2 alone doesn't show which rule held in February and May. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Key concepts](#key-concepts)

**7. A.** The messages were read in a session that was opened before the password changed. A new password doesn't close it. (B) is already done at 10:05, and the reading went on after that. (C) is right when somebody signs in with the new password. Nobody did: the old session went on. (D) doesn't touch this traffic. It runs from outside to the cloud provider, and never passes the office. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**8. B.** More than an hour passes each time between the first and the second yes. All the other parts take less than ten minutes. (A) saves at most the last three to five minutes. (C) is right when the attack is seen late. The time here is lost after the alert. (D) is right when alerts lie unread. Here an analyst opens each one within six minutes. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Key concepts](#key-concepts)

**9. A.** C still has the hash of the first copy, so its content is unchanged. Its place and signature are in the record too. (B) is the usual choice, since it came first and lay in the safe. But its hash has changed, so its content is no longer the same. (C) holds the AI tool's notes, and its hash has changed. (D) was built new at 12:30, so the traces of the attack are gone. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**10. A.** The house handles the data for the clinics, so it is their processor. It must inform them, and each clinic then decides about the authority and the patients. (B) goes beyond this duty. The data of the other 26 clinics wasn't read. (C) can be a clinic's duty when the risk is high. The house has no order to write to them. (D) is the duty of the one who decides on the data, usually within 72 hours. Here that is each clinic. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [EDPB guide for small business: data breaches](https://www.edpb.europa.eu/sme-data-protection-guide/data-breaches_en)

</details>

## Submission checklist

- [ ] **Runbook and kill switch:** written and shown working.
- [ ] **Drill:** timed, from the incident case, evidence with chain of custody.
- [ ] **Notifications:** drafts with deadlines, sent to no one.
- [ ] **Post-mortem:** blameless, with actions and owners.
- [ ] **Governance:** control map, risk register, questionnaire answered with evidence.
- [ ] **Security profile:** 12 outcomes today and as a target, with my own targets and priorities, the five biggest gaps and an action plan.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-32-done` and pushed to your fork.

## References

- [NIST SP 800-61r3](https://csrc.nist.gov/pubs/sp/800/61/r3/final)
- [Velociraptor](https://docs.velociraptor.app/)
- [NIST CSF 2.0](https://www.nist.gov/cyberframework)
- [NIST SP 1301: Organizational Profiles](https://doi.org/10.6028/NIST.SP.1301)
- [Reading the wave: confirmed, claimed, misframed](../docs/reading-the-wave.md)

---

[← Step 31](../step-31-sentinel-on-the-night-shift/README.md) · [Roadmap](../README.md#roadmap) · [Step 33 →](../step-33-capstone-secure-another-company/README.md)
