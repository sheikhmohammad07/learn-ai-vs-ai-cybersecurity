# Step 22: Detection Engineering

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 22` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You turn defence into something measured. You write detection rules and network intrusion detection, test them by replaying milestone 3's attacks, and hold yourself to a false-alarm budget. Then you put the thesis to the test: Sentinel is benchmarked against rules alone on the same data, and you report where each wins. The step's hard lesson is alert fatigue: in one test a scan raised more than 1,900 alerts before a rule was tuned, and one after. Milestone 4 ends with your defence.

> 🏦 **Valmora's ask:** Farah's team drowns in alerts and still misses the real one. She wants detections that catch the attacks that matter, few enough false alarms that people still read them, and an honest answer to whether the AI defender beats plain rules.

> 🎓 **In a class?** This step is part of **class 19 of 26** at the beginner pace, or **class 10 of 15** (with steps 20 and 21) at the faster pace. Open the [class 10 workspace](../docs/classes/class-10.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 4. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** The bootcamp's thesis, 'only AI can defend against AI', is tested here, not assumed. You test whether the AI defender beats plain rules on this evidence, and you earn credit for an honest verdict whichever way it falls.

> 🧱 **Milestone 4: defend the network.** You turn milestone 3's findings into standing defences: segmentation, endpoint response, email and supply-chain controls, and detection engineering. Each ends in the loop, and the milestone's drill pits Raider against what you built ([the loop](../docs/the-loop.md)).

## Learn first

- [Chapter 24: Evaluating AI Workers](https://agentfactory.panaversity.org/building-ai-workers/evaluating-ai-workers/): evals: measuring a worker against a labelled set with a threshold

**Official docs**

- [Sigma rules](https://sigmahq.io/docs/basics/rules.html): detection rules in a portable format
- [Suricata documentation](https://docs.suricata.io/en/latest/): network intrusion detection rules
- [Zeek documentation](https://docs.zeek.org/en/current/): rich network logs to detect on
- [MITRE ATT&CK](https://attack.mitre.org/): the techniques your rules should map to

## Why this step matters

Anyone can write a rule that fires; the craft is writing rules that catch real attacks without burying the team in noise. A detection that fires thousands of times is worse than none, because people stop reading. Replaying real attacks measures a rule honestly, and benchmarking Sentinel against rules alone turns the bootcamp's slogan into a number you can defend either way.

## What you will learn

- How to write detection rules in Sigma and Suricata that map to ATT&CK
- How to test detections by replaying recorded attacks
- How to set and keep a false-alarm budget, and why alert fatigue is dangerous
- How to benchmark the AI defender against rules alone and report both honestly

## What you will build

A set of Sigma and Suricata rules for the attacks from milestone 3, each mapped to ATT&CK and tested by replay; a false-alarm budget with a tuned rule shown before and after, reported with your own alert counts; and a benchmark of Sentinel against the rules-only baseline on the same replayed data, reporting detection rate, false alarms, time to respond and cost.

## Key concepts

- **Detection rule:** a pattern over logs or traffic that raises an alert, ideally mapped to a known technique
- **True and false positives:** a real detection versus a false alarm; the balance decides whether alerts get read
- **Alert fatigue:** so many alerts that people stop reading them, so the real one is missed
- **Baseline:** a simple comparison (here, rules alone) that any smarter system must beat to be worth it
- **Detection as code:** rules kept in files, version-controlled and tested like code

## Prerequisites

- [Step 21](../step-21-email-cloud-and-supply-chain/README.md) finished and tagged `step-21-done`.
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

Each milestone-3 attack is caught by a rule on replay; a noisy rule is tuned down to one true alert, with your own before-and-after counts recorded, without losing the true catch; and the benchmark reports, honestly, where Sentinel beats rules alone and where it doesn't, with the cost of each.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Sigma, Suricata, Zeek | rules in files; replays driven by your agent |
| Sentinel and the baseline | both run over the same recorded attacks; you compare the numbers |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Detections are tested by replaying recorded, synthetic attacks, never by generating live attack traffic.
- The benchmark reports the measured result honestly, whichever approach wins.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 22 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-22-detection-engineering/README.md first. Start step-22-detection-engineering/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What is Valmora's false-alarm budget, and what do you do with a rule that blows it?** Decide how many false alarms per day the team can really read, and your rule for a detection that exceeds it: tune, suppress or drop. The sharp question: when is a noisy rule still worth keeping? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 22 in the Decisions table of step-22-detection-engineering/NOTES.md. The question is: What is Valmora's false-alarm budget, and what do you do with a rule that blows it? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write detection rules for milestone 3's attacks.

```text
For the recon, web, password and lateral-movement attacks from steps 15 to 19, write Sigma rules for the host and Suricata rules for the network, each mapped to an ATT&CK technique, kept in detections/ as code. Explain what each one keys on.
```

**4.** Test by replaying the attacks.

```text
Replay the recorded attacks from milestone 3 (from their evidence files, not live) past your rules and show me which fired and which missed. For each miss, improve the rule and replay again.
```

**5.** Meet the alert-fatigue lesson head-on.

```text
Take a broad rule (for example 'any connection to a new port') and run a normal lab day past it. Show me how many alerts it raises; in our testing one scan produced more than 1,900. Then tune it against my false-alarm budget until it raises one alert for the real scan and few or none otherwise, without losing the true catch. Record both numbers.
```

**6.** Benchmark Sentinel against rules alone.

```text
Run two detectors over the same recorded attacks and normal traffic: your Sigma and Suricata rules alone, and Sentinel using the same inputs. Report a table: detection rate, false alarms, median time to a case, and model cost per investigation. Be specific about where the rules win and where Sentinel wins.
```

**7.** Explain the result, whichever way it went.

```text
Write the benchmark up in NOTES.md: for each attack, which approach caught it and why, and your honest view of the thesis 'only AI can defend against AI' on this evidence. If plain rules did as well or better on any attack, say so and explain why; if they did not, say that too.
```

**8.** Hunt for autonomous attack agents.

```text
Read docs/real-cases.md on ARTEX, Cairn and Strix, the open-source AI attack frameworks seen in real breaches this year; we study them and never run them. Using Raider's recorded drill traffic as the stand-in, write three rules that key on how an AI agent attacks rather than on any one tool: many different techniques against many hosts in minutes, a failed request rewritten and retried at once, and a new credential used almost as soon as it was taken; then a rule for the FBI's sign that matters most here, any lab machine other than Sentinel's bridge or the support worker calling an AI model's API; then a fifth, weaker rule from the FBI's indicators in docs/the-adversary.md (user agents that claim to be an authorized security scan), and say why an attacker can dodge it. Then, from Kali, check that no AI agent console (an unauthenticated web page on ports 8000 or 8080, the way Cairn and Strix ship) is reachable anywhere in Valmora HQ, and add that check to tests/. Show me the rules firing on the replay and the console check passing.
```

**9. Go further (optional, not graded).** Build a detector in Go that hunts for autonomous attack agents.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/detector: it reads recorded logs from a file as a stream and applies my three rules for spotting an AI attack agent (many techniques against many hosts in minutes, a failed request rewritten and retried at once, a stolen credential used almost as soon as it is taken). Run it on Raider's recorded drill traffic and on a normal lab day, and compare its hits and false alarms with my Sigma and Suricata rules. Use Go's profiler to show me where it spends its time. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**10. AI versus AI drill.** Replay milestone 3's attacks and count what you catch.

```text
Replay every milestone-3 attack past your rules and Sentinel. Score detection rate, false alarms and time to respond for each, and list what neither caught, as the milestone's drill. Put the scorecard in NOTES.md.
```

**11. AI-closed check.** Given a day of alerts with a false-alarm budget, decide with AI closed which rules to tune, suppress or keep, and justify each. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**12. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-22-detection-engineering. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**13. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-22-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `detections/` with Sigma and Suricata rules mapped to ATT&CK
- Replay results, misses improved
- The tuned rule, with its before and after alert counts shown
- The Sentinel-versus-rules benchmark table
- Your milestone 4 defence link in `NOTES.md`

## Testing targets

- Every milestone-3 attack is caught on replay.
- The tuned rule stays within the false-alarm budget and keeps the true catch.
- The benchmark reports both systems' numbers on the same data.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Pick one of my detection rules. Ask me what it catches, what it misses and how many false alarms it costs. Then ask me what my baseline without AI could already do. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-22.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Alerts at the container yard

> Dhofar Quay in Salalah moves containers with 14 cranes. Its security team wrote four detection rules and replays eight recorded attacks past them. The table shows a normal week. Rule A has been tuned twice, and can't be made quieter without missing both its attacks. Rule B's seven alerts come from one old macro in the pay office. After every update of the agents, the lab records the eight attacks again.
>
> Of rule C's alerts, 120 come from the account that looks after the cranes. It signs in once the last ship has left, at any time from 22:00 to 05:00, from server m1 or its spare, m2. In attack 6, a thief uses this account from an office PC. In attack 7, a thief uses an office account from m2. Attack 5 locks the crane server's files ten minutes after its first event.
>
> ```text
> rule                          alerts a week   attacks caught
> A  new port opened            210             1, 4
> B  shell from a document      7               2, 3, 5
> C  sign-in at an odd hour     140             6, 7
> D  many hosts in a minute     14              1, 4, 8
> ```
>
> **Constraints**
>
> 1. The team can read 20 alerts a day.
> 2. Each of the eight attacks must still be caught, in time to act.

**1.** What should the team do with rule A? *Choose one.*

- **A.** Tune it again, down to one alert a day
- **B.** Send its alerts to a list that is read weekly
- **C.** Drop it, and keep its file in the history
- **D.** Keep it, since it catches two of the attacks

**2.** Rule C should stop firing on the crane account's normal work. What should it leave out? *Choose one.*

- **A.** This account, from every computer, at any hour
- **B.** This account, from m1 or m2, but only at 22:00
- **C.** This account, from m1 or m2, at any hour
- **D.** Every account from m1 or m2, at any hour

**3.** On 3 June, the agents are updated, and the pay office moves to a new program. Since then, rule B has raised no alert at all. On 24 June, the replay shows that it catches attacks 2, 3 and 5. What should the team do with rule B? *Choose one.*

- **A.** Leave it as it is, and go on with the replays
- **B.** Rewrite it to fit the logs of the new agents
- **C.** Drop it, as it has found nothing for three weeks
- **D.** Widen it until it fires about once a day again

**4.** A year later, the team has to manage with three cases a day. A new macro makes rule B fire once a day again. The team compares its rules with an AI worker, on the same attacks and the same week:

```text
                          rules alone   AI worker
