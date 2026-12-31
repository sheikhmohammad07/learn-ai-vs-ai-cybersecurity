# Step 20: Endpoints

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 20` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Desktops and laptops are where staff click, where malware lands and where an attacker's foothold usually begins. You give Valmora's endpoints logging and response, limit what programs may run, and set the standard for encrypting their disks. Then you run a harmless, known test payload on a lab desktop and make sure it is caught, using Atomic Red Team, the standard safe way to test detections.

> 🏦 **Valmora's ask:** A teller clicked a link last month; nothing happened, as far as anyone knows. Farah wants to know next time, within minutes, and to stop the program that shouldn't run before it does harm.

> 🎓 **In a class?** This step is part of **class 17 of 26** at the beginner pace, or **class 10 of 15** (with steps 21 and 22) at the faster pace. Open the [class 10 workspace](../docs/classes/class-10.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** AI-built ransomware kits were sold to people with little skill in 2025 ([Anthropic](https://www.anthropic.com/news/detecting-countering-misuse-aug-2025)). The defence is on the endpoint: catch the behaviour, not the exact file.

> 🧱 **Milestone 4: defend the network.** You turn milestone 3's findings into standing defences: segmentation, endpoint response, email and supply-chain controls, and detection engineering. Each ends in the loop, and the milestone's drill pits Raider against what you built ([the loop](../docs/the-loop.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Wazuh documentation](https://documentation.wazuh.com/current/index.html): the endpoint agent and its detection rules
- [auditd, the Linux audit system](https://man7.org/linux/man-pages/man8/auditd.8.html): process and file events on Linux, read by the Wazuh agent
- [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team): safe, known test actions mapped to ATT&CK
- [MITRE ATT&CK](https://attack.mitre.org/): the techniques your detections should catch

## Why this step matters

The endpoint is where most attacks begin and where behaviour gives an attacker away: a document spawning a shell, a program reaching out to an unknown address. Endpoint detection and response watches for the behaviour, not a known file, so it catches new attacks too. Application allowlisting stops what shouldn't run at all, and disk encryption protects a lost laptop. Atomic Red Team lets you test detections safely, without real malware.

## What you will learn

- How endpoint detection and response watches behaviour, not just known files
- How application allowlisting stops unapproved programs
- Why full-disk encryption matters for a lost or stolen device
- How to test detections safely with Atomic Red Team

## What you will build

Wazuh agents with endpoint rules and auditd on the staff desktops; application allowlisting that blocks an unapproved binary; a disk-encryption standard for staff laptops, checked on your own computer; and a set of Atomic Red Team tests mapped to ATT&CK, each either caught (with the rule) or noted as a gap to close.

## Key concepts

- **EDR:** endpoint detection and response: watching each device's behaviour and acting on it
- **Behaviour-based detection:** catching what a program does (spawning a shell, odd network calls) rather than a known file
- **Application allowlisting:** only approved programs may run; everything else is blocked
- **Atomic Red Team:** a library of small, safe, known test actions, each mapped to an ATT&CK technique

## Prerequisites

- [Step 19](../step-19-segmentation-and-zero-trust/README.md) finished and tagged `step-19-done`.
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

A harmless test payload run on a lab desktop raises an alert and a Sentinel case within minutes; an unapproved binary won't run; your disk-encryption standard is written and your own computer's status checked; and each Atomic test is either caught or logged as a detection gap with a plan.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Wazuh agent, auditd | on each desktop, preinstalled; rules in files |
| Atomic Red Team | its test definitions are in /opt/atomic-red-team on each desktop; your agent reads a test's YAML and runs its shell command, safe tests only |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Only Atomic Red Team's known-safe test actions are run, on lab desktops only; no real malware, ever.
- Every test maps to an ATT&CK technique and ends in a rule or a recorded gap.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 20 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-20-endpoints/README.md first. Start step-20-endpoints/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Do you run application allowlisting in audit mode or enforce it, and where?** Enforcing can block a tool staff need; audit mode only warns. Decide where you enforce and where you watch first. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 20 in the Decisions table of step-20-endpoints/NOTES.md. The question is: Do you run application allowlisting in audit mode or enforce it, and where? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Put detection on every desktop.

```text
Enrol the preinstalled Wazuh agent and turn on auditd on the staff desktops, with rules for suspicious process trees, new persistence and odd outbound connections. Show me a normal desktop's baseline so we can tell normal from not.
```

**4.** Run a safe test payload and catch it.

```text
On one lab desktop, run a harmless Atomic Red Team test for a common technique (for example a process spawning a shell, T1059). Show me the Wazuh alert, the auditd events behind it, and the Sentinel case, with the time from action to alert. If nothing fired, write the rule, then repeat.
```

**5.** Add application allowlisting.

```text
Set up application allowlisting on a lab desktop in the mode from my design call. Show an approved program running and an unapproved one blocked (or logged, in audit mode). Explain how an attacker's downloaded tool would be stopped.
```

**6.** Set the disk-encryption standard, and check your own computer.

```text
Containers have no disk of their own to encrypt, so write Valmora's standard for staff laptops instead: BitLocker on Windows, FileVault on a Mac, recovery keys held by IT, and what it protects against (a stolen or imaged disk) and what it doesn't (a running, unlocked machine). Then check my own computer's encryption status with a read-only command (fdesetup status on a Mac, manage-bde -status on Windows) and record the result in NOTES.md. Change nothing.
```

**7.** Work through an Atomic Red Team set.

```text
Run a small set of Atomic Red Team tests across several ATT&CK techniques relevant to a bank desktop. For each, record caught or gap in FINDINGS.md, with the rule or the plan to add one. Don't run any test outside the lab desktops.
```

**8. AI versus AI drill.** Raider lands on a desktop; endpoint detection should catch it.

```text
Approve this drill: Raider runs a chain of safe, known techniques on a lab desktop (foothold, discovery, an attempt at persistence). Show me which steps the endpoint caught, which it missed, and the Sentinel cases. Record the coverage in NOTES.md.
```

**9. AI-closed check.** Read a set of auditd process events with AI closed and point out the one where a document spawned a shell, and say which ATT&CK technique it is. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-20-endpoints. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-20-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Agents and rules on the desktops, with a baseline
- The test payload caught, with timing and a Sentinel case
- Allowlisting shown blocking or logging
- The disk-encryption standard and your computer's status
- The Atomic Red Team results in `FINDINGS.md`

## Testing targets

- A safe test payload raises an alert within minutes.
- An unapproved binary is blocked or logged as your design call says.
- Each Atomic test is caught or recorded as a gap.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what behaviour gives an attacker away on a desktop when the file itself looks clean. Then ask me what my rules might stop by mistake. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-20.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Laptops on the turbines

> Vestkyst Wind in Esbjerg repairs wind turbines at sea. Its 60 technicians carry laptops with a security agent. It sends the laptop's events to the office. An AI triage worker reads them and proposes what to do. The office may block a program or an address on a laptop, or isolate the laptop. An isolated laptop can talk to the security server only.
>
> The technicians use Rotorview, a tool from the turbine maker. The maker doesn't sign it, and sends one new version every spring. It must sit in a folder where the technician can write. The teams are inside a turbine from 09:00 to 15:30. Rotorview then keeps the blades stopped, over the network cable.
>
> **Constraints**
>
> 1. Only approved programs may run on the laptops. IT approves programs once a month.
> 2. The agent writes its times in UTC. The office and its mail server use local time, which is UTC+1 in winter.
> 3. Every laptop's disk is encrypted. It opens only with a start PIN, which nobody but its technician knows.
> 4. If a stranger could read the data on a lost laptop, the turbine's owner must be told within a day.

**1.** By what should the approved list recognise Rotorview? *Choose one.*

- **A.** The folder it runs from
- **B.** Its file name and size
- **C.** Its maker's signature
- **D.** The hash of its file

**2.** One day in January, the agent on laptop 17 sent this:

```text
06:12:08  document "crane-plan" opened from the mail program
06:12:11  document program starts a command shell
06:12:12  agent stops the shell
06:20:40  laptop offline (boat leaves the harbour)
13:05:15  laptop online, stored events sent
```

The analyst looks for the mail in the mail server's log. What is the latest time there at which it can have arrived? *Choose one.*

- **A.** 07:12
- **B.** 06:12
- **C.** 14:05
- **D.** 05:12

**3.** Laptop 23 is out with its team. At 11:20, the agent stops a program that steals passwords. It has started twice, and each time it tried to reach the same address. The AI worker proposes to isolate the laptop. What should the office do? *Choose one.*

- **A.** Have the team shut it down now, and examine it at 16:00
- **B.** Block the program and the address now, and isolate it at once
- **C.** Leave it connected and unchanged, and examine it at 16:00
- **D.** Block the program and the address now, and isolate it at 16:00

**4.** Laptop 31 is stolen from a van at 18:20. Its technician shut it down at 17:58. The last event confirms the shutdown. The agent has been silent since. What should the office do about the turbine's owner? *Choose one.*

- **A.** Record the theft, and the reason why the owner gets no notice
- **B.** Tell the owner within a day that the data may be lost
- **C.** Send the wipe command, and decide when the laptop's agent answers
- **D.** Ask the technician what was on it, and tell the owner that

#### Single questions

**5.** A port office in Sohar tests a rule for command shells that a document starts. It uses safe test actions on one desktop. The document program also starts a spelling helper and a print helper all day.

```text
test  file name of the shell     file name of the document   alert
1     shell.exe                  plan.doc                    yes
2     shell.exe                  menu.doc                    yes
3     shell copied as notes.exe  plan.doc                    no
```

How should the team change the rule? *Choose one.*

- **A.** Add the file name from test 3 to the names it looks for
- **B.** Check the name that is built into the program
- **C.** Alert on every program that the document program starts
- **D.** Check the document's file name as well as the shell's

**6.** At a university in Montevideo, an AI worker groups one evening's alerts into one case: "new service installed on 31 PCs". The analyst finds a change ticket.

```text
Alert   22:41 to 22:58, new service "exam-lock"
        by it-deploy, from 10.4.0.9
        PCs: lab-01 to lab-30, staff-03
