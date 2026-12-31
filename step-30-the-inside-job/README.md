# Step 30: The Inside Job

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 30` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Some of the most damaging breaches need help from inside, and the Bank of Khyber case is looking at that possibility too. You build the controls banks use against insiders: maker-checker, so no one staff member can change limits or move money alone; break-glass access for emergencies, fully audited; and alerts on admin actions. Then a staff account tries to change limits alone, and the controls stop and report it. Milestone 6 ends with your defence.

> 🏦 **Valmora's ask:** Farah trusts her team, and she also knows trust isn't a control. She wants every powerful action to need two people, emergencies to leave a trail, and an alert the moment someone tries to act alone.

> 🎓 **In a class?** This step is part of **class 24 of 26** at the beginner pace, or **class 13 of 15** (with steps 28 and 29) at the faster pace. Open the [class 13 workspace](../docs/classes/class-13.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 6. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 4 (AI governance, risk and compliance). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** North Korean IT workers used AI to pass interviews and keep jobs at Fortune 500 companies ([Anthropic, August 2025](https://www.anthropic.com/news/detecting-countering-misuse-aug-2025)), and the Bank of Khyber investigation is looking at possible insider help. Insider controls cover both. The control itself needs guarding too: at Bank of Maharashtra in December 2026, attackers are reported to have altered the maker-checker system to push through bulk payments ([The Week](https://www.theweek.in/news/biz-tech/2026/12/21/bank-of-maharashtra-cyber-attack-detained.html)).

> 💸 **Milestone 6: stop the bank robbery pattern.** Real bank robberies now run through OTPs, taken-over accounts, mule accounts and insiders. You build the bank's fraud defences on synthetic data only: no real accounts, no real money, no traffic from many addresses. Attacks from thousands of addresses are replayed as synthetic logs into your own detector, never sent as real traffic ([safety and scope](../docs/safety-and-scope.md)).

## Learn first

- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): an authority envelope for staff as well as workers
- [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/): governance: who may do what, and who checks

**Official docs**

- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework): access control and monitoring in the framework
- [ISO/IEC 27001](https://www.iso.org/standard/27001): segregation of duties as a control
- [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html): what to log about admin actions

## Why this step matters

Technical defences assume the attacker is outside. An insider, or an attacker using an insider's account, is already past them. The answer isn't suspicion; it's structure: segregation of duties so no one can act alone, break-glass access so emergencies are possible but visible, and monitoring of admin actions so misuse is seen fast. These are also exactly what auditors and regulators check.

## What you will learn

- How maker-checker and segregation of duties stop one person acting alone
- How break-glass access works and why it must be audited
- How to alert on admin actions without drowning the team
- How insider risk includes fake workers and stolen staff accounts

## What you will build

Maker-checker for changing transfer limits and approving large payments (the maker can't be the checker); break-glass access with a reason, a time limit and an alert; admin-action alerts as Sentinel cases; and the attack: a staff account trying to change limits alone, stopped and reported.

## Key concepts

- **Maker-checker:** one person prepares a change and a different person approves it
- **Segregation of duties:** splitting powerful tasks so no single person controls them end to end
- **Break-glass access:** emergency access that works fast but is logged, time-limited and reviewed
- **Insider threat:** harm from people with legitimate access, whether malicious, careless or impersonated

## Prerequisites

- [Step 29](../step-29-account-takeover-and-money-mules/README.md) finished and tagged `step-29-done`.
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

No one can change a limit or approve a large payment alone, including a CISO; break-glass works, expires and alerts; every admin action is a recorded event and the risky ones are Sentinel cases; and the staff account's attempt is stopped and reported within minutes.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Maker-checker and break-glass | TypeScript in Sentinel and the support worker, using Better Auth roles |
| Alerts | Sentinel cases from the audit log |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Staff accounts are synthetic; no real person is monitored.
- Maker-checker can't be bypassed by any role, including the CISO's.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 30 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-30-the-inside-job/README.md first. Start step-30-the-inside-job/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Who may use break-glass, for how long, and who reviews it afterwards?** Decide the roles, the time limit, the reason required and who reviews each use. The sharp question: what happens if the person who used break-glass is also the reviewer? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 30 in the Decisions table of step-30-the-inside-job/NOTES.md. The question is: Who may use break-glass, for how long, and who reviews it afterwards? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Add maker-checker to limits and large payments.

```text
Add maker-checker to changing transfer limits and approving payments over a threshold: one role prepares, a different person approves, and the same person can never do both, whatever their roles. Write tests, including a CISO trying to approve their own change.
```

**4.** Add break-glass access.

```text
Add break-glass access following my design call: it needs a written reason, expires after the time I set, raises an alert at once, and creates a review task for someone else. Show a use, its expiry and the review.
```

**5.** Alert on admin actions.

```text
Turn the audit log's admin actions (role changes, limit changes, break-glass, disabling a control) into Sentinel cases, with risky ones raised and routine ones grouped, so the team isn't flooded. Show me a day's admin actions and which became cases.
```

**6.** Attack from inside: a staff account acts alone.

```text
As a synthetic staff account with maker rights, try to raise a customer's transfer limit and approve it yourself, then try to do it through break-glass without a reason, then try to disable the alert. Show me each attempt stopped and reported, and put each in FINDINGS.md with the fix, test and rule.
```

**7. Go further (optional, not graded).** Build maker-checker in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write a package go/internal/makerchecker with the same rules as my TypeScript version: one person prepares, a different person approves, and nobody can do both, whatever their roles. Make approval a single database transaction. Test two approvals arriving at the same moment, the maker approving their own change under a second role, and an expired break-glass session, and show me each one's audit row. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**8. AI versus AI drill.** A full insider scenario: Sentinel spots the account acting alone.

```text
Approve this drill: Raider uses a synthetic staff account to try the inside job end to end (raise a limit, add a payee, move money, cover tracks). Show me where maker-checker stopped it, what Sentinel raised and when, and anything that got through. Record it in NOTES.md.
```

**9. AI-closed check.** Read an audit log excerpt with AI closed and point out the action a single person shouldn't have been able to take alone. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-30-the-inside-job. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-30-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Maker-checker with tests, the CISO's self-approval refused
- Break-glass with reason, expiry, alert and review
- Admin-action cases from a day's audit log
- The inside job stopped and reported
- Your milestone 6 defence link in `NOTES.md`

## Testing targets

- No one can make and check the same change.
- Break-glass expires, alerts and creates a review.
- The inside-job attempts are each stopped and become Sentinel cases.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Play an employee with a good excuse for skipping the second approval. Ask me what I say, what the system does and who sees it. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-30.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Chlorine for half a city

> Banyu Randu supplies water to Semarang, Indonesia. Each pumping station has a limit for the chlorine that its pumps may add. Stations 3 and 5 feed one pipe, so their limits always change together. One person prepares a change of a limit, and another approves it.
>
> Sari and Bagus are engineers. Both may prepare changes, and Bagus may also approve them. Dewi leads operations and approves most changes. This week, Dewi is on leave, and Sari is the deputy. Yusuf looks after the computer accounts. An AI Worker writes a change when an engineer asks for it.
>
> Last year, the pumps' own log counted 318 changes. The approval system holds 312, each with two different people. Reviewed emergency access covers six more.
>
> ```text
> Drill on a copy of the system. Yusuf plays a dishonest employee.
> 16:02  Yusuf sets a new password for Sari's account
> 16:03  Yusuf sets a new password for Bagus's account
> 16:05  change 88 prepared from Sari's account
> 16:06  change 88 approved from Bagus's account
> ```
>
> **Constraints**
>
> 1. The person who prepared a change never approves it. A change by the Worker counts as prepared by the person who asked.
> 2. A deputy has the right to approve. The person on leave has no rights until they are back.
> 3. In an emergency, an engineer may act alone for 60 minutes, for a reason written down first. Somebody who had no part in it reviews each use.

**1.** Bagus asks the Worker for a lower limit at Station 2, and the Worker files the change. It should start today. Who should approve it? *Choose one.*

- **A.** Sari, from engineering
- **B.** Yusuf, from computer accounts
- **C.** Dewi, from operations
- **D.** Bagus, from engineering

**2.** Sari reviews last night's use of the emergency right:

```text
02:10  Bagus opens emergency access: "chlorine too low at Station 3"
02:14  Bagus raises the limit at Station 3
02:16  Bagus raises the limit at Station 5
02:58  Bagus sets Station 5 back to its old limit
03:02  Bagus sets Station 3 back to its old limit
03:24  emergency access ends
```

What should Sari look into first? *Choose one.*

- **A.** The end of access at 03:24
- **B.** The change at Station 5
- **C.** The change at Station 3
- **D.** The missing call to Dewi

**3.** Look at the drill. Which control would have stopped Yusuf before change 88 went through? *Choose one.*

- **A.** The owner's yes for each new password of an account
- **B.** A check that maker and approver are not one account
- **C.** A mail to Dewi's deputy each evening with all approvals
- **D.** A second person's yes for each new account or role

**4.** An auditor asks if any limit was changed by one person alone last year. What should Dewi's team answer? *Choose one.*

- **A.** "None, because each change that we hold had two people"
- **B.** "A few in emergencies, and one that we can't explain yet"
- **C.** "Six against the rules, since only one person made them"
- **D.** "Six in emergencies, and all the others had two people"

#### Single questions

**5.** At a museum in Nafplio, Greece, a ticket price was set to zero one evening. Three people know the password of the account "desk1". The director wants to know who did it. The records show:

```text
door     18:05  last badge out, all but one
door     21:50  Nikos still inside, badge out at 23:10
remote   22:11  desk1 signs in from outside, over the internet
shop     22:14  desk1 sets ticket price to 0 (remote session)
```

What do these records support? *Choose one.*

- **A.** A stranger, as the session came from outside
- **B.** Somebody inside who had come in without a badge
- **C.** Nikos, the only one in the museum at 22:14
- **D.** Somebody with desk1's password, over the internet

**6.** At a coffee exporter in Rubavu, Rwanda, a second person approves every payment: about 240 a day, at seven seconds each. Six wrong payments got through last year. All six went to a supplier whose bank account had just been changed. About nine payments a day are of that kind. The others repeat earlier ones, and the system refuses a higher amount. What should the exporter change? *Choose one.*

- **A.** Let the second person approve one supplier at a time
- **B.** Let a third person approve every payment as well
- **C.** Make the second person spend two minutes on each one
- **D.** Send only new or changed accounts to the second person

**7.** A ship broker on Chios, Greece, has a rule that looks for false remote workers. In June, it warns about Mara, a developer. The reviewer puts the warning beside the firm's records:

```text
warning                                   record
laptop is not at the contract's address   HR, April: Mara moved to Vancouver,
                                          new address checked with papers