attacks caught            8 of 8        8 of 8
false cases a day         6             1
time to open a case       1 min         14 min
```

How should cases be opened? *Choose one.*

- **A.** The AI worker opens cases for B, the rules the rest
- **B.** Rule B opens its own cases, the AI worker the rest
- **C.** The AI worker opens them all, with the rules as its input
- **D.** The rules open them all, and the AI worker adds a summary

#### Single questions

**5.** A sugar mill in Mercedes sees four strange sources in its logs. No security test is planned this month. Its plan against AI-driven attacks begins with cutting off the source. The table shows:

```text
source     techniques  hosts  time    changes a failed request  says it is
10.6.0.18  8           35     4 days  after hours               a browser
10.6.0.31  9           40     6 min   after 2 seconds           an approved scan
10.6.0.52  1           1      9 min   never                     "AI-agent/1.0"
10.6.0.77  1           200    5 min   never                     a browser
```

For which source does this plan fit best? *Choose one.*

- **A.** 10.6.0.31
- **B.** 10.6.0.52
- **C.** 10.6.0.77
- **D.** 10.6.0.18

**6.** At a brewery in Odense, a rule must catch port scans and stay quiet in normal work. An alert is raised once for each source. The team measures how many ports one source touches in ten minutes:

```text
normal PCs               up to 12
backup server, nightly   about 300
recorded scan 1          1,900
recorded scan 2          240
Both scans came from normal PCs.
```

Which rule should the team use? *Choose one.*

- **A.** Over 10 ports, leaving out the backup server
- **B.** Over 100 ports, for every machine
- **C.** Over 500 ports, for every machine
- **D.** Over 100 ports, leaving out the backup server

**7.** A solar park in Ibri tests two AI detectors on its logs. A normal day has 100,000 events, and about 10 of them belong to attacks. The two analysts can read 100 alerts a day.

```text
            attacks found   false alarms, of all normal events
