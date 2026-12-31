# Step 18: Write It Up

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 18` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

A test nobody can read is worth nothing. You turn milestone 3's findings into a professional penetration-test report and a responsible-disclosure letter: an executive summary a board can act on, findings with evidence and severity, clear fixes, and a retest of every one. This is the deliverable an FDE hands a client, and milestone 3 ends with your defence of it.

> 🏦 **Valmora's ask:** Farah has to take your findings to the board and to the regulator. She needs a report that a non-technical director understands in the first page and a fixer can act on in the rest, with proof that what you reported is really fixed.

> 🎓 **In a class?** This step is part of **class 16 of 26** at the beginner pace, or **class 9 of 15** (with steps 17 and 19) at the faster pace. Open the [class 9 workspace](../docs/classes/class-09.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 3. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** Published write-ups from Anthropic, AWS and Microsoft on the 2025 to 2026 AI-driven attacks are models of clear reporting; you follow their shape for your own.

> ⚔️ **Milestone 3: ethical hacking on your own lab.** In step 15 you build **Raider**, your own Agentic Offensive Framework: an agent loop you give one goal, that then plans, drives trusted tools and retries on its own, the mirror of the Sentinel you built in Milestone 2 ([the adversary](../docs/the-adversary.md#build-your-own-aof-meet-raider)). You approve the goal and the plan, then let Raider run autonomously at machine speed; the sealed network keeps every attack inside the lab, Raider checks each command against the scope guard before it runs, and you only study the real ARTEX, never run it. Every drill ends in the loop: find, attack, fix, prove, detect ([the loop](../docs/the-loop.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [NIST SP 800-115: technical guide to security testing](https://csrc.nist.gov/pubs/sp/800/115/final): a standard shape for a security test report
- [ISO/IEC 29147: vulnerability disclosure](https://www.iso.org/standard/72311.html): how to disclose a vulnerability responsibly
- [CVSS v4.0 specification (FIRST)](https://www.first.org/cvss/v4-0/): scoring each finding consistently

## Why this step matters

The work of an FDE and a security consultant is judged by the report, not the exploit. A good report ranks findings by business risk, explains each so the right person can fix it, and proves the fix with a retest. Responsible disclosure is the other half: finding a hole in someone else's system carries a duty to report it well and not misuse it. Both are skills you practise here on your own lab's findings.

## What you will learn

- How to structure a penetration-test report: summary, scope, findings, evidence, fixes, retest
- How to write for two readers at once: a board and an engineer
- How to disclose a vulnerability responsibly to an owner or a CERT
- How to retest and prove every finding is closed

## What you will build

`REPORT.md` for milestone 3: an executive summary, the scope and rules of engagement, each finding with evidence, CVSS 4.0 severity, business impact and a fix, and a retest result for every one; and `disclosure-letter.md`, a responsible-disclosure letter for a finding in a system you don't own.

## Key concepts

- **Executive summary:** the first page a leader reads: what was tested, what was found, what to do
- **Rules of engagement:** the agreed scope, timing and limits of a test, written down before it starts
- **Business impact:** what a finding means in money, data or trust, not just its technical score
- **Retest:** checking, after fixes, that each finding is truly closed
- **Responsible disclosure:** reporting a flaw to its owner or a CERT, privately, with time to fix

## Prerequisites

- [Step 17](../step-17-passwords-and-the-directory/README.md) finished and tagged `step-17-done`.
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

The report's first page would let Farah brief the board, every finding has evidence and a fix an engineer could follow, each one is retested and marked closed or open, and the disclosure letter is one a real owner could act on without needing to chase you.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Your report | Markdown you write with your agent; evidence pulled from earlier steps' folders |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Every finding in the report comes from your own lab; the disclosure letter is a template about a hypothetical third-party system, sent to no one.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 18 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-18-write-it-up/README.md first. Start step-18-write-it-up/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How do you rank findings for a board: by technical severity or by business impact?** A high-severity flaw on a low-value system versus a medium on the payments path: which leads your report? Decide and apply it. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 18 in the Decisions table of step-18-write-it-up/NOTES.md. The question is: How do you rank findings for a board: by technical severity or by business impact? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Gather the evidence from milestone 3.

```text
Collect the findings from steps 13 to 17 (the FINDINGS.md files, scan outputs, the exploit proof, the BloodHound paths) and list them with their evidence files. Flag any finding whose evidence is thin, so I can strengthen it before it goes in the report.
```

**4.** Write the executive summary.

```text
Draft an executive summary for REPORT.md following my design-call ranking: in plain language, what was tested, the three things that matter most, and what Valmora should do first. No jargon. I'll edit it; show me where you've assumed a technical reader and fix it.
```

**5.** Write the findings.

```text
For each finding, write a section: title, CVSS 4.0 severity, where it is, business impact, evidence (with the file), how to reproduce it in the lab, and the fix. Keep attacker detail to what a fixer needs. Order them by my ranking.
```

**6.** Retest every finding.

```text
Rerun the check for each finding and mark it closed or still open in the report, with the evidence of the retest. For anything still open, say why and what the risk is meanwhile.
```

**7.** Write a responsible-disclosure letter.

```text
Write disclosure-letter.md: a template letter reporting a hypothetical flaw found in a system Valmora doesn't own, to its owner and to the national CERT (PKCERT in Pakistan, or the learner's own). Include what to say, what not to say, and how long to wait. Make clear it is a template and is sent to no one.
```

**8. Go further (optional, not graded).** Test again after every change. A fix can come undone when somebody changes a firewall rule or rebuilds a server, and a yearly test won't notice. So big companies are starting to test all the time. You do the same in your lab, on demand.

```text
Build a retest that I can run again after every lab change. In raider/retest/, keep a list of the findings I have closed in steps 13 to 17, each with the exact check that proved it closed. This is not a new attack: Raider runs only the checks on that list, plans nothing and tries nothing else. Every check goes through the one function in raider/ that starts tools, with its scope check, limits and stop switch. If a check needs a tool that function doesn't allow, put the finding on a retest-by-hand list; don't add the tool. One command runs the whole list and gives each finding one of three results: still closed, reopened, or couldn't check. A check that failed to run is never still closed. Write a drill plan in NOTES.md with every command and wait for my approval; a new or changed check needs my approval again. Then prove that it works: with my approval, undo one fix in the lab, run the list and show me that finding reopened, put the fix back, and show me it closed. I start every run myself; don't schedule it and don't put it in GitHub's CI, which can't reach my lab.
```

**9. AI-closed check.** Given one finding's evidence, write its executive-summary line and its business-impact sentence yourself, with AI closed, then compare. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-18-write-it-up. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-18-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `REPORT.md`: summary, scope, findings with evidence and CVSS, fixes, retests
- `disclosure-letter.md`
- Your milestone 3 defence link in `NOTES.md`

## Testing targets

- Every finding in the report links to real evidence in the fork.
- Every finding is marked closed (with a retest) or open (with a reason).
- The report reads clearly to both a board and an engineer (checked in your defence).

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Play Valmora's director, who has two minutes. Ask me what I found, what it could cost the bank and what to do on Monday. Stop me when I use a word that you wouldn't know. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-18.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Cold rooms and four findings

> Banilad Cold Storage in Cebu keeps vaccines for three provinces. If a room stays warm for six hours, its stock is lost. An alarm goes over the office network to the person on call. A guard sits at the gate day and night. A testing firm has finished its work, with these findings:
>
> ```text
> id  where                    CVSS base  what the test showed
> F1  old training server      9.3        full control, by anybody who can reach it
> F2  payment files            6.1        office users can change a file after approval
> F3  alarm panel, cold rooms  5.3        office users can switch alarms off, no password
> F4  guest wifi               5.1        guests can reach the office network
> ```
>
> **Constraints**
>
> 1. The training server stands alone in a network that has no other machine and no way in from outside. It holds no real data, and belongs to the head of staff, Oscar Lim.
> 2. Before the bank pays a file, it calls the finance head, who reads out each receiver and sum from paper.
> 3. A risk may be accepted only by the owner of the system, in writing and with an end date.
> 4. Hilom Pharma makes the vaccines. Its technicians put in the alarm panel and repair it. By contract, these technicians hear within five days of any danger to the stock. Steps that repeat an attack go only to the people who fix it.

**1.** What should stand first on the page for the directors? *Choose one.*

- **A.** F3 together with F4
- **B.** F1 together with F2
- **C.** F1, on its own
- **D.** F2, on its own

**2.** The IT lead wants to leave F1 as it is until the server is thrown away in June. The report should show this as an accepted risk. Whose decision does it need? *Choose one.*

- **A.** Oscar Lim's, in writing, until June
- **B.** The directors', at their next meeting
- **C.** The testing firm's, after a new score
- **D.** The IT lead's, in writing, until June

**3.** Two days after the report, F3 is still open. What should the company send to the technicians of Hilom Pharma? *Choose one.*

- **A.** F3 in plain words, without the steps
- **B.** The full report, after a promise of secrecy
- **C.** The news that F3 is closed, after its retest
- **D.** F3 in full, with the steps that repeat it

**4.** The panel can only be repaired in March. The report should name one step that protects the stock best until then. Which one? *Choose one.*

- **A.** The guard reads the room temperatures every two hours
- **B.** Guests are kept out of the office network from tonight
- **C.** The panel is cut off from the office network from tonight
- **D.** Office users are told in writing not to touch the panel

#### Single questions

**5.** A group of vet clinics in Kilkenny was tested. An AI agent writes the report, and one sentence says: "The tester read all 4,200 customer records." The evidence shows:

```text
Scope:     the tester may open two records as proof
Query 1:   count of records that the hole gives access to: 4,200
Query 2:   records 17 and 18 opened
Web log:   no other use of the hole in the last 12 months
           (the hole is 12 months old)
