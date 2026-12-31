# Step 14: See Everything, Then Think Like an Attacker

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 14` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Every machine and router now sends its logs to Wazuh, and Sentinel goes live: a lab bridge carries the lab's real alerts out to the Sentinel you built in steps 9 to 12, which explains each one in plain words. Then you think like an attacker on paper: a threat model of Valmora using the two chains (the attacker's Recon, Get in, Stay in, Steal, and the defender's Prevent, Detect, Respond), with attack trees and top risks mapped to MITRE ATT&CK. Milestone 2 ends with your defence.

> 🏦 **Valmora's ask:** Farah's rival bank was robbed through logins from thousands of addresses, and nobody saw the pattern because the logs were in forty places. She wants one place where everything is seen, a worker that reads it all night, and a ranked list of what to fix first.

> 🎓 **In a class?** This step is part of **class 13 of 26** at the beginner pace, or **class 8 of 15** (with steps 15 and 16) at the faster pace. Open the [class 8 workspace](../docs/classes/class-08.md) for the day's plan. In class: instructions 1 to 5. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 2. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 4 (Network services and security); SecAI+ 1 (Basic AI concepts related to cybersecurity), SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** Bank of Khyber, December 2026: about PKR 320 million taken, says Pakistan's cyber crime agency ([Profit, 15 Dec 2026](https://profit.pakistantoday.com.pk/2026/12/15/bank-of-khyber-cyberattack-nccia-arrests-suspect-in-multan-recovers-rs47-million-in-rs320-million-fraud-probe)), using AI tools and more than 6,000 IP addresses ([Times of Islamabad](https://timesofislamabad.com/18-12-2026/bank-of-khyber-hit-by-ai-driven-cyberattack-over-160-million-rupees-stolen/)). Only logs collected in one place show a pattern like that.

## Learn first

- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): what Sentinel may do alone, and what needs a person

**Official docs**

- [Wazuh documentation](https://documentation.wazuh.com/current/index.html): the SIEM: agents, findings and rules (version 5 differs from 4.x guides)
- [Suricata documentation](https://docs.suricata.io/en/latest/): network intrusion detection on the HQ router
- [auditd, the Linux audit system](https://man7.org/linux/man-pages/man8/auditd.8.html): process and file events on Linux, read by the Wazuh agent
- [MITRE ATT&CK](https://attack.mitre.org/): the attacker's moves, named the same way everywhere
- [A Tour of Go](https://go.dev/tour/): enough Go to read your bridge: do the Basics section

## Why this step matters

Detection is only as good as what you collect. A deleted log on one server is an attacker covering tracks, and if nobody notices, the next ten steps of defence don't matter. Connecting the lab to Sentinel makes the theme real: the AI defender now reads real alerts from a real (lab) attack surface. And a threat model on paper, before any attack, is how a team decides what to fix first instead of fixing what is loudest.

## What you will learn

- How Wazuh agents, syslog and Suricata feed one SIEM, and how Wazuh 5 differs from older guides
- How the lab bridge sends alerts out and lets only approved actions back in, and why it is written in Go
- How to threat-model with the two chains, attack trees and MITRE ATT&CK
- How to rank risks so the fixes go where they matter

## What you will build

Wazuh agents on every server and desktop, syslog from every router, Suricata's alerts (with Wazuh's Suricata rules turned on), auditd on the servers; the lab bridge connected to Sentinel so lab alerts become Sentinel cases; a rule that fires when a log is deleted; and `threat-model.md` with the two chains, three attack trees, the top ten risks mapped to ATT&CK, and the three you'd fix first.

## Key concepts

- **SOC:** a Security Operations Center: the team that watches a company's systems around the clock and answers attacks. This step starts yours ([the SOC](../docs/the-soc.md))
- **SIEM:** a system that collects logs from everywhere, correlates them and raises alerts
- **Lab bridge:** a small Go program inside the lab that sends alerts out to Sentinel over one signed outbound connection, and runs only approved actions from a short allow-list
- **Kill chain:** the attacker's steps in order: here, Recon, Get in, Stay in, Steal
- **Attack tree:** a goal at the top and every way to reach it below, so defences can be placed on each branch
- **MITRE ATT&CK:** a shared catalogue of attacker techniques, each with an id such as T1110 (brute force)

## Prerequisites

- [Step 13](../step-13-valmora-hq-start-map-harden/README.md) finished and tagged `step-13-done`.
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

A scan from Kali becomes a Wazuh finding and then a Sentinel case with a plain-words explanation, within five minutes; deleting a log on a server raises an alert; the bridge accepts no inbound connection; and your threat model names the three risks you would fix first, with reasons Farah could follow.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Wazuh | its API, and its MCP server where you enable one, for Sentinel and for your agent |
| Suricata and Zeek | the `ids` tool group on hq-rtr; Suricata's alerts read through Wazuh |
| The lab bridge | Go you write with your agent's help; your agent builds and tests it in the official `golang` container |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- The lab bridge is the lab's only outbound flow: one signed connection, synthetic alerts out, and only allow-listed actions back, each signed, checked and logged.
- Wazuh's generated passwords and the agent enrolment token stay in `lab/secrets/`.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 14 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-14-see-everything-think-like-an-attacker/README.md first. Start step-14-see-everything-think-like-an-attacker/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which three risks do you fix first, and why those?** From your threat model, choose three. The sharp question: which attack on your list would hurt Valmora most and is cheapest for an attacker? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 14 in the Decisions table of step-14-see-everything-think-like-an-attacker/NOTES.md. The question is: Which three risks do you fix first, and why those? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Start Wazuh and connect every source.

```text
Start Wazuh and the network sensors with lab/up.sh --soc --with ids. Enrol a Wazuh agent on every server and staff desktop with the enrolment token from lab/secrets/, send every router's syslog to it, turn on auditd on the servers (the Linux audit system, which Wazuh reads), and turn on Wazuh's Suricata rules, which are off by default in Wazuh 5. Show me each source arriving.
```

**4.** Make an attack visible: scan from Kali and follow it.

```text
From Kali only, run a quick nmap scan of the server VLAN. Then show me the Suricata alert, the Wazuh finding and its rule, and the time between the scan and the finding. Wazuh 5 may label this scan wrongly: tell me what label it gives and whether you agree.
```

**5.** Write your own rule for the label Wazuh got wrong.

```text
Write a Wazuh rule that labels the scan as reconnaissance (ATT&CK T1046, Network Service Discovery) instead of the label Wazuh gave it. Test it with a second scan and show me the new finding.
```

**6.** Delete a log, and make sure someone notices.

```text
On the file server, delete yesterday's auth log as an attacker covering tracks would. Show me whether any alert fired. If none did, add a file-integrity rule for the log folder and a rule for log clearing, then repeat and show the alert.
```

**7.** Write the lab bridge in Go. Sentinel is in TypeScript because it runs on Cloudflare; the bridge is in Go because it is installed on the client's own network, where one file with nothing else to install is an advantage ([why](../docs/building-in-go.md#why-the-lab-bridge-is-in-go)). You don't need to know Go already: ask your agent to explain each piece by comparing it with your TypeScript.

```text
Read docs/building-in-go.md first. Write lab/bridge/ in Go, as its own small module, with the standard library where you can: it reads new Wazuh findings, signs the exact bytes it sends with a bridge key from lab/secrets/, and sends them to Sentinel's ingest endpoint over one outbound HTTPS connection. It opens no port and accepts no actions yet. Decode every finding strictly and refuse what doesn't fit, because log text is untrusted. When Sentinel is unreachable, keep a limited number of findings, try again with growing waits, and never send one twice as new. Put signing examples in lab/bridge/testdata/ and test them in both languages, so that Go signs and Sentinel's TypeScript checks the same way. Build it with the official golang image, version pinned, as one static program in a minimal container called valmora-bridge, so that lab/down.sh stops it. Run go vet, the tests with the race detector, and govulncheck. Explain each piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**8.** Connect the lab to Sentinel through the bridge.