detector X  99 percent      1 percent
detector Y  90 percent      0.05 percent
```

What should the park use? *Choose one.*

- **A.** Both, and read every alert from either
- **B.** Detector X, and read all its alerts
- **C.** Detector Y, and read all its alerts
- **D.** Detector X, and read its first 100 alerts

**8.** A school in Paysandu tests a network rule with one approved, harmless scan from PC 10.3.0.21 to PC 10.3.0.40. Both use the mask 255.255.255.0 and hang on the same switch. No alert comes. In a replay of a recorded scan, the rule fires.

```text
PCs --- switch --- [sensor] --- router --- internet
```

What should the school change? *Choose one.*

- **A.** Lower the number of ports at which the rule fires
- **B.** Record this scan, and add it to the replay set
- **C.** Put a second sensor between router and internet
- **D.** Send the sensor a copy of the switch's traffic

**9.** A water company in Rivera has a rule that fires when somebody changes the settings of a chlorine pump. It fires three times a day. For a year, every alert has been planned work by the same two engineers. Nobody else has the right to change the settings. A check against the work plan takes a minute. The team can read 30 alerts a day, and gets 26. What should it do with the rule? *Choose one.*

- **A.** Turn it into one summary at the week's end
- **B.** Drop it, as it has never found an attack
- **C.** Leave out the two engineers' accounts
- **D.** Keep it as it is, and go on checking the plan

**10.** A theatre in Vejle keeps its detection rules as code. Changes go live only when every test passes. Its coding agent proposes one change, and a person has to decide on it:

```text
rule "many failed sign-ins"
  + leave out account backup-svc from host 10.2.0.9
