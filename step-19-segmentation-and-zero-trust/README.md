# Step 19: Segmentation and Zero Trust

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 19` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You stop an attacker who is already inside from reaching the money. You turn the zones from step 3 into enforced firewall rules between them, then go further than a flat network allows: identity-aware access, where reaching the payments server depends on who you are and what device you're on, not just which network you sit in. Raider tries to move from a staff desktop to the payments server, and you make it fail.

> 🏦 **Valmora's ask:** In the rival bank's robbery, the attackers got onto a staff desktop and walked straight to the payments server. Farah wants a network where getting one desktop gets you almost nothing.

> 🎓 **In a class?** This step is part of **class 17 of 26** at the beginner pace, or **class 9 of 15** (with steps 17 and 18) at the faster pace. Open the [class 9 workspace](../docs/classes/class-09.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 4 (Network services and security); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** In early 2026, an AI-assisted attacker got in through exposed firewalls with weak passwords, then used stolen credentials to try to move deeper into each network ([AWS Security Blog](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale/)). AWS lists network segmentation among the most effective defences, and that is what you build here.

> 🧱 **Milestone 4: defend the network.** You turn milestone 3's findings into standing defences: segmentation, endpoint response, email and supply-chain controls, and detection engineering. Each ends in the loop, and the milestone's drill pits Raider against what you built ([the loop](../docs/the-loop.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page): firewall rules between the zones, on the Linux routers
- [OPNsense documentation](https://docs.opnsense.org/): a full firewall option with a console
- [Cloudflare Access](https://developers.cloudflare.com/cloudflare-one/policies/access/): identity-aware access to a protected service
- [MITRE ATT&CK](https://attack.mitre.org/): lateral movement, the technique you block

## Why this step matters

Most of the damage in a breach comes after the first foothold, when an attacker moves sideways to something valuable. Segmentation and zero trust make each step cost something: a firewall between zones, and access that checks identity and device, not just network location. This is where step 3's VLANs and step 17's directory become a defence that holds.

## What you will learn

- How to turn zones into enforced firewall rules with a default-deny stance
- What lateral movement is and how segmentation breaks it
- What zero trust means in practice: identity- and device-aware access
- How to prove segmentation with a test that tries to cross it

## What you will build

Default-deny firewall rules between every pair of zones, allowing only what the business needs; identity-aware access to the payments server so only an approver on a managed device reaches it; a test that tries every cross-zone move; and a detection rule for an attempt to cross a boundary.

## Key concepts

- **Segmentation:** dividing a network so a breach in one part doesn't reach another
- **Default deny:** blocking everything except what is explicitly allowed
- **Lateral movement:** an attacker moving from the first machine to more valuable ones
- **Zero trust:** trusting no request by its network location; checking identity and device each time
- **Microsegmentation:** rules fine enough to control traffic between individual services, not just zones

## Prerequisites

- [Step 18](../step-18-write-it-up/README.md) finished and tagged `step-18-done`.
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

From a compromised staff desktop, no path reaches the payments server; every allowed flow has a business reason; the cross-zone test proves it; and an attempt to cross a boundary raises an alert.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| nftables | rules in files in `lab/configs/`, applied by your agent, reviewed by you |
| Cloudflare Access or a lab equivalent | policy as config for the protected service |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Firewall rules change only through reviewed files, never one-off commands.
- Default deny: a flow not listed is blocked.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 19 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-19-segmentation-and-zero-trust/README.md first. Start step-19-segmentation-and-zero-trust/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which flows between zones does Valmora actually need, and what is the default?** List the real flows (staff to web, ATM to controller, and so on). Everything else is denied. The sharp question: what breaks the day you turn on default deny, and how do you find out safely? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 19 in the Decisions table of step-19-segmentation-and-zero-trust/NOTES.md. The question is: Which flows between zones does Valmora actually need, and what is the default? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write default-deny rules between the zones.

```text
Turn my step 3 zones into nftables rules on the lab routers with a default-deny stance: list only the flows the business needs, each with a comment and a business reason, in lab/configs/firewall/. Apply them and show me what still works and what stopped. Roll back anything that broke a needed flow and add that flow explicitly.
```

**4.** Prove the segmentation with a test.

```text
Extend tests/zones.sh to try every cross-zone move an attacker might: staff to payments, guest to staff, ATM to directory, and so on. Each must be blocked unless it's a listed flow. Save the matrix to evidence/segmentation.txt.
```

**5.** Add identity-aware access to the payments server.

```text
Put the payments server behind identity-aware access so reaching it needs an approver's identity and a managed device, not just being on the staff VLAN. Use Cloudflare Access for its edge, or a lab reverse proxy that checks the Better Auth session and a device marker. Show me an approver reaching it and an analyst, on the same network, refused.
```

**6.** Let Raider try to move, and block it.

```text
Approve this drill plan: from a foothold on a staff desktop, Raider tries to reach the payments server by every route. Run it in the lab and show me each attempt blocked, and which control blocked it (firewall, identity-aware access or the directory fix from step 17).
```

**7.** Detect the attempt.

```text
Write a detection rule (Suricata or Wazuh) that fires when a host tries to open a connection across a zone boundary it shouldn't, mapped to ATT&CK lateral movement. Test it by repeating one blocked move and showing the alert and a Sentinel case.
```

**8. AI versus AI drill.** Raider tries to move from a staff desktop to the payments server.

```text
Run the full drill: Raider attempts lateral movement across Valmora HQ. Record time to reach any new zone (should be none), which controls held, which detection rules fired, and anything that got further than you expected. Put it in NOTES.md.
```

**9. AI-closed check.** Read a firewall ruleset with AI closed and say which of five flows it allows, and whether a staff desktop could reach the payments server. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-19-segmentation-and-zero-trust. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-19-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `lab/configs/firewall/` with a reason per rule
- `evidence/segmentation.txt`
- Identity-aware access shown allowing and refusing
- The lateral-movement detection rule and a Sentinel case
- The drill result

## Testing targets

- No path from a staff desktop to payments.
- Every allowed flow has a business reason; the test matrix passes.
- A cross-boundary attempt raises an alert.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Tell me that an attacker already has one staff laptop. Ask me where they can go next, one step at a time, and which rule stops them. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-19.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other four stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Between the office and the vats

> Ballyvourn Dairy, near Cork, has four zones, with one firewall between them: office 10.20.10.0/24, plant 10.20.20.0/24, guests 10.20.30.0/24 and servers 10.20.40.0/24. The office has 60 PCs, and staff open the server sites in a browser. The firewall reads its lines from the top, and the first line that fits decides.
>
> ```text
> 1  allow  answers to connections that were allowed
> 2  deny   10.20.30.0/24  ->  any
> 3  allow  10.20.10.0/24  ->  10.20.40.0/28   tcp 443
> 4  deny   10.20.10.0/24  ->  any
> 5  allow  10.20.10.15    ->  10.20.40.20     tcp 22
> 6  allow  10.20.20.0/24  ->  10.20.40.50     tcp 8883
> 7  deny   any            ->  any             write to log
> ```
>
> **Constraints**
>
> 1. Two machines in the same zone talk through the switch, and their traffic never passes the firewall.
> 2. Line 4 must stay, because the auditor reads its counter every month.
> 3. Each line may allow only what the dairy's work needs, and each has a written reason.

**1.** Orla looks after the servers, from the machine 10.20.10.15. SSH to 10.20.40.20 doesn't open. What should the team change? *Choose one.*

- **A.** Let line 5 allow the whole office
- **B.** Add a line for the way back to Orla
- **C.** Put line 5 above line 4
- **D.** Add port 22 to what line 3 allows

**2.** The payroll site moves from 10.20.40.12 to 10.20.40.22. The office has to reach it with HTTPS, as before. What must change? *Choose one.*

- **A.** A new line for .22, above line 4
- **B.** A new line for .22, below line 6
- **C.** Line 3 gets the mask /24 for the servers
- **D.** Nothing, as line 3 already fits .22

**3.** The PC 10.20.10.31 has caught a worm. In ten minutes it tried to open file shares (tcp 445) on the addresses 10.20.40.60 to 10.20.40.99. The firewall's log shows nothing of it. What would have shown it to the team? *Choose one.*

- **A.** A sensor for traffic between office PCs
- **B.** A log entry for what line 3 allows
- **C.** An alert on what line 7 has logged
- **D.** A log entry for what line 4 denies

#### Case 2: The gate before the payments

> Saging Tagum, a growers' cooperative in the Philippines, pays 3,000 families each week. The payments server used to be open to the whole staff network. Now a gate stands before it, which checks the person and the laptop. The gate has the address 10.9.0.5, and the staff network is 10.9.4.0/24. A managed laptop is one that the IT team looks after.
>
> ```text
> Rule A  allow  group Approvers   if: managed laptop
> Rule B  allow  group Finance     if: managed laptop, and staff network
> Anyone else, or anything else: refused
> ```
>
> **Constraints**
>
> 1. The gate checks person and laptop at the sign-in, which holds for 12 hours. It writes each request to its log.
> 2. The accounts server makes the payment file at 02:00. The bank takes it until 11:00, and the approvers start at eight.
> 3. The gate can check people only. It will be able to check programs next year. Nobody gets in because of an address alone.

**4.** On a Tuesday, four people open the payments page. Liza is in the group Approvers, and Ben in the group Finance:

```text
1  Liza, managed laptop, wifi of a hotel
2  Ben,  managed laptop, wifi of a hotel
3  Liza, own tablet,     staff network
4  Ben,  own phone,      staff network
```

Who gets in? *Choose one.*

- **A.** Requests 3 and 4
- **B.** Requests 1 and 2
- **C.** Only request 1
- **D.** Requests 1 and 3

**5.** In an agreed drill, an AI attacker works on a clerk's PC, which is managed. The team has two notes:

```text
Attacker          14:19  finds Liza's sign-in for the gate on this PC,
                         made at 05:10 today
                  14:20  opens the payments page