```text
Start the bridge and connect it to Sentinel. Then show me a lab scan becoming a Sentinel case with its explanation, and prove that nothing can connect into the bridge.
```

**9.** Model the threats on paper.

```text
Help me start threat-model.md. For Valmora, set out the attacker's chain (Recon, Get in, Stay in, Steal) and the defender's (Prevent, Detect, Respond), then three attack trees: steal money from customer accounts, read customers' data, stop the bank. Map each leaf to an ATT&CK technique id. I'll rank the risks myself; don't rank them for me.
```

**10. Go further (optional, not graded).** Build the bridge again in TypeScript, and compare. The Go bridge is the graded one, and the only one that gets step 31's approved actions.

```text
Read docs/building-in-go.md first and follow its rules. Write tools/bridge-ts/ in TypeScript with the same job as lab/bridge/, checked against the same signing examples. Run it in place of the Go bridge, never beside it. Compare the two: image size, memory, start time, how many packages each depends on, and what each does when Sentinel is unreachable for a minute. This version only sends findings: the approved actions in step 31 go into the Go bridge alone. Then put the Go bridge back, and help me write three lines on which one a client's network team would rather install. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**11. AI versus AI drill.** Sentinel explains a recorded day of the lab's own alerts.

```text
Replay the last day of Valmora's real lab findings through the bridge into Sentinel. For each case, compare Sentinel's explanation with the Wazuh finding and its raw events. Score each right, partly right or wrong, list what Sentinel missed, and record it in NOTES.md.
```

**12. AI-closed check.** Read a page of Wazuh findings with AI closed and say what happened, in order, and which ATT&CK technique each line shows. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**13. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-14-see-everything-think-like-an-attacker. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**14. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-14-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Every source reporting to Wazuh
- The scan followed from Suricata to Sentinel, with times
- Your reconnaissance rule and the log-deletion rule
- `lab/bridge/` in Go, with its test results and the no-inbound proof
- `threat-model.md`
- The drill score

## Testing targets

- A scan becomes a Sentinel case within five minutes.
- Deleting a log raises an alert.
- The bridge's Go tests pass, and Go and TypeScript agree on every signing example.
- Nothing can connect into the bridge; Kali still can't reach the internet.
- The cross-tenant suite still passes.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Pick one attack path and walk it with me, one move at a time. Ask me at each move which log would show it and whether Sentinel would see it. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-14.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: A short night in Galle

> Ruhunu Parcels sorts parcels in Galle, Sri Lanka. All its logs go to one SIEM, and an AI worker writes the first account of each case. In the morning, the team finds these lines about one night. They are printed as each device wrote them.
>
> ```text
> file server  01:52  sign-in by dilani from 10.8.5.20
> router       20:34  sign-in by admin from 10.8.5.20, 1st try
> sensor       20:28  10.8.5.20 scans ports on 14 machines
> file server  02:09  new account svc2, group admins
> file server  02:14  log of sign-ins emptied by svc2
> ```
>
> **Constraints**
>
> 1. The router and the sensor write UTC. The file server writes local time, which is five and a half hours ahead.
> 2. An agent on the file server tells the SIEM at once about new accounts and emptied logs. It sends all other lines at each full hour. The whole server is copied to a backup every ten minutes, at 02:00, 02:10 and so on.
> 3. The sorting team works until 02:30 and uses the file server all night. Its computers are in 10.8.5.0/24.
> 4. An inventory server, 10.8.9.5, scans all machines every hour. The admins sign in to the router only from 10.8.9.0/24.

**1.** In which order did these four things happen? *Choose one.*

- **A.** File server sign-in, router sign-in, port scan, new account
- **B.** File server sign-in, port scan, router sign-in, new account
- **C.** File server sign-in, new account, port scan, router sign-in
- **D.** Port scan, router sign-in, file server sign-in, new account

**2.** The team wants to see every sign-in to the file server in the eight minutes before the new account. Where should it look? *Choose one.*

- **A.** In the router's log of that time
- **B.** In one of the server's backups
- **C.** In the SIEM's own store
- **D.** In the server's present log

**3.** The AI worker writes: "An attacker on the internet guessed the router's password." What should the team write in its place? *Choose one.*

- **A.** A staff computer was used, with the right password
- **B.** Dilani used a staff computer and signed in to the router
- **C.** An attacker on the internet used the inventory server
- **D.** The sentence can stay, but the time must be local time

**4.** The team adds one alert rule. Which one would have fired first that night, and stays quiet on normal nights? *Choose one.*

- **A.** A sign-in to the file server after midnight
- **B.** A sign-in to the router from outside 10.8.9.0/24
- **C.** A log on the file server that is emptied
- **D.** A port scan by any machine other than 10.8.9.5

#### Single questions

**5.** A port company in Paita sends its routers' logs to a SIEM. Failed sign-ins arrive there, but successful ones never do. One router shows:

```text
logging trap warnings
logging host 10.20.0.5

