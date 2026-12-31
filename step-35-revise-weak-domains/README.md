# Step 35: Revise Your Weak Domains

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 35` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You revise the way an engineer does: by fixing things that break. For each weak domain from your baseline, your agent plants a fault in a throwaway copy of your own lab, and you diagnose it with AI closed. CCNA domains get timed drills; SecAI+ domains get scenario drills on Sentinel and the support worker. If you started networking from zero, this step is also where you add the extra CCNA revision CCNA usually needs.

> 🏦 **Valmora's ask:** Farah's advice to every new engineer: "Don't reread your notes. Break something and fix it."

> 🎓 **In a class?** The exam steps 34 to 36 are done at home after the last class. Studying on your own? Do them after the capstone ([semester edition](../docs/semester-edition.md)).

> ⏱️ **Exam preparation, at home after the last class.** Steps 34 to 36 deploy nothing and add nothing to Sentinel. They are graded pass or fail on the evidence in each step's `work/` folder. PCCD-F is your first exam; its two papers mirror Cisco's CCNA 200-301 v2.0 and CompTIA's SecAI+ (CY0-001), and passing a paper is your signal to book the exam it mirrors ([PCCD-F exam guide](../docs/pccd-f-exam-guide.md)). This bootcamp prepares you for these exams; it isn't endorsed by Cisco or CompTIA.

> 🧮 **CCNA from zero needs more time.** CCNA alone often takes 150 hours or more for someone new to networking. If that's you, plan extra revision here (subnetting speed, show-command reading, IOS forms in Packet Tracer as optional practice) before you book it.

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): the domains you revise
- [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/): the objectives you revise
- [Cisco Packet Tracer (Networking Academy)](https://www.netacad.com/cisco-packet-tracer): optional: IOS practice

## Why this step matters

Rereading feels like work and teaches little. Retrieval and diagnosis teach: being handed a broken network and finding the fault, or a Sentinel finding and spotting what's wrong with it. Doing it with AI closed, on your own lab, is the closest practice there is to the exams and to the job.

## What you will learn

- How to plan revision from your baseline
- How to diagnose planted faults quickly with AI closed
- How to read SecAI+ scenarios about AI systems you've actually built
- How to measure whether revision worked

## What you will build

`work/revision-plan.md` from your baseline; a log of fault drills (CCNA) and scenario drills (SecAI+), each with the planted fault, your diagnosis, time taken and result; and a second scored practice set compared with your baseline.

## Key concepts

- **Retrieval practice:** recalling and applying knowledge without notes, the most effective way to revise
- **Throwaway branch:** a copy of your work on a branch you delete afterwards, so planted faults never reach your real work
- **Scenario question:** a question that describes a situation and asks what to do, the style both exams use

## Prerequisites

- [Step 34](../step-34-know-the-exams/README.md) finished and tagged `step-34-done`.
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

Every weak domain from the baseline has at least three drills logged, your times are falling, and a second practice set shows each weak domain improved.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Your lab | on a throwaway git branch; your agent plants faults and runs only the commands you name during a drill |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Faults are planted only on a throwaway branch of your own fork and in your own lab, and the branch is deleted afterwards.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 35 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-35-revise-weak-domains/README.md first. Start step-35-revise-weak-domains/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How will you split your revision hours between Paper N and Paper S?** Use your baseline. The sharp question: are you spending time where you score lowest, or where you enjoy studying most? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 35 in the Decisions table of step-35-revise-weak-domains/NOTES.md. The question is: How will you split your revision hours between Paper N and Paper S? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Plan revision from your baseline.

```text
Read step-34-know-the-exams/work/baseline.md and the Missed lines in my steps' NOTES.md files. Write step-35-revise-weak-domains/work/revision-plan.md: my weakest domains first, with the hours from my design call, and for each domain the kind of drill (fault drill, timed drill or scenario drill).
```

**4.** Run CCNA fault drills on a throwaway branch.

```text
Create a throwaway branch drill/<domain> in my fork, start the lab from it, and plant one fault in a weak CCNA domain without telling me what. I name every command; you only run it and show me the output. When I say done, reveal the fault and record my diagnosis, time and result in work/drills.md. Repeat for each weak CCNA domain, then delete the branch.
```

**5.** Practise the AI basics: 40 questions on SecAI+ Domain 1 ([ai-basics](ai-basics/questions.md)). The steps practise this domain least, so do them even if your baseline looks fine. Half of them are on six shared cases. Answer them on [their own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/ai-basics.html), which explains each answer and at the end gives you the lines for `work/ai-basics.md`. The next day, answer the ones you missed again, and add the result to that file. Or let your agent ask them:

```text
Use the practice-questions skill on step-35-revise-weak-domains/ai-basics. Ask me the 40 questions one at a time, in as many sittings as I need. When I finish, write my score for each objective (1.1, 1.2 and 1.3) and the numbers I missed in work/ai-basics.md, with the source to read for each miss. The next day, ask me the missed ones again.
```

**6.** Run SecAI+ scenario drills on your own AI systems.

```text
For each weak SecAI+ domain, give me a scenario based on Sentinel or the support worker (for example, a Sentinel finding with a subtle error, an audit-trail excerpt, or a tool description that's been changed). I answer with AI closed: what's wrong, why, and what to do. Then compare with the right answer and log it in work/drills.md.
```

**7.** Drill subnetting and show-command reading for speed.

```text
Give me timed subnetting drills and show-command reading drills (a routing table, an OSPF neighbour list, a VLAN brief) at exam speed, ten at a time, aimed at my mistakes. Log my times.
```

**8.** Measure again.

```text
Give me a second timed practice set in the same shape as my baseline (40 questions, both papers in their weights), with questions I haven't seen in the baseline. Keep the questions of a case together. Score it with my scorer and write work/progress.md comparing each domain with the baseline.
```

**9. AI-closed check.** The fault drills are the AI-closed check: you name every command. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-35-revise-weak-domains. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-35-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `work/revision-plan.md`
- `work/drills.md` with each drill's fault, diagnosis, time and result
- `work/ai-basics.md` with your score by objective
- `work/progress.md` comparing with the baseline

## Testing targets

- At least three drills per weak domain are logged.
- The throwaway branches are deleted.
- The second practice set is scored by your scorer.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Choose one of my weak objectives and have me teach it to you with an example from Valmora. Then ask me for a case where the opposite choice would be right. Don't open the mocks. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-35.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the PCCD-F style, tagged with the PCCD-F paper and domain they practise. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other four stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Two halls and a shop

> Yukimori Sake in Niigata has two brewing halls and a shop in the city. Three switches, S1, S2 and S3, form a triangle with one link between each pair. They run Rapid PVST+, and all VLANs have the same settings. All other machines use the switches' other ports.
>
> The link between S1 and S3 is a copper cable of 130 metres, Category 6. Both switches have a free slot for a fiber module. A router at the brewery, R1, reaches the shop's network, 10.60.0.0/16, over three lines. The fiber line and the mobile line have static routes. A slow radio line uses OSPF. When a line fails, its route goes too.
>
> ```text
> switch   priority          link       speed       cost
> S1       24576             S1 - S2    1 Gbps      4
> S2       28672             S2 - S3    1 Gbps      4
> S3       32768             S1 - S3    100 Mbps    19
> ```
>
> **Constraints**
>
> 1. The mobile line costs money for every gigabyte. It may carry traffic only while the fiber line is down. The radio line comes last.
> 2. The brewery may stand still only on Sundays.

**1.** It is Tuesday. A technician wants to unplug one of the three links for an hour. Which one can go without changing the path of any user's traffic? *Choose one.*

- **A.** S2 to S3
- **B.** S1 to S2
- **C.** S1 to S3
- **D.** None of them

**2.** The slowest link should run at 1 Gbps, without errors. Today, S3 shows for it:

```text
GigabitEthernet1/0/2 is up, line protocol is up (connected)
  Full-duplex, 100Mb/s, media type is 10/100/1000BaseTX
  48211 input errors, 48190 CRC, 0 frame
```

What should the brewery do on Sunday? *Choose one.*

- **A.** Lay a new copper cable of Category 6A
- **B.** Set both of the ports to 1 Gbps, full duplex
- **C.** Replace the cable with a crossover cable
- **D.** Lay a fiber, and use a module at both ends

**3.** The bill for the mobile line is high, although the fiber line was never down. R1 has these lines:

```text
ip route 10.60.0.0 255.255.0.0 172.16.1.2     (fiber)
ip route 10.60.0.0 255.255.0.0 172.16.9.2     (mobile)
```

What should be changed? *Choose one.*

- **A.** Give the mobile route a distance of 100
- **B.** Write the mobile route as 10.0.0.0/8
- **C.** Give the mobile route a distance of 120
- **D.** Give the fiber route a distance of 100

#### Case 2: Questions about pumps and prices

> Oued Water in Oujda gives its 300 staff an AI assistant. It searches the firm's documents, and a model writes an answer from the passages that it finds. A program copies all passages into a search index each night at 02:00.
>
> Every document has a label: "all staff" or "plant team". The index keeps the label that a document had at 02:00, and each person gets only passages that this label lets them see. Passages for all staff go to a model in the cloud. Passages for the plant team go to a model on the firm's own server. The staff ask for old price lists every day, because old contracts keep their old prices.
>
> **Constraints**
>
> 1. A document's owner may change its label at any time. The new label counts from 06:00 the next morning. If it is urgent, the owner calls the help desk, which takes the document out of the search.
> 2. Passages for the plant team may never go to the cloud. There are no exceptions.
> 3. A written answer is shown only with the passages on which it is based.

**4.** At 10:00, an owner changes the label of a pump plan from "all staff" to "plant team". The owner calls nobody. At 14:00, a clerk in the office gets a passage from it. What do the firm's rules ask for? *Choose one.*

- **A.** Leave the index, and remind owners whom to call
- **B.** A second build of the index each day, at noon
- **C.** An order to the model to leave out the plant team's plans
- **D.** A look at each document's present label at every search

**5.** In June 2026, a clerk asks for the price of a new water connection. The log shows:

```text
passages found   1  Price list 2025: connection 4,200 dirhams
                 2  Price list 2026: connection 4,650 dirhams
answer           "A connection costs 4,200 dirhams." (source: passage 1)
```

A new list comes every January. What should Oued Water change? *Choose one.*

- **A.** Check each number against its own passage
- **B.** Train the model on the firm's latest prices
- **C.** Search by the date for which a price is asked
- **D.** Pass on only the newest list that is found

**6.** The firm's own server is down for two days. The plant team needs its documents for a repair. The search still works. What may the assistant do for the team? *Choose one.*

- **A.** Show the passages, but write no answer
- **B.** Give no results until the server is back
- **C.** Use the cloud, with the plant lead's approval
- **D.** Use the cloud, with all names taken out

#### Single questions

**7.** A museum in Salzburg uses DHCP snooping and Dynamic ARP Inspection in VLAN 40. All ports in its public halls are untrusted. A new ticket printer in a hall can't use DHCP, so it has a fixed address. Nobody can reach it. The switch shows:

```text
%SW_DAI-4-DHCP_SNOOPING_DENY: 1 Invalid ARPs (Req) on Gi1/0/9, vlan 40.
([0000.5e00.5309/192.168.40.9/0000.0000.0000/192.168.40.1/...])
```

What should the museum add? *Choose one.*

- **A.** Port security with the printer's MAC on port Gi1/0/9
- **B.** A DHCP reservation for the printer's MAC address
- **C.** The trust setting for ARP inspection on port Gi1/0/9
- **D.** An ARP access list with the printer's two addresses

**8.** A bus company in Sendai watches 400 switches. Its station asks each one for its values over SNMPv3 every five minutes. Yesterday, a link went down for 40 seconds, and nobody noticed. The team wants to know about each such event, without much more traffic. What should it add? *Choose one.*

- **A.** Traps from the switches when a link changes
- **B.** Encryption for the values of the switches
- **C.** A question to each switch every 20 seconds
- **D.** A question to each switch every 60 seconds

**9.** A furniture maker in Dornbirn has an AI agent for its order system. Managers may give discounts, and clerks may not. Both use the agent, and managers give discounts through it every day. The log shows:

```text
10:12  chat         user: lena (clerk)   "Give order 881 ten percent off."
10:12  agent        calls set_discount(order 881, 10)
10:12  order system signed in as: agent-service (may give discounts)
10:12  order system discount saved
```

What should be changed? *Choose one.*

- **A.** The agent's instructions name who may ask for them
- **B.** The log keeps the person's name with each discount
- **C.** The tool checks the role of the person signed in
- **D.** The agent's account loses the right to discounts

**10.** A theatre in Osaka closed the account of a former employee. An AI tool reports: "The account was used the day before it was closed." The logs show:

```text
staff system   2 Dec 09:00   account closed          (Japan time, UTC+9)
VPN            1 Dec 23:40   account signs in        (UTC)
VPN            2 Dec 00:20   account's session ends  (UTC)
```

What really happened? *Choose one.*

- **A.** The session began after the closing and never ended
- **B.** The session began before the closing and ended after it
- **C.** The session began and ended before the account's closing
- **D.** The session began and ended after the account's closing

### Answers

<details>
<summary>Show the answers</summary>

**1. C.** S1 has the lowest priority number, so it is the root. S3 reaches it over S2 at a cost of 4 + 4 = 8, against 19 on the direct link. So spanning tree blocks the direct link. (A) carries all of S3's traffic to the root. It would be the blocked one only if the direct link were as fast as the others. (B) is S2's own way to the root, and S3 uses it too. (D) is right for a triangle without spanning tree. Here one link is always blocked. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Step 03, Key concepts](../step-03-switching/README.md#key-concepts)

**2. D.** Copper Ethernet at these speeds is made for 100 metres at most, and this cable has 130. Fiber goes much further, and both switches have the slot. (A) is the usual cure for CRC errors on a bad cable. A better category doesn't make 130 metres allowed. (B) asks more of a cable that already fails at 100 Mbps. (C) changes the order of the wires. The link is up, so the order is not the problem. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Cisco: Troubleshoot Switch Port and Interface Problems](https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6500-series-switches/12027-53.html)

**3. A.** Both static routes have distance 1 today, so R1 uses both lines. With 100, the mobile route waits behind the fiber route with 1, and still comes before OSPF with 110 (constraint 1). (B) makes the mobile route wait too, since its prefix is shorter. But the radio line's longer prefix would then also come first. (C) is the usual value for a backup behind OSPF. Here the radio line with 110 would then come before the mobile line. (D) turns the order around. The lower distance wins, so all traffic would use the mobile line. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [Step 05, Key concepts](../step-05-routing-between-sites/README.md#key-concepts)

**4. A.** The new label counts only from the next morning, and by then the index has been built again. For an urgent change, the owner should have called the help desk (constraint 1). (B) makes the gap shorter, but the rules allow the gap. They have another way for urgent cases. (C) leaves the decision to a model. At 14:00, the plan still counts as open to all staff. (D) is right when a new label counts at once. Here it counts from 06:00, and the build at 02:00 is early enough. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Step 11, Key concepts](../step-11-companies-people-and-records/README.md#key-concepts)

**5. C.** The answer repeats its source correctly, but the source belongs to another year. With a date on each list, the search gives the model only the list that holds for the question. (A) catches a number that the model made up. This number is exactly the one in passage 1. (B) puts the prices into the model, where they grow old in the same way and have no source. (D) would give the right price here, and is right when the newest list holds for everybody. But old contracts keep their old prices, and staff ask for those every day. *PCCD-F Paper S, Domain 1 (SecAI+ 1: Basic AI concepts related to cybersecurity).* *Read:* [OWASP LLM08:2025 Vector and Embedding Weaknesses](https://genai.owasp.org/llmrisk/llm082025-vector-and-embedding-weaknesses/)

**6. A.** No model is needed to show a passage that the team may see anyway. Nothing goes to the cloud (constraint 2), and no written answer is shown without its source. (B) keeps every constraint, and stops a repair for no reason. The search works without the model. (C) is right for a rule that a named person may open for a time. This one has no exceptions. (D) lowers the harm of a leak, but the passages would still go to the cloud. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Lesson 10.2: Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)

**7. D.** The inspection compares ARP with the table that DHCP snooping fills, and the printer never asked DHCP. An ARP access list tells the switch which IP and MAC address belong together. (A) limits who may use the port. The switch would still drop the printer's ARP. (B) is right for a printer that can use DHCP. This one can't. (C) would make the printer work. But the port is in a public hall, and any device plugged in there could send false ARP. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Cisco: Dynamic ARP Inspection](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/sec-crypto/fhs-sisf/fhs-and-sisf-configuration-guide/dynamic-arp-inspection.html)

**8. A.** With a trap, the switch reports by itself at the moment of the change. It sends nothing while nothing happens. (B) protects the values on their way. It doesn't make them come earlier. (C) would see a drop of 40 seconds. But it brings 15 times as many questions to 400 switches. (D) is right for finer traffic graphs. A drop of 40 seconds can still fall between two questions. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [Cisco: Configuring SNMP Support](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/snmp/configuration/xe-17-x/snmp-xe-17-book/nm-snmp-cfg-snmp-support.html)

**9. C.** The order system sees only the agent's account, which may do more than the clerk. The tool must check the right of the person for whom the agent acts. (A) leaves the check to the model, which can be talked into a yes. (B) helps to find such cases later. The discount would still be saved. (D) is right when nobody needs discounts through the agent. The managers use it for them every day. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Step 11, Key concepts](../step-11-companies-people-and-records/README.md#key-concepts)

**10. B.** In Japan time, the sign-in was at 08:40 on 2 December, and the end at 09:20. So the closing at 09:00 did not end the open session. (A) is right for a sign-in after 00:00 UTC without an end. The log shows both. (C) reads all three times as if they came from one clock. That is the AI tool's mistake too. (D) moves the times too far. 23:40 UTC is 08:40 in Japan, which is 20 minutes before the closing. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html)

</details>

## Submission checklist

- [ ] **Plan:** from the baseline, weakest first.
- [ ] **Drills:** CCNA fault drills and SecAI+ scenario drills, logged.
- [ ] **AI basics:** the 40 questions done, scored by objective, and the misses tried again.
- [ ] **Speed:** subnetting and show-command drills timed.
- [ ] **Progress:** a second set compared with the baseline.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-35-done` and pushed to your fork.

## References

- [PCCD-F exam guide](../docs/pccd-f-exam-guide.md)
- [Step 08's troubleshooting method](../step-08-troubleshoot-the-whole-network/README.md)

---

[← Step 34](../step-34-know-the-exams/README.md) · [Roadmap](../README.md#roadmap) · [Step 36 →](../step-36-timed-practice-and-booking/README.md)