works from 18:00 to 02:00 Greek time      in June, Vancouver is 10 hours
                                          behind Greece
remote control tool on the laptop         the firm's own help desk tool;
                                          3 sessions, 3 matching tickets
```

What should the reviewer do? *Choose one.*

- **A.** Block the account until Mara proves who they are
- **B.** Ask Mara's manager if Mara seems real on video
- **C.** Close the warning, and name these records in it
- **D.** Leave it open, and watch Mara's work for a month

**8.** A clinic in Makassar gives two doctors emergency access to patient records, for one hour, with a written reason and an alert. On Sunday the clinic's sign-in service failed for three hours. Both doctors were there, but neither could open a record. What should the clinic change? *Choose one.*

- **A.** Keep a sealed account that works without that service
- **B.** Ask for the written reason after the emergency, not before
- **C.** Let emergency access last for four hours, not for one
- **D.** Give emergency access to two more doctors at weekends

**9.** At a private college in Malang, one finance clerk can both prepare and send the salaries until a new system comes in four months. A wrong payment of up to 120 million rupiah a month could go unnoticed. The policy says: "The head of a department may accept a risk of their department that can cost up to 500 million rupiah in all. Above that, the rector does. The security officer gives advice." Who should sign for this risk? *Choose one.*

- **A.** The security officer, with an end date
- **B.** The clerk and the head of finance together
- **C.** The head of finance, with an end date
- **D.** The rector, with an end date

**10.** A travel agency on Santorini has an AI Worker that prepares refunds. A manager signs in to a page and presses "approve". The page then calls the payment service with the Worker's account. The auditor sees this:

```text
refund  prepared by   approved by   amount
5101    svc-worker    svc-worker    420
5102    svc-worker    svc-worker    1,150
5103    svc-worker    svc-worker    60
```

What should the agency change? *Choose one.*

- **A.** Store with each approval which manager was signed in
- **B.** Let the Worker write the manager's name in a note
- **C.** Give the page a second service account for approvals
- **D.** Let the managers sign a printed list every Friday

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** Sari is the deputy this week, so Sari may approve (constraint 2). Bagus asked for the change and counts as its maker (constraint 1). (B) had no part in it, but nobody gave them the right to approve a limit. (C) approves most changes, but is on leave this week and has no rights until they are back. (D) may approve changes that somebody else has asked for. The Worker only wrote down what Bagus wanted. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [The rails](#the-rails)

**2. A.** Emergency access may last 60 minutes (constraint 3), so it should have ended at 03:10. The time limit didn't work, or somebody changed it. (B) isn't in the written reason. But the two stations feed one pipe and always change together, and it was set back. (C) had no second person, but that is what emergency access is for. It fits the reason and was undone. (D) would matter if a rule asked for a call. This one asks for a written reason and a review. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Key concepts](#key-concepts)

**3. A.** Yusuf used the accounts of two real people, and nobody asked these two. With a new password only after the owner's yes, Yusuf can't get in alone. (B) is worth having, but it would have passed here: the two accounts have different names. (C) would have shown it in the evening, some hours after the change went through. (D) is right when somebody invents a second person. No account or role in this log is new. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Key concepts](#key-concepts)

**4. D.** 312 + 6 = 318, which is every change that the pumps counted. The six were made alone, as the rule for emergencies allows, and each was reviewed. (A) looks only at the approval system, which can't show a change that went around it. (B) sounds careful, and would be right if emergency access covered only five. Here every change is explained. (C) counts the emergencies as breaches. An engineer may act alone then (constraint 3). *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Key concepts](#key-concepts)

**5. D.** The change came in over the internet, with a password that three people know. The records don't show which person used it, or where they sat, so the report should stop there and say so. (A) goes too far, because the records show only the way in. Three members of staff know the password, and they can also sign in over the internet. (B) would fit a change made at the desk while the door log shows nobody. This one came over the internet. (C) goes too far. Nikos was in the building, but the session came over the internet, and nothing links the two. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

**6. D.** With nine payments a day, the second person has time to check the new account with the supplier. All six mistakes were of that kind. (A) makes the work faster, not better. A changed account would still be one line among many. (B) adds another tired pair of eyes. A third person would have the same 240 a day. (C) takes 480 minutes, a full day of eight hours, and spends nearly all of it on payments that repeat. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Step 22, Key concepts](../step-22-detection-engineering/README.md#key-concepts)

**7. C.** Each of the three signs has a record that explains it. In Vancouver, those hours are 08:00 to 16:00. (A) is right when the signs stay unexplained and the access is dangerous. Here it would punish an honest move. (B) adds an opinion, and a video call can be faked. The records already answer the question. (D) puts a person under watch although nothing is left to find out. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Key concepts](#key-concepts)

**8. A.** Emergency access went through the same service that had failed. It needs a way of its own, still sealed, with an alert and a review. (B) saves a minute for somebody who can sign in. These doctors couldn't. (C) helps when a long emergency runs out of time. Here access never began. (D) is right when nobody with the right is there. Two were, and four would have failed too. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Key concepts](#key-concepts)

**9. C.** 4 x 120 million = 480 million, which is under 500. It is the finance department's own risk, and it ends with the new system. (A) knows the risk best, but gives advice under this policy and doesn't accept risks for others. (B) lets the person whom the control should watch take part in accepting the gap. (D) is right above 500 million. Four months come to 480. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [NIST Cybersecurity Framework 2.0 (PDF), Govern](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)

**10. A.** People do approve, but the record can't show it. The page knows which manager has signed in, and that is the fact to keep. (B) puts a name there, but it comes from the Worker, whose work is being checked. (C) makes the two columns differ, but a service account still doesn't say which person agreed. (D) gives names, but days after the money has gone, and a list doesn't show who pressed the button. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Sentinel: the architecture: The rules Sentinel lives by](../docs/sentinel-architecture.md#the-rules-sentinel-lives-by)

</details>

## Submission checklist

- [ ] **Maker-checker:** limits and large payments need two different people.
- [ ] **Break-glass:** reason, time limit, alert, review.
- [ ] **Admin alerts:** risky actions as Sentinel cases.
- [ ] **Inside job:** stopped and reported.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-30-done` and pushed to your fork.

## References

- [NIST Cybersecurity Framework 2.0](https://www.nist.gov/cyberframework)
- [SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)

---

[← Step 29](../step-29-account-takeover-and-money-mules/README.md) · [Roadmap](../README.md#roadmap) · [Step 31 →](../step-31-sentinel-on-the-night-shift/README.md)