local log:
%SEC_LOGIN-4-LOGIN_FAILED: Login failed [user: ops]
%SEC_LOGIN-5-LOGIN_SUCCESS: Login Success [user: ops]
```

The line to the SIEM is slow. Which change brings the missing messages, with as little else as possible? *Choose one.*

- **A.** Send up to level 5, notifications
- **B.** Open UDP port 514 along the whole way
- **C.** Send up to level 3, errors
- **D.** Send up to level 7, debugging

**6.** A dairy in Hamar has a small program that signs security findings, each with the time of signing, and sends them to its AI worker. The worker refuses a signature older than five minutes, so that nobody can send a stolen copy later. After a link failure of four hours, it refused 60 findings that had waited. What should the dairy change? *Choose one.*

- **A.** Accept findings without a signature for an hour after a link failure
- **B.** Accept a signature for a whole day, and refuse any finding that came before
- **C.** Drop findings that have waited for more than five minutes at the sender
- **D.** Sign each finding when it is sent, and keep the time it was seen inside

**7.** A private school in Tacna has listed its four main risks. It has money for one fix this year and wants the best yearly result after the price of the fix:

```text
risk                  loss if it   chance    chance    price
                      happens      now       after     of fix
fake supplier bills   $30,000      40%       10%       $4,000
files held to ransom  $400,000     5%        2%        $15,000
web page down         $5,000       60%       20%       $1,000
stolen laptop         $10,000      30%       10%       $500
```

Which risk should it fix? *Choose one.*

- **A.** Web page down
- **B.** Fake supplier bills
- **C.** Stolen laptop
- **D.** Files held to ransom

**8.** A museum in Tromso wants an alert when somebody deletes logs to hide their tracks. One quiet day shows two normal deletions and one test by the team:

```text
web-1  00:00:05  auth.log.8 deleted by /usr/sbin/logrotate
web-2  04:00:05  auth.log.8 deleted by /usr/sbin/logrotate
web-2  04:02:40  auth.log.1 deleted by /usr/bin/rm      (test)
```

Which rule should the museum use? *Choose one.*

- **A.** Alert if any log is deleted, whatever program does it
- **B.** Alert if any program but logrotate deletes a log
- **C.** Alert if two logs are deleted on one server in a minute
- **D.** Alert if a log is deleted at an hour other than midnight

**9.** A bus company in Kurunegala tests its AI worker at four settings. It gets 10,000 alerts a day. A person checks every alert that the worker marks as serious, and has time for 45 a day. The few real attacks can be left out of this sum.

```text
setting   harmless alerts marked serious   real attacks marked
1         2 percent                        100 of 100
2         0.9 percent                      98 of 100
3         0.4 percent                      95 of 100
4         0.05 percent                     60 of 100
```

Which setting should the company use? *Choose one.*

- **A.** Setting 1
- **B.** Setting 2
- **C.** Setting 3
- **D.** Setting 4

**10.** A furniture maker in Trujillo draws an attack tree and can pay for one defence now:

```text
Goal: a supplier's payment goes to a false bank account
  a  sign in as a clerk, with a stolen password
  b  send a clerk a false letter about a new account
  c  a clerk enters a new account for their own gain
