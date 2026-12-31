# Step 21: Email, Cloud and Supply Chain

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 21` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You defend the three doors that don't look like the network: email, cloud accounts and the code supply chain. You set up SPF, DKIM and DMARC on the lab's own domain and build a tool that triages reported mail; you get secrets out of code and give cloud keys least privilege; and you scan dependencies and containers. You attack your own lab: a GoPhish campaign to made-up staff on the lab mail server, and planted secrets and vulnerable packages to find.

> 🏦 **Valmora's ask:** Valmora's riskiest day isn't a network attack; it's a convincing email to a teller and a leaked key in a repo. Farah wants the bank's email hard to spoof, its secrets out of its code, and someone watching what it depends on.

> 🎓 **In a class?** This step is part of **class 18 of 26** at the beginner pace, or **class 10 of 15** (with steps 20 and 22) at the faster pace. Open the [class 10 workspace](../docs/classes/class-10.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 2 (Securing AI systems), SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** Storm-0940 used AI agents to reach over 2,250 Microsoft 365 tenants through a supply-chain foothold in 2026 ([Microsoft](https://www.microsoft.com/en-us/security/blog/2026/10/21/storm-0940-uses-artex-agentic-ai-connectwise-supply-chain-compromise/)). Email, cloud and dependencies are the doors that bypass the network.

> 🧱 **Milestone 4: defend the network.** You turn milestone 3's findings into standing defences: segmentation, endpoint response, email and supply-chain controls, and detection engineering. Each ends in the loop, and the milestone's drill pits Raider against what you built ([the loop](../docs/the-loop.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [DMARC.org overview](https://dmarc.org/overview/): stopping others spoofing your domain
- [GoPhish user guide](https://docs.getgophish.com/user-guide): a phishing simulator, run against lab staff only
- [gitleaks](https://github.com/gitleaks/gitleaks): finds secrets committed to code
- [Trivy documentation](https://trivy.dev/latest/docs/): scans containers and dependencies for known flaws
- [OSV-Scanner](https://google.github.io/osv-scanner/): checks dependencies against a vulnerability database
- [OWASP Top 10](https://owasp.org/Top10/): insecure design and vulnerable components

## Why this step matters

The network is only one way in. A spoofed email asks a person to open the door; a leaked API key in a repo hands over a cloud account; a vulnerable dependency brings the hole in with the code. These are where many real breaches start, and the defences are concrete: authenticate your mail, keep secrets out of code, give keys the least scope, and watch what you depend on.

## What you will learn

- How SPF, DKIM and DMARC stop others spoofing your domain, and how to triage reported mail
- How secrets leak into code and how to keep them out
- How to give cloud keys least privilege
- How to scan dependencies and containers, and act on what you find

## What you will build

SPF, DKIM and DMARC on the lab's mail domain, and a triage tool that scores reported mail against a labelled synthetic set of AI-written lures; secrets moved out of a lab repo and detected by gitleaks in a pre-commit check; least-privilege cloud keys; and Trivy and OSV-Scanner finding a planted vulnerable package and a planted secret, each then fixed.

## Key concepts

- **SPF, DKIM, DMARC:** records that say who may send mail as your domain, sign it, and say what to do if it fails
- **Phishing triage:** scoring reported mail so the dangerous ones reach a human fast
- **Secret sprawl:** keys and passwords ending up in code, logs and chat where they leak
- **Least-privilege keys:** a cloud key that can do only the one job it's for
- **Software supply chain:** the dependencies and containers your code pulls in, each a way for a flaw to enter

## Prerequisites

- [Step 20](../step-20-endpoints/README.md) finished and tagged `step-20-done`.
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

Mail claiming to be from Valmora's domain fails authentication unless it's genuine; the triage tool ranks the labelled lures well; a committed secret is caught before it lands and a leaked one is found; cloud keys can do only their job; and a vulnerable dependency is found and fixed.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| GoPhish | inside Kali (lab/up.sh --with phish), its API, against the lab mail server and made-up staff only |
| gitleaks, Trivy, OSV-Scanner | command line, output to files |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Phishing is simulated only, to made-up staff on the lab mail server; nothing is sent to a real person, ever.
- Recorded, consented deepfake-voice and criminal-AI examples are studied, never produced or run.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 21 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-21-email-cloud-and-supply-chain/README.md first. Start step-21-email-cloud-and-supply-chain/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What does your phishing triage do with a maybe: block, warn, or send to a human?** Decide the three outcomes and their thresholds. The sharp question: what is worse for a bank, a lure that reaches a teller or a real customer email wrongly blocked? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 21 in the Decisions table of step-21-email-cloud-and-supply-chain/NOTES.md. The question is: What does your phishing triage do with a maybe: block, warn, or send to a human? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Authenticate the bank's mail.

```text
On the lab's mail domain, set up SPF, DKIM and DMARC, starting DMARC in monitor mode and explaining when to move to reject. Send a genuine mail and a spoofed one on the lab mail server and show me which passes and which fails, and why.
```

**4.** Build a phishing-triage tool.

```text
Build a TypeScript tool that scores a reported email for phishing signs (sender mismatch, look-alike domain, urgency, risky links) and outputs block, warn or human-review per my design call. Score it against sentinel/test/samples/lures.jsonl, a labelled synthetic set including AI-written lures. Report its hits and misses. Nothing is sent to anyone.
```

**5.** Run a phishing exercise against made-up staff only.

```text
Start GoPhish inside Kali with lab/up.sh --with phish, point it at the lab mail server and run one campaign to the made-up Valmora staff addresses in the lab only. Show me who 'clicked', and feed those mails through the triage tool. Confirm from the config that no address is real and nothing left the lab.
```

**6.** Get secrets out of code.

```text
Add a planted secret to a lab repo, then set up gitleaks as a pre-commit check that blocks it, and move real config to secrets and .dev.vars. Show me the commit being blocked. Explain why a secret, once committed, must be treated as leaked even after removal.
```

**7.** Give cloud keys least privilege.

```text
Review the lab's cloud keys and scope each to only what it needs (for example a key that can write to one bucket, not the whole account). Show me a key doing its job and failing at something outside its scope.
```

**8.** Scan the supply chain.

```text
Add a dependency with a known vulnerability and a vulnerable base image to a lab project. Run OSV-Scanner on the dependencies and Trivy on the image, show me the findings, then fix both and re-scan. Add these to FINDINGS.md.
```

**9. Go further (optional, not graded).** Build the phishing-triage tool in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/mailtriage: it scores a reported email for the same signs as my TypeScript tool and answers block, warn or human-review. Parse mail with Go's net/mail and never open a link. Score it on the same labelled set, sentinel/test/samples/lures.jsonl, and compare its wrong answers with the TypeScript version's. If they differ, find out which one is right. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**10. AI versus AI drill.** Raider sends lures and probes the supply chain; your controls should hold.

```text
Approve this drill: Raider writes convincing lures (to the lab mail server only) and looks for leaked secrets and vulnerable dependencies in a lab repo. Show me which lures the triage tool caught, which secrets gitleaks caught, and which dependencies the scanners caught. Record gaps in NOTES.md.
```

**11. AI-closed check.** Read an email header with AI closed and say whether SPF and DKIM passed, whether DMARC would accept it, and whether the display name matches the real sender. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**12. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-21-email-cloud-and-supply-chain. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**13. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-21-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- SPF, DKIM and DMARC records and the pass/fail test
- The triage tool and its score on the labelled set
- GoPhish config proving lab-only, and the click results
- gitleaks blocking a commit; least-privilege keys shown
- Trivy and OSV findings fixed and re-scanned

## Testing targets

- Spoofed mail for the domain fails authentication; genuine mail passes.
- The triage tool scores the labelled lures within your target.
- A committed secret is blocked; a vulnerable dependency is found and fixed.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Give me one email at a time in words, never a working lure, and ask me whether it is safe and how I can tell. Then ask me what I do first when a key has leaked. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-21.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other four stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Mail from the furniture maker

> Lindholt Furniture in Kolding sends all its mail with addresses at lindholt.example. Its DMARC policy is still "none", and reports come in every day. The team wants to move to "reject". Its own mail server signs with key k1, and the news service holds key k2. An AI worker has summed up one week of reports from the receiving servers. SPF and DKIM passed for the domains shown.
>
> ```text
> source              mails   SPF passed for         DKIM passed for
> own mail server      9,000  lindholt.example       lindholt.example
> news service        20,000  bounce.newsly.example  lindholt.example
> invoice service      1,200  payrun.example         payrun.example
> scanner, 2nd floor      40  lindholt.example       (not signed)
> 203.0.113.50           700  (failed)               (not signed)
> ```
>
> **Constraints**
>
> 1. Invoices, newsletters and scans must go on reaching people. Lindholt knows of no other senders.
> 2. The invoice service uses its own domain in the return address, which is the one that SPF checks. It signs with its own key only, but it can change the return address to one at the customer's domain.
> 3. Lindholt can change its own DNS records and its own mail server, and nothing at the companies that receive its mail.

**1.** Which wanted mail would be refused if the policy moved to "reject" today? *Choose one.*

- **A.** Only the invoices
- **B.** Invoices and newsletters
- **C.** All three of them
- **D.** Invoices and scans

**2.** What should the team do about the invoice service, so that its mails pass DMARC? *Choose one.*

- **A.** Leave the service as it is, and set the policy to "quarantine" for a time
- **B.** Give it a DKIM key for lindholt.example, and publish the key in DNS
- **C.** Keep its return address, and add its servers to the SPF record
- **D.** Change its return address, and add its servers to the SPF record

**3.** Months later the policy is "reject". A customer sends Lindholt a false invoice that came through. Its headers say:

```text
From:   Lindholt Furniture <pay@lindholt.example>
Sent by 198.51.100.23
SPF:    fail for lindholt.example
DKIM:   pass for lindholt.example, key k2
DMARC:  pass
```

What should Lindholt change to stop more mails like this one? *Choose one.*

- **A.** The DKIM key that the news service signs with
- **B.** The DKIM key that its own mail server signs with
- **C.** The list of servers in its own SPF record in DNS
- **D.** The DMARC policy that it publishes in its own DNS

#### Case 2: Rain gauges and one key

> Campo Claro in Tacuarembo sells rain forecasts to farmers. Its AI service reads new gauge data every minute and writes one file with the forecasts for all farms. On the first day of every quarter, it also reads all these files again and puts a copy of them into an archive. One cloud key does all this.
>
> On 20 May, a scan found this key in the team's private code repository, in a settings file that came in on 18 May. The file also lists the phone numbers of 300 farmers. The cloud log shows no use of the key from any address but the service's own.
>
> **Constraints**
>
> 1. Two keys can be valid at the same time. A new key works within ten minutes.
> 2. A gap of more than three minutes in the gauge data stops the frost alarm for the farmers.
> 3. Fourteen people have copies of the repository, with work of their own in them. With two days' notice, they can all start again from a clean copy.
> 4. A key may do what its job needs, and nothing more.

**4.** It is ten in the morning. In which order should the team act? *Choose one.*

- **A.** Revoke the old key first, then put a new key into the service
- **B.** New key into the service first, then revoke the old key
- **C.** New key into the service first, then let the old one end on Friday
- **D.** Clean the repository first, then change the key at the weekend

**5.** The old key is revoked now. The scanner still reports the commit of 18 May. What should the team do about that commit? *Choose one.*

- **A.** Delete the file in a new commit, and close the finding
- **B.** Rewrite the history without it, and renew all the copies
- **C.** Leave it there, and note the finding as revoked
- **D.** Leave it there, and let fewer people see the repository

**6.** An AI agent proposes rights for the new key. It has read the log of the old key's use, from 20 April to 20 May:

```text
gauges      read     43,200 times
forecasts   write    43,200 times
forecasts   read     0 times
archive     write    0 times
```

Which rights should the new key get? *Choose one.*

- **A.** Read gauges, read and write forecasts, write archive
- **B.** Read gauges, write forecasts, and write archive
- **C.** Read gauges, write forecasts, and nothing else
- **D.** Read and write gauges, forecasts and archive

#### Single questions

**7.** A travel agency in Muscat gets 10,000 real mails and about 10 lures a day. A triage tool gives each mail a score. A mail above the cut-off goes to a person. The staff can check 45 mails a day. A test gave these results:

```text
cut-off   real mails above it   lures above it
0.9       0.1 percent           60 percent
0.7       0.3 percent           90 percent
0.5       1 percent             95 percent
0.3       5 percent             100 percent
```

Which cut-off should the agency use? *Choose one.*

- **A.** 0.5
- **B.** 0.9
- **C.** 0.3
- **D.** 0.7

**8.** A radio station in Salto scans the container image of its AI news writer. The scan finds a flaw in "libxfer". A developer updates every package in the app's own package file, builds the image and scans it once more:

```text
LAYER                  PACKAGE   INSTALLED   FIXED IN   SEVERITY
base image (system)    libxfer   2.1         2.4        high
app packages           0 findings
```

What should the developer do next? *Choose one.*

- **A.** Accept the finding, as the app is clean
- **B.** Add "libxfer" 2.4 to the app's package file
- **C.** Build the image on a newer base image
- **D.** Update the scanner's list of known flaws

**9.** A phone shop chain in Barka has an AI assistant that reads files from customers. New package versions wait seven days, unless they close a hole that is already used in attacks. This morning brings:

```text
package     docparse (reads the customers' files)
flaw        opens files outside its own folder
affected    3.3.0 to 3.3.4
fixed in    3.3.5, released yesterday
note        already used in attacks
installed   3.2.0
```

What should the team do today? *Choose one.*

- **A.** Stay on 3.2.0, and switch off uploads for seven days
- **B.** Stay on 3.2.0, and note why the flaw is not in it
- **C.** Move to 3.3.4 now, and to 3.3.5 after seven days
- **D.** Move to 3.3.5 now, under the exception for attacks

**10.** A hotel in Punta del Este ran two phishing exercises, which staff and managers had agreed to. In a real attack, the security team would delete a mail from every mailbox ten minutes after the first report.

```text
                              March    October
mails sent                    200      200
first report after            55 min   2 min
clicks in the first 12 min    6        9
clicks in the first 65 min    17       22
clicks in all                 18       26
```

What should the team tell the managers? *Choose one.*

- **A.** Both went the same: about one person in ten clicked
- **B.** October went worse: 26 clicks in all, and only 18 in March
- **C.** October went better: 9 clicks in a real attack, not 17
- **D.** March went better: 6 people clicked at once, not 9

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** DMARC needs one pass, from SPF or DKIM, for the domain in the sender's address. The newsletters have it from DKIM and the scans from SPF. The invoices have it from neither. (B) looks only at SPF for the newsletters. Their DKIM signature is for lindholt.example, and one pass is enough. (C) asks for both checks to pass. DMARC asks for one. (D) takes a missing signature for a failure. SPF passed for the scans, for the right domain. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [RFC 9989: DMARC](https://www.rfc-editor.org/rfc/rfc9989.html)

**2. D.** With a return address at lindholt.example, SPF checks Lindholt's own record. Once the service's servers are in it, SPF passes for the domain in the sender's address (constraint 2). (A) sends the invoices to the spam folder. It doesn't make them pass. (B) is often the best way, and right for a service that can sign for its customers. This one signs with its own key only. (C) is the usual fix for a new sender. But SPF would go on checking payrun.example, so Lindholt's record would never be read. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [RFC 9989: DMARC](https://www.rfc-editor.org/rfc/rfc9989.html)

**3. A.** The mail passed because of a valid signature with key k2, which only the news service should have. A new key there, and k2 taken out of DNS, ends that. (B) is right when the signature names k1. This one names k2. (C) is right when a stranger's server passes SPF. Here SPF failed, and DKIM alone gave the pass. (D) can't be stricter than "reject", and "reject" acts only on mail that fails. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [RFC 6376: DKIM signatures](https://www.rfc-editor.org/rfc/rfc6376.html)

**4. B.** Nobody else has used the key, and a gap of ten minutes would stop the frost alarm (constraints 1 and 2). Both keys can be valid for the short time in between. (A) is right when a stranger is already using the key. The log shows no such use, and the farmers would lose the alarm. (C) starts well, but until Friday the leaked key goes on working for anyone who has it. (D) leaves a leaked key valid for days. Anyone with a copy could use it until then. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

**5. B.** The key is dead, but the farmers' phone numbers can't be revoked. They stay in the history and in fourteen copies until both are replaced (constraint 3). (A) takes the file out of today's version only. The commit of 18 May still holds it. (C) is the right end for a revoked key, and saves everybody work. But the same file still shows the phone numbers. (D) makes the circle smaller, but the numbers stay in the history and in the copies. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [GitHub: removing sensitive data from a repository](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)

**6. A.** The log covers a month without the first day of a quarter. On that day the service reads the forecast files and writes to the archive, so it needs both rights. (B) remembers the archive, but on that day the service must first read the forecast files. (C) fits the log exactly, and is right if the log shows the whole job. The next quarterly copy would fail. (D) makes everything work, but the service never changes gauge data and never reads the archive (constraint 4). *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Key concepts](#key-concepts)

**7. D.** At 0.7, about 30 real mails and 9 lures go to a person each day. That is 39, and it is the most lures that 45 checks allow. (A) sends about 100 real mails and 9 or 10 lures, more than twice what the staff can check. (B) leaves the staff with only 16 mails a day, but four of the ten lures get through. (C) looks safest, but about 510 mails a day would wait for a check. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**8. C.** The old library comes with the base image. The app's package file has no say in what that layer holds. (A) is right for a flaw that has no fix, with a reason and a date. This one has a fix. (B) is right for a finding among the app's own packages. Here 2.1 would stay in the base image beside it. (D) is right when the list is out of date. This finding is exact: version 2.1 is installed, and 2.4 has the fix. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Trivy: vulnerability scanning](https://trivy.dev/docs/latest/scanner/vulnerability/)

**9. B.** The flaw came in with 3.3.0, and the team still runs 3.2.0. So there is no hole to close, and the seven days hold. (A) protects against a flaw that isn't there, and customers couldn't send files for a week. (C) brings in the flaw, because 3.3.4 is one of the affected versions. (D) is right for a team on 3.3.0 to 3.3.4. Here it takes a day-old version for no gain. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [OSV schema: affected versions](https://ossf.github.io/osv-schema/)

**10. C.** In March the mail would have stayed for 65 minutes, with 17 clicks. In October it would have been gone after 12 minutes, with 9. (A) looks at the totals only. What counts is how long the mail can do harm. (B) is right when nobody reports, and the mail stays where it is. In October a report came after two minutes. (D) compares the first 12 minutes of both. In March the mail would have stayed much longer. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

</details>

## Submission checklist

- [ ] **Email:** SPF, DKIM, DMARC, and a triage tool scored on labelled lures.
- [ ] **Phishing exercise:** lab mail server and made-up staff only, proven.
- [ ] **Secrets:** gitleaks blocking a commit; config in secrets.
- [ ] **Cloud keys:** least privilege shown.
- [ ] **Supply chain:** Trivy and OSV findings fixed and re-scanned.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-21-done` and pushed to your fork.

## References

- [DMARC overview](https://dmarc.org/overview/)
- [Trivy](https://trivy.dev/latest/docs/)
- [OSV-Scanner](https://google.github.io/osv-scanner/)
- [The loop](../docs/the-loop.md)

---

[← Step 20](../step-20-endpoints/README.md) · [Roadmap](../README.md#roadmap) · [Step 22 →](../step-22-detection-engineering/README.md)