Payments server   14:20  payments page sent to 10.9.4.31
```

Which change would have stopped this visit to the page? *Choose one.*

- **A.** A sign-in at the gate holds one hour
- **B.** The server takes connections only from the gate
- **C.** The gate asks for a longer password
- **D.** Rule A asks for the staff network too

**6.** After the drill's fixes, the nightly payment file no longer reaches the payments server. How should it get there this month? *Choose one.*

- **A.** The program gets an identity for this one task
- **B.** The gate lets the accounts server's address pass
- **C.** The program uses the sign-in of an approver
- **D.** An approver sends the file by hand each morning

#### Single questions

**7.** A textile mill in Monastir plans default deny between its zones. An AI agent will read the firewall's log and draft one line for each flow that it finds. Logging began on 1 March, and today is 14 March. The stock count runs over the network on the last day of each month, and the tax upload on the last day of March, June, September and December. When should the mill switch over? *Choose one.*

- **A.** On 15 March, with the flows found until then
- **B.** On 1 April, with the flows found until then
- **C.** On 1 July, with the flows found until then
- **D.** On 15 March, adding whatever breaks later

**8.** The fish auction in Killybegs has a Linux firewall with nftables. Port 5432 from the office to the database stays closed, although the team's file allows it. Two chains look at the same forwarded packets:

```text
team's chain    priority 0    policy accept
    office -> database, tcp 5432     accept
    answers to open connections      accept