test "recording 44" (backup-svc from 10.2.0.9)
  - expect alert
  + expect no alert
other 11 recordings: unchanged, all pass
case 44, closed by two analysts:
  "no attack. Our backup program tries its old
   password first each night, then the new one.
   Its maker won't change that."
```

What should the person decide? *Choose one.*

- **A.** Accept the new rule, and keep the old test
- **B.** Accept the test, and refuse the new rule
- **C.** Refuse both, as the test now fits the rule
- **D.** Accept both the rule and the new test

### Answers

<details>
<summary>Show the answers</summary>

**1. C.** Rule A alone gives 30 alerts a day, more than the team can read. Rule D catches attacks 1 and 4 too, so nothing is lost. (A) is the usual first step for a noisy rule. This one would then miss both its attacks, and still take time to read. (B) leaves alerts that come too late to act on, and that rule D has raised already. (D) is right when no other rule sees those attacks. Rule D sees both, with two alerts a day. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**2. C.** This takes away all 120 alerts. Attack 6 comes from another computer and attack 7 from another account, so both still raise one. (A) misses attack 6, where the thief uses this account from an office PC. (B) is narrower, and right for a job with a fixed hour. This one starts when the last ship has left, so most of its alerts would stay. (D) misses attack 7, where the thief comes from m2 with an office account. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Sigma: conditions and filters](https://sigmahq.io/docs/basics/conditions.html)

**3. A.** All its alerts came from the old macro, which has gone. The recordings were made anew after the update, so the replay shows that the rule fits the new logs. (B) is the right fear after an update, and right if the recordings were older than it. These are new, and the rule catches all three. (C) takes silence for uselessness. No other rule catches attacks 2, 3 and 5. (D) would bring false alarms back only to see the rule fire. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**4. B.** The AI worker is too late for attack 5, which locks the files after ten minutes. Rule B catches it in one. Together they raise about two cases a day. (A) turns the parts round. The worker is still too late for attack 5, which only rule B catches. (C) raises the fewest cases, and is right when 14 minutes are soon enough. For attack 5 they are not. (D) is fast enough, but six cases a day are twice what the team can read. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**5. A.** Nine techniques on 40 hosts in six minutes, with each failed request rewritten in seconds, is more than people can do by hand. What a source calls itself proves nothing. (B) goes by the name that the source gives itself. Anyone can type that, and it does only one thing. (C) is fast, but it repeats one action on every host. A simple scanner does that. (D) is as broad, but it takes days and thinks for hours. That looks like people at work. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**6. D.** The limit of 100 lies between 12 and 240, so it catches both scans and no normal PC. The backup server passes it each night, so it has to be left out. (A) fires on normal PCs, which touch up to 12 ports. (B) catches both scans, but it also raises a false alarm every night. (C) is quiet without any exception, and right if every scan is large. Scan 2 touches only 240 ports. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Suricata: thresholding keywords](https://docs.suricata.io/en/latest/rules/thresholding.html)

**7. C.** Y raises about 50 false alarms and 9 real ones, so the analysts can read them all. X raises about 1,000 false alarms a day. (A) is good when both are quiet. Here X alone raises ten times too many. (B) finds the most attacks on paper. But about 1,010 alerts a day would need ten times as many readers. (D) reads one alert in ten, so about nine of ten real attacks stay unread. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**8. D.** The two PCs are in one subnet, so their traffic stays on the switch and never reaches the sensor. The replay shows that the rule itself works. (A) is right when the sensor sees the scan and the rule finds it too small. Here the sensor saw nothing. (B) is a good habit, but this sensor can't record what it doesn't see. (C) sees attacks from outside. Traffic between these two PCs doesn't pass there either. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Zeek: monitoring with Zeek](https://docs.zeek.org/en/current/about/monitoring.html)

**9. D.** The alerts fit into what the team can read, and each takes a minute. A thief would need one of these two accounts, so the rule must go on watching them. (A) is right for changes that can wait. Too much chlorine can't wait for the weekend. (B) judges the rule by a quiet year. A change to these pumps would harm many people. (C) is the usual way to quiet a rule. Here it would hide the only accounts that can do this harm. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**10. D.** Two analysts found that recording 44 was no attack, so the old test expected the wrong thing. The same tries come back every night, and the exception fits one account on one host only. (A) leaves a test that must fail, because it asks for an alert on harmless work. Then nothing goes live. (B) leaves a rule that raises the alert, and a test that forbids it. (C) is a good reflex when a test is changed only to get a pass. Here the case file gives the reason, and the cause can't be removed. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

</details>

## Submission checklist

- [ ] **Rules:** Sigma and Suricata for milestone 3's attacks, mapped to ATT&CK, as code.
- [ ] **Replay:** every attack caught, misses fixed.
- [ ] **Alert fatigue:** a noisy rule tuned down, with its before and after alert counts recorded.
- [ ] **Benchmark:** Sentinel against rules alone, detection, false alarms, time and cost, all measured the same way.
- [ ] **Honest result:** your reading of each attack recorded, including where rules did as well as or better than Sentinel and where they did not.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-22-done` and pushed to your fork.

## References

- [The SOC](../docs/the-soc.md)
- [Sigma rules](https://sigmahq.io/docs/basics/rules.html)
- [Suricata documentation](https://docs.suricata.io/en/latest/)
- [The loop](../docs/the-loop.md)

---

[← Step 21](../step-21-email-cloud-and-supply-chain/README.md) · [Roadmap](../README.md#roadmap) · [Step 23 →](../step-23-valmoras-ai-support-worker/README.md)
