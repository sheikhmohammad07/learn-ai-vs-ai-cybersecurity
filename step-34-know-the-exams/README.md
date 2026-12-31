# Step 34: Know the Exams

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 34` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You learn the three exams the way you learned Valmora's network: by mapping them. You read PCCD-F's guide and the official CCNA v2.0 exam topics and SecAI+ objectives, map every domain to the steps and files in your own fork, and find where your evidence is thin. You build a small TypeScript scorer that marks your practice answers by paper and domain, and you sit a first timed practice set to see where you stand.

> 🏦 **Valmora's ask:** Farah will sponsor your CCNA and SecAI+ exams, but only once you've passed Panaversity's PCCD-F first. She wants a plan, not a hope.

> 🎓 **In a class?** The exam steps 34 to 36 are done at home after the last class. Studying on your own? Do them after the capstone ([semester edition](../docs/semester-edition.md)).

> ⏱️ **Exam preparation, at home after the last class.** Steps 34 to 36 deploy nothing and add nothing to Sentinel. They are graded pass or fail on the evidence in each step's `work/` folder. PCCD-F is your first exam; its two papers mirror Cisco's CCNA 200-301 v2.0 and CompTIA's SecAI+ (CY0-001), and passing a paper is your signal to book the exam it mirrors ([PCCD-F exam guide](../docs/pccd-f-exam-guide.md)). This bootcamp prepares you for these exams; it isn't endorsed by Cisco or CompTIA.

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): Cisco's official CCNA 200-301 v2.0 exam topics
- [Cisco CCNA certification](https://www.cisco.com/site/us/en/learn/training-certifications/certifications/enterprise/ccna/index.html): CCNA's format and booking
- [CompTIA SecAI+ (CY0-001)](https://www.comptia.org/en-us/certifications/secai/): CompTIA SecAI+ (CY0-001): objectives, format and booking

## Why this step matters

Exams reward people who know what is being tested and where their gaps are. Mapping each domain to your own work turns a long syllabus into a short list of things to revise, and a scorer that splits your results by domain tells you which ones. The first timed sitting is a measurement, not a test: it sets the baseline the next two steps improve.

## What you will learn

- How PCCD-F, CCNA v2.0 and SecAI+ are built: domains, weights, timing
- How to map each exam domain to evidence in your own fork
- How to score practice by domain and find your weak spots
- How to plan revision from a measured baseline

## What you will build

`work/exam-map.md`: every PCCD-F domain (and the CCNA and SecAI+ domain it mirrors) mapped to the steps and files in your fork, with thin spots marked; `tools/scorer/`, a TypeScript scorer with tests that reads your answers and the step answer keys and reports a score per paper and domain; and `work/baseline.md`, your first timed practice set's results.

## Key concepts

- **Domain weight:** the share of an exam's questions from one domain, such as CCNA domain 1's 25%
- **Paper N and Paper S:** PCCD-F's two papers: N mirrors CCNA, S mirrors SecAI+
- **Baseline:** your first measured score, the point later revision is compared with
- **Readiness gate:** the score you must reach on both mocks of a paper before sitting it

## Prerequisites

- [Step 33](../step-33-capstone-secure-another-company/README.md) finished and tagged `step-33-done`.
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

You can say, for each of the nine PCCD-F domains, which steps cover it and how strong your evidence is; the scorer's tests pass; and your baseline shows your score per domain, so step 35 has a list.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Your scorer | TypeScript with Vitest, `npm test` |
| The practice-questions skill | asks the questions one at a time, each with its shared case, and records your answers |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- No question from a real CCNA or SecAI+ exam is used, shared or asked for. Brain dumps break both vendors' rules and the bootcamp's.
- The mocks in step 36 stay closed until their timed sitting.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 34 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-34-know-the-exams/README.md first. Start step-34-know-the-exams/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which paper will you sit first, and when?** Paper N, Paper S, or both in one booking? Pick dates. The sharp question: which paper does your baseline say you'd fail today, and what does that do to your dates? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 34 in the Decisions table of step-34-know-the-exams/NOTES.md. The question is: Which paper will you sit first, and when? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Read the three exams and map them to your fork.

```text
Read docs/pccd-f-exam-guide.md and the official CCNA 200-301 v2.0 exam topics and SecAI+ objectives from their owners' sites. Create step-34-know-the-exams/work/exam-map.md: for each PCCD-F domain, the CCNA or SecAI+ domain it mirrors, its weight, the steps that cover it, and the files in my fork that show it. Mark any domain where my evidence is thin. Don't open the step 36 mocks.
```

**4.** Build a scorer for your practice answers.

```text
Create tools/scorer/ in TypeScript with Vitest. It reads a file of my answers (step and question number, my letter) and the answer sections of the step READMEs, parses each answer's PCCD-F tag (Paper N or S and the domain), and reports my score per paper and per domain, with "Bootcamp only" questions apart. An answer opens like **4. B.** and its tag looks like *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* The scorer also reads a mock's sitting: my-answers.md, with one line per question (12. B), against that mock's answers.md. It ignores any other line, such as a title, Started: and Finished:, and counts a question without a line as wrong. Write tests with a small made-up answer file of each kind, and don't open a real mock.
```

**5.** Sit a first timed practice set.

```text
Use the practice-questions skill to give me a timed set of 40 questions in 45 minutes from the step practice questions: 25 from Paper N's domains and 15 from Paper S's, in their weights, without telling me which step each came from. Half of the questions share a case, so keep the questions of a case together. Record my answers in work/baseline-answers.txt, then run my scorer on them and write work/baseline.md.
```

**6. AI-closed check.** Without AI, write the five CCNA v2.0 domains and the four SecAI+ domains with their weights from memory, then check them. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**7. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-34-know-the-exams. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**8. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-34-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `work/exam-map.md`
- `tools/scorer/` with passing tests
- `work/baseline.md` with scores per paper and domain

## Testing targets

- The scorer's tests pass.
- The baseline covers both papers in their weights.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what makes one option the best when two look right. Then ask me which domain was my weakest, and which work of mine belongs to it. Don't open the mocks. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-34.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the PCCD-F style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Three networks at the radio

> Radio Murwelle in Graz has one router, R1, and two switches, SW1 and SW2. R1 is connected to SW1. A trunk joins SW1 and SW2. The guests' Wi-Fi access point is on SW2.
>
> The foyer has listening stations and a media server, 10.8.10.20, for visitors. The transmitter's site is far away. The tables show the address plan, the trunk on Gi1/0/24, and R1's routes.
>
> ```text
> network   VLAN   subnet            gateway on R1
> foyer      10    10.8.10.0/25      10.8.10.1
> office     20    10.8.10.128/26    10.8.10.129
> guests     30    10.8.10.192/27    10.8.10.193
> trunk     allowed VLANs   allowed and active VLANs
> SW1       10,20,30        10,20
> SW2       10,20,30        10,20,30
> S*   0.0.0.0/0      [1/0]    via 203.0.113.1
> O    10.40.0.0/16   [110/20] via 10.9.0.2
> S    10.40.8.0/21   [1/0]    via 10.9.0.6
> O    10.40.12.0/24  [110/30] via 10.9.0.10
> ```
>
> **Constraints**
>
> 1. Proxy ARP is turned off on R1. All addresses in the office are typed in by hand.
> 2. Guests may use the internet and every device in the foyer. They may not reach the office.
> 3. The office may reach the foyer, and no list on R1 blocks that.

**1.** A new office PC opens websites and prints on the office printer. It can't reach the media server. Its settings are:

```text
address    10.8.10.190
mask       255.255.255.0
gateway    10.8.10.129
```

What should be changed on the PC, by the address plan? *Choose one.*

- **A.** The gateway, to 10.8.10.1
- **B.** The mask, to 255.255.255.192
- **C.** The mask, to 255.255.255.128
- **D.** The address, to 10.8.10.130

**2.** Guests on the Wi-Fi get no address from R1. The other networks work on both switches. What is the fix? *Choose one.*

- **A.** Allow VLAN 30 on SW1's trunk
- **B.** Create VLAN 30 on SW1
- **C.** Create VLAN 30 on SW2
- **D.** Allow VLAN 30 on SW2's trunk

**3.** The team wants to measure the traffic to the transmitter, 10.40.11.7. At the line to which next hop should it measure? *Choose one.*

- **A.** 10.9.0.2
- **B.** 10.9.0.10
- **C.** 10.9.0.6
- **D.** 203.0.113.1

**4.** The guests' internet works, but the media server's page doesn't open for them. This list is applied inbound on R1's guest interface:

```text
10 permit udp any eq bootpc any eq bootps
20 deny   ip any 10.8.10.0 0.0.0.255
30 permit tcp any host 10.8.10.20 eq 443
40 permit ip any any
```

Which change keeps to the station's rules? *Choose one.*

- **A.** Move line 30 to a place above line 20
- **B.** Let line 20 deny 10.8.10.128 0.0.0.127
- **C.** Apply the list outbound, not inbound
- **D.** Move line 40 to a place above lines 20 and 30

#### Single questions

**5.** A textile mill in Tetouan sends its routers' messages to one log server. The server must get every message about a changed configuration, and as few others as possible. A router shows:

```text
%LINK-3-UPDOWN: Interface GigabitEthernet0/1, changed state to down
%SYS-5-CONFIG_I: Configured from console by lina on vty0
%SEC-6-IPACCESSLOGP: list 110 denied tcp 192.0.2.8(51123) -> ...
```

Which level should the routers send to the server? *Choose one.*

- **A.** 3, errors
- **B.** 6, informational
- **C.** 4, warnings
- **D.** 5, notifications

**6.** A network operator in Nara lets a model sum up 40,000 alerts a day. Each summary must use the firm's own short style, which hasn't changed for years. Everything that a summary says is already in the alert. A prompt that only describes the style gives poor results. With 30 examples in each prompt, they are good, but the prompts are too long to pay for. The firm has 5,000 good summaries. What should it try next? *Choose one.*

- **A.** Search the old summaries for each new alert
- **B.** Fine-tune a small model on the old summaries
- **C.** Describe the style in a prompt, without examples
- **D.** Move to a larger model with a longer context

**7.** A shipping office in Nagasaki has an AI worker that confirms bookings by email, about 600 in an hour. Customers type a note into each booking. The record of one morning shows:

```text
09:00:01  user message checked by the filter: passed
09:00:02  tool read_booking returns the booking, with its note
09:00:05  tool send_mail: 80 bookings to an address from the note
```

The office wants a control that holds even if the model is fooled again. Which one fits? *Choose one.*

- **A.** A person approves each email before it leaves
- **B.** The filter also checks each note before the model
- **C.** The instructions tell the model to ignore notes
- **D.** The tool sends only to the booking's own customer

**8.** A hotel group in Agadir offers its guests an AI helper. Each guest may send 100 requests an hour. The bill has doubled. The record of one hour shows:

```text
guests          requests each    input tokens in each request
211 guests          6                   900
1 guest            38                90,000
```

Which limit should the group add? *Choose one.*

- **A.** Tokens in an hour for each guest
- **B.** A shorter answer from the model each time
- **C.** Tokens in an hour for all guests together
- **D.** Fewer requests in an hour for each guest

**9.** A university in Hiroshima gets 20,000 emails a day. About 20 of them are phishing. An AI filter can put suspicious ones in a list, and the staff can check 50 a day. A test had 20 phishing emails and 10,000 normal ones:

```text
setting    phishing found    normal emails listed
low            19 of 20          100 of 10,000
middle         17 of 20           20 of 10,000
high           12 of 20            2 of 10,000
```

Which settings let the staff check the whole list every day? *Choose one.*

- **A.** All three
- **B.** None of them
- **C.** High and middle
- **D.** Only high

**10.** A physiotherapy practice in Bregenz has these rules: the security lead approves every new AI tool, and the owner of the data approves every new kind of data in a tool. The firm's AI writing tool was approved in spring, for the public newsletter. Now Jonas wants to use it for letters to patients. Dr. Moser owns the patient data. Who must agree before Jonas starts? *Choose one.*

- **A.** The security lead
- **B.** Dr. Moser
- **C.** Both of them
- **D.** Nobody now

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** The office is a /26. With a /24 mask, the PC takes 10.8.10.20 for a neighbour and asks for it with ARP. No answer comes (constraint 1). (A) names the foyer's gateway. The office's own gateway is right, since websites open. (C) is the foyer's mask. The media server would open, but the office is a /26. The PC would then take the guests' addresses for neighbours too. (D) is right when the PC has no usable address. The office's hosts end at 10.8.10.190, so this one is fine. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Step 02, Key concepts](../step-02-address-plan-and-subnetting/README.md#key-concepts)

**2. B.** SW1 allows VLAN 30 on the trunk, but the VLAN is not active there, so it doesn't exist on SW1 yet. R1 is connected to SW1, so it never gets the guests' requests. (A) is right when 30 is missing among SW1's allowed VLANs. It is there. (C) repairs the wrong side. On SW2, VLAN 30 is already active. (D) adds what SW2 already has in both lists. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Step 03, Key concepts](../step-03-switching/README.md#key-concepts)

**3. C.** 10.40.8.0/21 covers 10.40.8.0 to 10.40.15.255, so it holds 10.40.11.7. It is the longest prefix that fits, and R1 uses that one. (A) also fits the address, but /16 is shorter than /21. (B) has the longest prefix in the table. But 10.40.12.0/24 holds only addresses that start with 10.40.12. (D) is used only when no other route fits. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [Step 05, Key concepts](../step-05-routing-between-sites/README.md#key-concepts)

**4. B.** Line 20 refuses all of 10.8.10.0/24, foyer and office. The new line refuses only the upper half, where the office is, and line 40 then lets the guests reach every device in the foyer (constraint 2). (A) opens this one page. The listening stations and all other services in the foyer would stay closed. (C) checks traffic on its way to the guests. Their own addresses lie in 10.8.10.0/24, so line 20 would also refuse every answer from the internet. (D) opens the foyer, but also the office (constraint 2). *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Step 06, Key concepts](../step-06-network-services-and-security/README.md#key-concepts)

**5. D.** The message about the configuration has level 5. A router sends the chosen level and all lower numbers, so 5 is the smallest setting that includes it. (A) sends the interface message, but not the one about the configuration. (B) includes the message too. But it also sends every blocked packet from line three, which nobody asked for. (C) sends levels 0 to 4, so the message with level 5 stays on the router. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [Step 06, Key concepts](../step-06-network-services-and-security/README.md#key-concepts)

**6. B.** A fixed style can be trained into a model, and the firm has the data for it. The prompts then no longer need the 30 examples. (A) is right when a summary needs facts that change. Here the alert holds all facts, and found examples would fill the prompt again. (C) is the cheapest first try, and right before anybody has tested it. Here it gave poor results. (D) makes room for long prompts, but the problem is that they cost too much. *PCCD-F Paper S, Domain 1 (SecAI+ 1: Basic AI concepts related to cybersecurity).* *Read:* [Google: Fine-tuning, distillation, and prompt engineering](https://developers.google.com/machine-learning/crash-course/llm/tuning)

**7. D.** The server takes the address from the booking, so the model can't choose one. That holds whatever the note says. (A) would hold as well, and is right for a few emails a day. Nobody can check 600 in an hour. (B) would lower the risk and is worth having. But a filter can miss a note, and then nothing stops the email. (C) depends on the model, which is the part that was fooled. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Step 24, Key concepts](../step-24-prompt-injection-and-too-much-power/README.md#key-concepts)

**8. A.** One guest used 3.4 million tokens with only 38 requests. The other 211 used 1.1 million together. Only a limit on each guest's tokens meets this. (B) cuts what the model writes. These 90,000 tokens are in what the guest sends. (C) caps the bill, but one guest could use it all up, and the other 211 would get no help. (D) is right against many small requests. A guest with 38 would have to be stopped far below today's 100, and each request could still be huge. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Step 26, Key concepts](../step-26-data-leaks-and-ai-in-production/README.md#key-concepts)

**9. D.** A day has twice as many normal emails as the test. High lists about 12 + 4 = 16, middle 17 + 40 = 57, and low 19 + 200 = 219. (A) looks only at the phishing found, and forgets the normal emails. (B) would be true with a limit below 16 a day. (C) takes 17 + 20 = 37 from the test. The real day brings 40 normal emails into the list, not 20. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Step 22, Key concepts](../step-22-detection-engineering/README.md#key-concepts)

**10. B.** The tool is not new, so the first rule is already met. The patient data is new in it, and Dr. Moser owns that data. (A) is right for a new tool that gets no new kind of data. (C) is right when both the tool and the data are new. Here a second yes to the same tool isn't asked for. (D) would be right for another newsletter. The approval in spring covered no patient data. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Lesson 10.2: Can this data go in, and by which route?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)

</details>

## Submission checklist

- [ ] **Map:** every PCCD-F domain mapped to steps and files, thin spots marked.
- [ ] **Scorer:** scores by paper and domain, tests pass.
- [ ] **Baseline:** a timed practice set, scored.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-34-done` and pushed to your fork.

## References

- [PCCD-F exam guide](../docs/pccd-f-exam-guide.md)
- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)
- [CompTIA SecAI+](https://www.comptia.org/en-us/certifications/secai/)

---

[← Step 33](../step-33-capstone-secure-another-company/README.md) · [Roadmap](../README.md#roadmap) · [Step 35 →](../step-35-revise-weak-domains/README.md)