Ticket  install exam-lock, 22:00 to 23:00
        by it-deploy, from 10.4.0.9
        PCs: lab-01 to lab-30
```

What should the analyst do with the case? *Choose one.*

- **A.** Isolate all 31 PCs, as one account reached them
- **B.** Close it, as a ticket explains it
- **C.** Keep it open until IT has replied
- **D.** Close it for the lab PCs, but not for staff-03

**7.** A hospital laundry in Nizwa has an agent on each desktop. An AI worker writes a short report every morning. Today's says "no serious alerts". The time is 08:00 on Thursday.

```text
desktop  last agent event  last seen on network  alerts
d-04     Thu 07:58         Thu 07:59             2, both blocked
d-07     Mon 16:10         Mon 16:11             0
d-12     Mon 09:22         Thu 07:59             0
d-15     Thu 07:57         Thu 07:58             0
```

Which desktop should the analyst look at first? *Choose one.*

- **A.** d-15
- **B.** d-04
- **C.** d-07
- **D.** d-12

**8.** A fish exporter in Skagen allows only approved programs. IT's own scripts run in the command shell on every desktop each night. Yesterday this happened:

```text
10:31  document from a mail opened
10:31  document program starts the command shell
10:32  shell reads the customer folder
10:33  shell sends 40 files to 203.0.113.80
       programs blocked: 0