maker's chain   priority 10   policy drop
    office -> database, tcp 443      accept
    answers to open connections      accept
```

What opens the port, and nothing else? *Choose one.*

- **A.** Set the maker's chain to policy accept
- **B.** Give the team's chain the priority 20
- **C.** Allow 5432 in the maker's chain too
- **D.** Move the team's 5432 line to the top

**9.** A shipyard in Subic has a rule that raises an alert for each denied connection between two zones. In a drill, an attacker made only three tries, from the scanner's own machine, at 11:00. The rule caught them, but nobody saw the alert among the others:

```text
source                      alerts per day   when
vulnerability scanner       560              01:00 to 02:00
all other machines           12              all day
```

How should the rule change? *Choose one.*

- **A.** Raise an alert only after 20 denied tries by one machine
- **B.** Leave out the scanner's machine at any time of the day
- **C.** Raise one alert each day, with a list of all denied tries
- **D.** Leave out the scanner's machine between 01:00 and 02:00

**10.** An insurance office in Sfax ran an agreed drill with an AI attacker. Staff save files on the file server all day. The backup server must reach every server. The person on call needs 15 minutes to cut off a PC.

```text
10:00  attacker on the reception PC, finds the sign-in of "localadmin"
10:04  reception PC -> payments       denied, alert raised
10:09  reception PC -> file server    signed in as localadmin
10:12  file server -> backup server   signed in as localadmin
10:15  backup server -> payments      connected, wrong password
```

Which change stops this attack the earliest, while the office can go on working? *Choose one.*

- **A.** No way from the reception PC to the file server
- **B.** A call to the person on call at the first alert
- **C.** A different localadmin password on every machine
- **D.** No way from the backup server to the payments

### Answers

<details>
<summary>Show the answers</summary>

**1. C.** Line 4 fits everything from the office that line 3 didn't allow, so line 5 is never reached. (A) opens the server to more people, and line 4 would still stop them first. (B) is right on a firewall that keeps no record of connections. Here line 1 already lets the answers through. (D) reaches only 10.20.40.0 to 10.20.40.15. The server .20 lies outside, and the whole office would get port 22. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Cisco: Configure IP Access Lists](https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html)

**2. A.** A /28 has 16 addresses, so line 3 ends at 10.20.40.15. The new line has to come before line 4, which stops the rest of the office's traffic. (B) would never be read for the office, because line 4 fits first. (C) makes the site work, but opens HTTPS on every server. The office needs one more (constraint 3). (D) is right for a new address up to .15. The address .22 is outside the /28. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Step 02, Key concepts](../step-02-address-plan-and-subnetting/README.md#key-concepts)

**3. D.** The tries went from the office to the servers, so they came to the firewall. Line 3 allows only port 443, so line 4 denied them, and it writes no log. (A) is right for a worm that goes from one office PC to the next, because the firewall never sees that. These tries left the office zone. (B) would record visits to the server sites with HTTPS. Port 445 doesn't fit this line. (C) helps when somebody has to read a long log. Here line 7 logged nothing, because line 4 decided first. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Instructions](#instructions)

**4. C.** Rule A asks for the group and a managed laptop, and says nothing about the place. The other three each miss something that their rule asks for. (A) trusts the staff network, as the old setup did. Both devices are private ones. (B) would be right if rule B didn't ask for the staff network. Ben is in a hotel. (D) looks only at the person. Liza's own tablet is not managed. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Cloudflare Access policies](https://developers.cloudflare.com/cloudflare-one/access-controls/policies/)

**5. B.** The server sent its page to 10.9.4.31, a PC in the staff network, and not to the gate at 10.9.0.5. The attacker went around the gate, so no rule there could stop them. (A) is right when an old sign-in is used at the gate. Liza's was still good, but this visit didn't need it. (C) helps against guessing at the gate. Nobody guessed here, and the gate was not asked. (D) makes the gate stricter. The PC stands in the staff network anyway, and its visit never came to the gate. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [NIST SP 800-207, Zero Trust Architecture](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-207.pdf)

**6. D.** The gate can check only people for now (constraint 3). An approver starts at eight, and the bank takes the file until 11:00. (A) is the best way as soon as the gate can check programs. That comes next year. (B) works at once, but then anybody on that server gets in. The rule says that an address alone is not enough. (C) would write a person's name in the log for work that they didn't do, and give the program all of their rights. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**7. B.** The stock count and the tax upload both run on 31 March. After that day, the log holds the rare flows too, and the agent can draft lines for them. (A) is right when every flow has run since 1 March. Two of them haven't, and they would fail on 31 March. (C) waits for a second tax upload. The first one already shows the flow. (D) is quick, but it finds out about the tax upload on the very day when it is due. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**8. C.** In nftables, an accept ends only its own chain. The packet then goes on to the next chain, and there the policy drops it. (A) opens the port, but also everything else that the maker's chain now stops. (B) only changes the order. The maker's chain would then drop the packet first, and a drop is final. (D) helps when an earlier line of the same chain drops the packet. Here it passes the team's chain and is dropped after it. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [nft manual page, Overall evaluation of the ruleset](https://www.netfilter.org/projects/nftables/manpage.html)

**9. D.** That takes away 560 alerts that are known and planned. The 12 others stay, and so does a try from the scanner's machine at 11:00. (A) would miss the three tries, and still raise alerts for the scanner. (B) ends the noise too, but the attacker in the drill sat on that very machine. (C) is easy to read, but the team might hear of an attacker many hours later. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Sigma: conditions and filters](https://sigmahq.io/docs/basics/conditions.html)

**10. C.** The sign-in from the reception PC worked on two more machines. With a different password on each, the attacker would have stayed on the reception PC at 10:09. (A) would stop the move at 10:09, but reception also saves its files there. (B) is right when somebody can act within minutes. From 10:04, the PC would be cut off at 10:19, after the last move. (D) comes at the last step only, and the backup server must reach every server. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Windows LAPS overview](https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview)

</details>

## Submission checklist

- [ ] **Default deny:** only needed flows allowed, each with a reason.
- [ ] **Test:** every cross-zone move tried, matrix committed.
- [ ] **Zero trust:** payments behind identity- and device-aware access.
- [ ] **Detection:** lateral movement caught, as a Sentinel case.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-19-done` and pushed to your fork.

## References

- [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page)
- [Cloudflare Access](https://developers.cloudflare.com/cloudflare-one/policies/access/)
- [The loop](../docs/the-loop.md)

---

[← Step 18](../step-18-write-it-up/README.md) · [Roadmap](../README.md#roadmap) · [Step 20 →](../step-20-endpoints/README.md)