```

What should the sentence say? *Choose one.*

- **A.** A stranger could read two records, which the tester opened as proof
- **B.** A stranger has read 4,200 records in the last twelve months
- **C.** A stranger could read all 4,200 records, and the tester opened two
- **D.** The tester counted the records, and no customer data was at risk

**6.** A chain of pharmacies in Gabes has one engineer with 10 hours before a holiday. The report gives four findings. A fix that is only half done doesn't help.

```text
finding  likely loss per year   hours to fix
P1       40,000 dinars          6
P2       30,000 dinars          5
P3       25,000 dinars          5
P4        8,000 dinars          1
```

Which findings should be fixed before the holiday? *Choose one.*

- **A.** P1 and P4
- **B.** P2 and P3
- **C.** P1 and P2
- **D.** P2 and P4

**7.** The libraries of Athlone share one website. A scan and tests by hand show the same fault on 14 pages: a reader can open another reader's data. All 14 pages call one shared function, and that function doesn't check who is asking. How should the report show this? *Choose one.*

- **A.** As one finding about the worst page, with 13 pages in a note
- **B.** As one finding about the function, with the 14 pages listed
- **C.** As three findings, for pages with high, middle and low scores
- **D.** As 14 findings, one for each page, each with its own score

**8.** A TV station in Davao was tested. The report must say how well its monitoring worked. Davao is eight hours ahead of UTC.

```text
Tester's notes (UTC)
02:10  signs in as test-user
02:25  copies the test file
Monitoring (Davao time)
10:02  alert: strange sign-in, m.reyes
10:31  alert: strange sign-in, test-user
```

Which sentence is true? *Choose one.*

- **A.** The alert came 8 minutes before the sign-in, so it was a false alarm
- **B.** The alert came 21 minutes after the sign-in, and after the copy
- **C.** The alert came 6 minutes after the sign-in, and before the copy
- **D.** No alert came for this test, as both belong to somebody else's work

**9.** Nour, a dental technician in Nabeul, saw by chance that an online service for dental labs shows other labs' patient files. Nour stopped at once. The maker abroad has not answered three letters in seven weeks. This week, a customer told Nour that strangers have used the hole. What should Nour do now? *Choose one.*

- **A.** Warn the other labs in a public post
- **B.** Collect some files as proof for the maker
- **C.** Write to the maker, and give them 90 days
- **D.** Report it in private to the national CERT

**10.** A tour office in Tozeur sells desert tours online. A tester could change the price in the browser and book a tour of 300 dinars for one dinar. Each evening at eight, the office compares payments with prices and cancels wrong bookings. Most tours are booked in the morning and leave at noon. What should the report tell the owner about the harm? *Choose one.*

- **A.** The server trusts a price that comes from the browser
- **B.** The office earns nothing online until the hole is closed
- **C.** Guests can book for one dinar, but no money is lost
- **D.** Guests can take a same-day tour for almost nothing

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** A visitor on the guest wifi can reach the office network and switch off the alarms there. Two middle scores together can cost the whole stock, and nobody would be called. (B) follows the order of the scores, and leaves out the one loss that nobody would see in time. (C) has the highest score, but a base score knows nothing of the place. Here the server holds nothing and leads nowhere (constraint 1). (D) is about money, which directors care for. But the bank's call would find a changed receiver or sum (constraint 2). *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [CVSS v4.0 User Guide](https://www.first.org/cvss/v4-0/user-guide)

**2. A.** The server belongs to Oscar Lim, and only the owner may accept its risk, in writing and with an end date (constraints 1 and 3). (B) is usual in some companies for large risks. This company's rule names the owner of the system. (C) gives the tester a decision about somebody else's risk. A tester reports what is there. (D) has the right form. But the IT lead looks after the server and doesn't own it. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [The loop: find, attack, fix, prove, detect: FINDINGS.md](../docs/the-loop.md#findingsmd)

**3. D.** Hilom's own technicians repair the panel, so they need the steps, and the five days are running (constraint 4). (A) is right for a customer who only has to know of the danger. These people have to repair the panel. (B) would hand over the steps for F1, F2 and F4 too. Hilom repairs none of these, with or without a promise. (C) is a good message for later. The stock is in danger now, and the contract gives five days. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Instructions](#instructions)

**4. A.** A room has to stay warm for six hours before its stock is lost, and a guard is always there. This works whoever has switched the alarms off. (B) closes F4 and is worth doing. But an office user, or somebody with their password, can still switch the alarms off. (C) keeps everybody away from it, but the alarms go out over that network, and then nobody is called. (D) is quickly done, but it stops nobody who wants to do harm. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**5. C.** Query 1 shows how far the hole reaches, and query 2 what was really opened. A report has to keep the two apart. (A) takes the proof for the whole danger. The hole gives access to all 4,200. (B) tells of a real theft. The log covers the hole's whole life and shows no other use. (D) stops at the count. The data of 4,200 people lay open for a year. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**6. B.** P2 and P3 fill the 10 hours and take away 55,000 dinars of likely loss. No other choice within 10 hours takes away more. (A) starts with the largest loss, but takes away only 48,000 dinars and leaves three hours that fit nothing. (C) takes away the most, 70,000 dinars, but needs 11 hours. (D) takes away 38,000 dinars and leaves four hours unused. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**7. B.** The 14 faults have one cause, and one repair in the function closes them all. The list of pages tells the retest where to look. (A) names a page as the cause. An engineer might repair only that page. (C) sorts the pages by harm, but each group still hides the one cause. (D) is right when each page has a fault of its own. Here 14 people might get the same job. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [NIST SP 800-115, Technical Guide to Information Security Testing](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-115.pdf)

**8. B.** The sign-in at 02:10 UTC is 10:10 in Davao, and the copy is at 10:25. The alert for test-user came at 10:31. (A) takes the alert of 10:02, which names m.reyes. That one needs a look of its own. (C) counts from the copy at 10:25. The sign-in was 15 minutes earlier. (D) overlooks that the second alert names the tester's account. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Step 06, Why this step matters](../step-06-network-services-and-security/README.md#why-this-step-matters)

**9. D.** The owner can't be reached, and people are being harmed now. A national CERT can reach the maker and warn others without making the hole known. (A) would warn the labs, but it would also show many more people where the files lie open. (B) means opening other people's patient files without any permission. (C) is the usual first step, and Nour has taken it three times. More waiting helps only the strangers. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [ETHICS.md: the pledge: The rules](../ETHICS.md#the-rules)

**10. D.** The check comes at eight in the evening, and the tour left at noon. By then the guest has had the tour. (A) is the cause, and belongs in the part for the engineer. It doesn't tell the owner what can be lost. (B) makes it larger than it is. Honest guests still pay the full price. (C) would be right if tours left after the evening check. Most of these have already ended. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

</details>

## Submission checklist

- [ ] **Report:** summary, scope, findings, evidence, fixes, retests.
- [ ] **Two readers:** a board-level first page and engineer-level fixes.
- [ ] **Retest:** every finding closed or open with a reason.
- [ ] **Disclosure:** a responsible-disclosure letter template.
- [ ] **Milestone 3:** findings traced to steps 13 to 17.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-18-done` and pushed to your fork.

## References

- [NIST SP 800-115](https://csrc.nist.gov/pubs/sp/800/115/final)
- [ISO/IEC 29147 vulnerability disclosure](https://www.iso.org/standard/72311.html)
- [SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)

---

[← Step 17](../step-17-passwords-and-the-directory/README.md) · [Roadmap](../README.md#roadmap) · [Step 19 →](../step-19-segmentation-and-zero-trust/README.md)