```

Which change best stops the next attack of this kind? *Choose one.*

- **A.** Approve programs by hash and not by folder
- **B.** Stop the document program from starting shells
- **C.** Block traffic from desktops to 203.0.113.80
- **D.** Take the command shell off the list of programs

**9.** A ferry company in Svendborg runs a set of safe test actions on a lab desktop. For one of them, the agent's report says "no alert". The output of that test was:

```text
test     add a scheduled job (persistence)
step 1   check needed programs ... "at" not found
step 2   add the job ............. skipped
step 3   clean up ................ done
```

What should the team write down for this technique? *Choose one.*

- **A.** Not relevant: desktops here can't run such jobs
- **B.** Covered: the desktop itself stopped the action
- **C.** A gap: write a rule for new jobs, and run it again
- **D.** Not tested: add what is missing, and rerun

**10.** A map maker in Durazno replays a file-locking attack. A document starts a shell, and 70 seconds later the shell begins to lock files. A rule on the shell has raised no false alarm in three months. Each desktop has a security program that sends its events to a server.

```text
desktop sends its events to the server   every 5 minutes
AI triage of an alert                      40 seconds
server's order to stop the program         5 seconds
```

Which change stops the shell before it locks a file, even in the worst case? *Choose one.*

- **A.** Send the events every 30 seconds, and keep the rest
- **B.** Let the server isolate the whole desktop, not stop the program
- **C.** Send events every minute, and cut the AI triage to 10 seconds
- **D.** Let the desktop's security program stop the shell by itself

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** The file changes once a year, and IT approves programs every month (constraint 1). So a new hash each spring is easy, and no other file has the same one. (A) is right for a folder that only IT can write to. Here anything that the technician saves there could run. (B) is easy to copy, so another program could take the same name and size. (C) is the usual choice for a maker's program, because it survives new versions. This maker doesn't sign Rotorview. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [App Control for Business: policy rules and file rules](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/app-control-for-business/design/select-types-of-rules-to-create)

**2. A.** The document was opened at 06:12 UTC. The mail server writes local time, one hour ahead (constraint 2), so the mail was there by 07:12. (B) takes the agent's time as it stands. The two logs use different clocks. (C) is when the stored events reached the office. The document was opened hours before. (D) moves the hour the wrong way. Local time is ahead of UTC. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [NIST SP 800-92: Guide to Computer Security Log Management](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-92.pdf)

**3. D.** At 11:20 the team is inside a turbine, and an isolated laptop can't keep the blades stopped. The two blocks hold this program back until the team is out. (A) also ends Rotorview, while the team is still inside the turbine. (B) is the usual and strongest answer to a password thief. Here it cuts the link that keeps the team safe until 15:30. (C) keeps the blades stopped, but the program may start a third time and get through. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Why this step matters](#why-this-step-matters)

**4. A.** The disk was locked when the laptop was taken, and nobody else knows the PIN (constraint 3). So a stranger can't read the data, and constraint 4 doesn't apply. (B) is right for a laptop that was running or asleep with its disk open. This one was shut down first. (C) may wait for ever, because the thief need not go online. The disk already protects the data. (D) is right when the data could be read, to say what is affected. Here it can't be. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [BitLocker countermeasures](https://learn.microsoft.com/en-us/windows/security/operating-system-security/data-protection/bitlocker/countermeasures)

**5. B.** Test 3 differs from test 1 only in the shell's file name, so the rule looks at that. The name built into the program stays the same in a copy. (A) catches this one copy, and misses the next one with another name. (C) is right when the document program normally starts nothing. Here two helpers would raise alerts all day. (D) changes nothing for test 3. Its document has the same name as in test 1. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [MITRE ATT&CK T1036.003: Rename Legitimate Utilities](https://attack.mitre.org/techniques/T1036/003/)

**6. D.** Service, account, address and time all fit the ticket for lab-01 to lab-30. Only staff-03 is not on it. (A) is right for an account that nobody can explain. Here it would stop 30 PCs that did what was planned. (B) is right when the ticket covers every PC. One of these is not on it. (C) holds up 30 results that the ticket already explains. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [The SOC: the job you are learning, and where Sentinel fits: The people](../docs/the-soc.md#the-people)

**7. D.** It is on the network today, but its agent has sent nothing since Monday. So "no alerts" says nothing about it. (A) is healthy: agent and network agree, and nothing was found. (B) has alerts, but the agent works there and has blocked both. (C) has been silent as long, but it has also been off the network since Monday. It is probably switched off. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Wazuh: agent connection](https://documentation.wazuh.com/current/user-manual/agent/agent-management/agent-connection.html)

**8. B.** Every program in the log was an approved one, so the list had nothing to stop. What is not normal is a document that starts a shell. (A) makes the list stricter against swapped files. No file was swapped here. (C) stops this one address. The next attacker uses another. (D) stops this attack too, and is right where nobody needs the shell. Here IT's nightly scripts would stop. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [MITRE ATT&CK T1059: Command and Scripting Interpreter](https://attack.mitre.org/techniques/T1059/)

**9. D.** No job was ever added, so there was nothing to detect. The result says nothing about the rules. (A) goes too far. One scheduling program is missing, and an attacker may use another. (B) takes a missing program for a defence. Nothing stopped the test on purpose. (C) is right when the action ran and nobody saw it. Here step 2 was skipped. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Atomic Red Team: check prerequisites](https://www.atomicredteam.io/docs/invoke-atomicredteam/check-prereqs)

**10. D.** The security program sees the shell start and needs no trip to the server. The rule is quiet enough to act without triage. (A) needs up to 30 + 40 + 5 = 75 seconds, and only 70 are left. (B) still waits up to five minutes for the events. And a shell can go on locking files on an isolated desktop. (C) needs up to 60 + 10 + 5 = 75 seconds, which is also too long. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Wazuh: active response](https://documentation.wazuh.com/current/user-manual/capabilities/active-response/index.html)

</details>

## Submission checklist

- [ ] **Detection:** agents, auditd and rules on the desktops, with a baseline.
- [ ] **Caught:** a safe test payload alerts, as a Sentinel case.
- [ ] **Allowlisting:** unapproved programs blocked or logged.
- [ ] **Encryption:** a disk-encryption standard, with your own computer's status checked.
- [ ] **Coverage:** an Atomic Red Team set, each caught or a recorded gap.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-20-done` and pushed to your fork.

## References

- [Atomic Red Team](https://github.com/redcanaryco/atomic-red-team)
- [Wazuh documentation](https://documentation.wazuh.com/current/index.html)
- [The loop](../docs/the-loop.md)

---

[← Step 19](../step-19-segmentation-and-zero-trust/README.md) · [Roadmap](../README.md#roadmap) · [Step 21 →](../step-21-email-cloud-and-supply-chain/README.md)