```

Which defence stops the goal on the most branches? *Choose one.*

- **A.** A filter marks mail that comes from outside the company
- **B.** A second clerk calls the old number before any change
- **C.** A list of all the changes goes to the owner each month
- **D.** A code from the clerk's phone is needed at each sign-in

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** In UTC, the file server's 01:52 is 20:22 and its 02:09 is 20:39. The scan at 20:28 and the router at 20:34 lie between them. (A) follows the order in which the lines are printed. (C) sorts the printed times from low to high, without a look at the time zones. (D) takes all the times as one clock, with the evening before the night. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Step 06, Why this step matters](../step-06-network-services-and-security/README.md#why-this-step-matters)

**2. B.** Those minutes run from 02:01 to 02:09. The copy of 02:10 has them, and it was made before the log was emptied at 02:14. (A) shows sign-ins to the router, not to the file server. (C) is the usual place. But these lines were due at 03:00, and by then the log had been emptied (constraint 2). (D) starts again at 02:14, after it was emptied. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**3. A.** The sign-in came from 10.8.5.20, a computer of the sorting team, and it worked at the first try. That is not guessing from outside. (B) blames a person. The lines show Dilani's account on that computer, not who sat there or who ran it from afar. (C) mixes up two addresses. The scan came from 10.8.5.20, and the inventory server is 10.8.9.5. (D) is right when the source is an outside address with many failed tries before. Neither is true here. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**4. D.** The scan at 20:28 UTC is the first step that no normal night has. Only the inventory server scans (constraint 4). (A) also fires on every normal night, because the sorting team works until 02:30 (constraint 3). (B) is quiet on normal nights too, but it fires six minutes later. (C) is a good rule as well. That night it would have come last, 16 minutes after the scan. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**5. A.** A router sends the level that is set and all lower numbers. Warnings is 4, and a successful sign-in is logged at level 5. (B) is right when nothing arrives at all. The failed sign-ins use the same way, so it is open. (C) goes the wrong way. A lower number means more serious, so the failed sign-ins would stop too. (D) brings them too, with every message of levels 6 and 7 on a slow line. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Step 06, Key concepts](../step-06-network-services-and-security/README.md#key-concepts)

**6. D.** The signature then is always fresh, the five-minute rule stays, and the worker still learns when the finding was seen. (A) lets anyone send false findings in that hour, and an attacker can cause a link failure. (B) is right when the sender can't sign again. Here it gives a stolen copy a whole day if the first one never arrived. (C) keeps the rule, and loses four hours in which nobody was watching. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [The rails](#the-rails)

**7. B.** The fix takes 30 points off a $30,000 loss. That is $9,000 a year, and $5,000 after its price. (A) happens most often. Its fix saves $2,000 and costs $1,000, so $1,000 is left. (C) has the cheapest fix. It saves $2,000 for $500, so $1,500 is left. (D) is the largest loss, and its fix saves the most: 3 percent of $400,000 is $12,000. But that is less than its price of $15,000. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [NIST IR 8286A Rev. 1: Estimating Cybersecurity Risk](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8286Ar1.pdf)

**8. B.** The program is what tells the test from the daily work. The rule catches the test and stays quiet about both normal deletions. (A) catches the test too, but it brings two false alarms every day, and people stop reading them. (C) misses the test. More than two minutes lie between the two deletions on web-2, and one log is enough to hide tracks. (D) raises a false alarm on web-2 each day, as that server cleans up at four. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**9. C.** At 0.4 percent, about 40 harmless alerts a day are marked, and the person can check 45. It finds the most attacks among the settings that fit. (A) finds every attack in the test, but marks about 200 alerts a day. Most of them would wait unread. (B) gives about 90 alerts a day, twice what the person can check. (D) leaves only five checks a day, and misses 40 of 100 attacks while the person has time to spare. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [The SOC: the job you are learning, and where Sentinel fits: What goes wrong](../docs/the-soc.md#what-goes-wrong)

**10. B.** All three branches must change a bank account. The call by a second person stands at that point, whoever entered the change and why. (A) helps on branch b if the letter comes by mail. It does nothing on a and c. (C) sees all three, but only after up to a month, when the money has gone. (D) is a strong defence for branch a. On b and c, the clerk signs in as usual and has the phone. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

</details>

## Submission checklist

- [ ] **Collection:** agents, syslog, Suricata and auditd all reporting.
- [ ] **Rules:** your reconnaissance rule and the log-deletion alert.
- [ ] **Sentinel live:** lab alerts become Sentinel cases through the outbound-only Go bridge, and you can explain its code.
- [ ] **Threat model:** two chains, three attack trees, ATT&CK ids, your top three.
- [ ] **Drill:** the recorded day scored.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-14-done` and pushed to your fork.

## References

- [Wazuh documentation](https://documentation.wazuh.com/current/index.html)
- [MITRE ATT&CK](https://attack.mitre.org/)
- [Sentinel's architecture](../docs/sentinel-architecture.md)

---

[← Step 13](../step-13-valmora-hq-start-map-harden/README.md) · [Roadmap](../README.md#roadmap) · [Step 15 →](../step-15-recon-and-vulnerability-management/README.md)
