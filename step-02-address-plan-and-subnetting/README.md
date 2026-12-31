# Step 02: Address Plan and Subnetting at Exam Speed

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 02` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You design the addresses for a bank with a head office and forty branches, in IPv4 and IPv6, and keep the plan in NetBox as the single source of truth. Your agent drafts the plan and you find its mistake. Then you build speed: timed subnetting drills with AI closed, a subnet calculator in TypeScript checked against your own hand answers, and new drills your agent writes from the mistakes you made.

> 🏦 **Valmora's ask:** Valmora is opening forty branches over three years. Farah wants one address plan that never has to be redone, where a glance at an address tells her the branch and the zone, and that her auditors can read.

> 🎓 **In a class?** This step is part of **class 3 of 26** at the beginner pace, or **class 2 of 15** (with step 03) at the faster pace. Open the [class 2 workspace](../docs/classes/class-02.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 1 (Network infrastructure and connectivity); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 1's IPv4 and IPv6 addressing topics
- [NetBox documentation](https://netboxlabs.com/docs/netbox/): prefixes, VLANs and sites as the source of truth
- [TypeScript handbook](https://www.typescriptlang.org/docs/handbook/intro.html): enough TypeScript for the calculator

## Why this step matters

Every firewall rule, route summary and detection in this bootcamp depends on a good address plan. A plan that hides the zone inside the address lets one rule cover forty branches; a bad one means forty rules and one forgotten. And CCNA tests subnetting against the clock, so speed matters too. Doing the drills with AI closed is the point: an engineer who can't subnet can't check an AI that subnets for them.

## What you will learn

- How to size IPv4 subnets with variable-length masks, and summarise them
- How to plan IPv6 with a /48 per site and /64 per subnet
- How to keep a plan in NetBox so tools and people read the same truth
- How to subnet fast and accurately without a calculator

## What you will build

An address plan for HQ and 40 branches (staff, servers, ATMs, guests, voice and management in each) in IPv4 and IPv6, with route summaries; the plan loaded into NetBox; a TypeScript subnet calculator in `tools/subnet/` with tests against your own hand answers; and a log of timed drills in `NOTES.md`.

## Key concepts

- **VLSM:** variable-length subnet masks: each subnet sized to what it needs rather than all the same
- **Summarisation:** one route that covers many subnets, possible only when they are contiguous and aligned
- **Usable hosts:** addresses in a subnet minus the network and broadcast addresses: 2^(32 − prefix) − 2 in IPv4
- **Source of truth:** the one system whose data every other tool and config is generated from

## Prerequisites

- [Step 01](../step-01-how-networks-work-and-cisco-ios/README.md) finished and tagged `step-01-done`.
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

The plan fits 40 branches with room to double, each branch summarises to one IPv4 route and one IPv6 /48, every subnet has a reason for its size, and you subnet a /27 question in under 30 seconds with AI closed, ten times in a row.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| NetBox | REST API (your agent loads the plan with a script you approve), later its MCP server |
| Your calculator | TypeScript, run with `npm test` |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 02 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-02-address-plan-and-subnetting/README.md first. Start step-02-address-plan-and-subnetting/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How will you split addresses across 40 branches, and what does an address tell you at a glance?** Decide the block for branches, how big each branch's block is, where each zone sits inside it, and whether the third octet should mean the branch. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 02 in the Decisions table of step-02-address-plan-and-subnetting/NOTES.md. The question is: How will you split addresses across 40 branches, and what does an address tell you at a glance? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Have your agent draft a plan. Then find its mistake: every draft has at least one (an overlap, a wrong broadcast address, a summary that doesn't summarise).

```text
Draft an IPv4 address plan for Valmora following my design call in step-02-address-plan-and-subnetting/NOTES.md: HQ plus 40 branches, each with staff, servers, ATMs, guests, voice and management subnets, inside 10.66.0.0/16, the lab's block in SCOPE.md (so every address in the plan stays in scope). Give each subnet its network address, mask, first and last usable host and broadcast address, and give the summary route for each branch and for all branches. Write it to step-02-address-plan-and-subnetting/plan-ipv4.md. I will check it myself, so don't tell me where you think it might be wrong.
```

**4.** Check the plan with AI closed. Pick ten subnets and work each one out by hand. Write any mistake you find in `NOTES.md`.

**5.** Plan IPv6 the same way.

```text
Add an IPv6 plan inside fd66::/32, the lab's unique local block in SCOPE.md, as a stand-in for Valmora's allocation: a /48 per site, a /64 per subnet, with the zone in the subnet ID the same way as the IPv4 plan. Show me how one branch's /48 summarises its subnets, and where link-local and unique local addresses fit.
```

**6.** Load the plan into NetBox, the lab's source of truth.

```text
Start NetBox with lab/up.sh --with netbox and load my plan into it through its REST API: sites, VLANs, prefixes and their roles. Write the loader as a TypeScript script in tools/netbox-load/ and show me it before you run it. Keep the API token in lab/secrets/. Then list branch 17's prefixes from NetBox.
```

**7.** Build a subnet calculator in TypeScript, tested against answers you worked out by hand.

```text
Create tools/subnet/ as a small TypeScript project with Vitest. Write a function that takes an IPv4 address with a prefix and returns the network, broadcast, first and last host and the number of usable hosts, and one that checks whether a list of subnets can be summarised. Use my ten hand answers from NOTES.md as the test cases. If a test fails, tell me whether the code or my answer is wrong and why.
```

**8.** Drill for speed with AI closed. Your agent writes ten questions at a time and times you; after each round it writes the next round from your mistakes.

```text
Give me a timed subnetting drill: ten questions, one at a time, mixing "which subnet is this host in", "how many hosts", "what mask fits N hosts" and "what is the summary". Don't show any working. Time each answer. After ten, show my score and times, then write the next ten aimed at the kinds of question I got wrong. Log each round in NOTES.md.
```

**9. Go further (optional, not graded).** Build the subnet calculator in Go. It is the best first Go program here: small, with answers you already know.

```text
Read docs/building-in-go.md first and follow its rules. Set up go/ in my fork as one Go module, then write go/cmd/subnet: a command that takes an IPv4 address with a prefix and prints the network, broadcast, first and last host and the number of usable hosts, using Go's net/netip package. Test it against the same worked answers as tools/subnet/. Then run both programs on the same twenty inputs and show me any answer that differs. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**10. AI-closed check.** Ten subnetting questions in a row, each in under 30 seconds, no calculator and no AI. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**11. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-02-address-plan-and-subnetting. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**12. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-02-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `plan-ipv4.md` and the IPv6 plan, with your corrections to your agent's draft
- The plan in NetBox (an export in `evidence/`)
- `tools/subnet/` with passing tests
- The drill log in `NOTES.md`

## Testing targets

- Your calculator's tests pass, using your own hand answers.
- No two prefixes in NetBox overlap.
- Every branch summarises to one IPv4 route and one IPv6 /48.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Give me one branch at a time with a number of devices, and ask me for a subnet that fits. Then ask me why the plan has one source of truth. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-02.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Washing stations around Nyeri

> A coffee cooperative near Nyeri has 14 washing stations. Two more open next year, and no others are planned. Its block for them is 172.20.32.0/20, and the head office reaches all of them with this one route. The addresses from 172.20.48.0 to 172.20.63.255 are free. All other addresses that start with 172.20 belong to the roasting plant.
>
> Every station has four networks. Today they need these addresses, with the router's own included: staff 50, scales 25, cameras 12, management 5.
>
> **Constraints**
>
> 1. The scales will need twice as many addresses. The other three numbers stay as they are.
> 2. Each station gets one block of its own, always of the same size, so that one route is enough for it.
> 3. NetBox is the source of truth. A script writes each router's configuration from it every night at 02:00, and overwrites everything else.

**1.** What is the smallest block that fits a station for the coming years? *Choose one.*

- **A.** A /25
- **B.** A /26
- **C.** A /23
- **D.** A /24

**2.** The head office still wants a single route to all stations when the new ones are open. The route should cover as few other addresses as possible. Which route does it need then? *Choose one.*

- **A.** 172.20.32.0/18
- **B.** 172.20.32.0/21
- **C.** 172.20.32.0/20
- **D.** 172.20.32.0/19

**3.** An agent has drafted the block of station 5. It should last for the coming years:

```text
staff        172.20.36.0/26
scales       172.20.36.64/27
cameras      172.20.36.96/28
management   172.20.36.112/29
```

What is wrong with this draft? *Choose one.*

- **A.** The scale network is too small for its devices
- **B.** The management network lies inside the camera one
- **C.** The staff network starts at an address it can't use
- **D.** The camera network is too small for its devices

**4.** At 14:00 a new pump at station 9 disturbed the cameras, because it had been given addresses from their network. A technician moved the cameras to 172.20.41.160/28, by hand on the router. They work again, and the pump keeps its addresses. NetBox still shows 172.20.40.128/28 for the cameras. At station 9, the addresses from 172.20.40.152 up are free. What should be done today? *Choose one.*

- **A.** Save the router's configuration, as the cameras now work
- **B.** Put the router back to 172.20.40.128/28 for the cameras
- **C.** Enter 172.20.41.160/28 for the cameras in NetBox
- **D.** Enter 172.20.40.160/28 for the cameras in NetBox

#### Single questions

**5.** The museum in Guimaraes has a ticket desk with the PC 10.9.4.98, mask 255.255.255.224. It needs a printer that the PC reaches without a router. The four addresses below are not in use. Which one can the printer have? *Choose one.*

- **A.** 10.9.4.127
- **B.** 10.9.4.99
- **C.** 10.9.4.93
- **D.** 10.9.4.96

**6.** A water company in Dhulikhel joins 100 pumping stations to its two centres. Each of the 100 links runs between two routers, and needs an address at both ends only. All links must come from 10.200.0.0/24, and every router supports RFC 3021. Which prefix should a link get? *Choose one.*

- **A.** /30
- **B.** /29
- **C.** /31
- **D.** /32

**7.** An airline office in Faro uses 10.12.4.0/24 to 10.12.9.0/24, six networks without a gap. A partner firm reaches them over a private line. The partner also uses 10.12.0.0 to 10.12.3.255 and 10.12.10.0 to 10.12.15.255 for its own shops. Traffic for any other address must not enter the private line. Which routes to the office should the partner's router get? *Choose one.*

- **A.** 10.12.0.0/21 and 10.12.8.0/23
- **B.** 10.12.4.0/22 and 10.12.8.0/23
- **C.** 10.12.4.0/22 and 10.12.8.0/22
- **D.** 10.12.0.0/20, as one single route

**8.** A hotel in Funchal gets 2001:db8:7:a00::/56. It has 20 floors, and each floor needs 12 networks. The guests' devices build their own addresses, so every network must be a /64. How should the networks be numbered? *Choose one.*

- **A.** With the first five bits for the floor, and three for the network
- **B.** With the first hex digit for the floor, and the second for the network
- **C.** With two hex digits for the floor and two more for the network, as a /72
- **D.** In one row, with the next 12 numbers for each floor

**9.** A clinic in Eldoret chooses an IPv6 prefix for its laboratory machines. They talk to each other through two routers, and never to the internet. The clinic changes its provider every few years, and its machines must keep their addresses. Next year, its network will be joined with those of three other clinics. Which prefix fits? *Choose one.*

- **A.** The prefix fd00::/48, which is easy to remember
- **B.** A /48 from the provider that the clinic has now
- **C.** The prefix fe80::/64, which every machine has already
- **D.** A /48 from fd00::/8, with random digits after fd

**10.** A fish farm near Bharatpur has 58 sensors in 192.168.10.0/26. It buys 40 more. The cameras use 192.168.10.64/26, and their maker has fixed those addresses for good. No sensor may get a new address, and the farm wants as few networks as possible. 192.168.11.0/24 is free. Where should the 40 new sensors go? *Choose one.*

- **A.** Into 192.168.10.0/26, in the addresses still free there
- **B.** With the old ones, after a move to 192.168.11.0/25
- **C.** With the old ones, after a change to 192.168.10.0/25
- **D.** Into a network of their own, 192.168.11.0/26

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** When the scales need 50 addresses, the four networks need a /26, a /26, a /28 and a /29. That is 64 + 64 + 16 + 8 = 152 addresses, more than the 128 of a /25. (A) fits today's numbers: 64 + 32 + 16 + 8 = 120. The second /26 for the scales no longer fits (constraint 1). (B) has 64 addresses. The staff network alone takes them all. (C) fits as well, but a /24 with 256 addresses is already enough. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Cisco: Configure IP Addresses and Unique Subnets](https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13788-3.html)

**2. C.** There will be 16 stations, and each needs a /24. A /20 holds exactly 16 of them, from 172.20.32.0 to 172.20.47.255. So today's route is still right. (A) doesn't start at a multiple of 64, so it is no valid route. (B) holds 16 blocks of a /25. That would do if the scales needed no more addresses than today. (D) is the next size up, and right for 17 to 32 stations. Here half of it would be addresses that no station uses. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Key concepts](#key-concepts)

**3. A.** The scales will need 50 addresses (constraint 1), and a /27 has 30 usable ones. They need a /26. (B) reads the camera network as larger than it is. It ends at .111, and management starts at .112. (C) mixes up a network and a host. .0 is the right start for a network, and no device gets it. (D) counts too few. A /28 has 14 usable addresses, and the cameras need 12. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Key concepts](#key-concepts)

**4. D.** 172.20.41.160/28 lies in the block of the next station (constraint 2). At 02:00 the script writes what NetBox holds, so a free network from station 9's own block belongs there. (A) protects the change against a restart, but not against the script. It overwrites the router at 02:00 (constraint 3). (B) is the usual answer when a router and the plan differ. Here the pump still holds addresses of that network, so the fault would come back. (C) makes NetBox agree with the router, and is right when the new network is in the station's own block. Here one route is no longer enough for station 9 (constraint 2). *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [Key concepts](#key-concepts)

**5. B.** The mask is a /27, in steps of 32. The PC is in 10.9.4.96/27, where devices can use .97 to .126. (A) is the last address of the PC's network, so it is the broadcast address. (C) is a good address, but in the network before this one. The PC would need the router. (D) lies on the step itself. It is the network's own address, and no device can have it. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Cisco: Configure IP Addresses and Unique Subnets](https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13788-3.html)

**6. C.** The /24 has 256 addresses. That makes 128 blocks of two, enough for 100 links. On a link between two routers, both addresses of a /31 can be used. (A) is the classic choice, with two usable addresses. But a /24 holds only 64 of them. (B) leaves room for more devices on a link. A /24 holds only 32 of them. (D) is one single address. A link needs two. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [RFC 3021: 31-bit prefixes on point-to-point links](https://www.rfc-editor.org/rfc/rfc3021.txt)

**7. B.** The /22 covers 4 to 7, and the /23 covers 8 and 9. Together they are the six networks and nothing else. (A) also covers 0 to 3, and these are shops of the partner. (C) also covers 10 and 11, and these are shops of the partner. (D) is the shortest list, but it covers 0 to 15, with all the shops. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Key concepts](#key-concepts)

**8. D.** From /56 to /64 there are 8 bits, so 256 networks. 20 x 12 = 240 fit, but only if no number is left out. (A) has room for 32 floors. But three bits give each floor only 8 networks. (B) is easy to read, and the usual way. But one hex digit counts only 16 floors. (C) has room for everything. But devices can't build their own addresses in a /72. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [RFC 4291: IPv6 addressing architecture](https://www.rfc-editor.org/rfc/rfc4291.txt)

**9. D.** Addresses that start with fd belong to no provider, so they stay. Random digits make it very unlikely that another clinic has chosen the same. (A) stays too, but another clinic may well have the same idea. Then the networks can't be joined. (B) is right for machines that the internet has to reach. These addresses go back when the clinic changes its provider. (C) works on one link only. Here the traffic crosses two routers. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [RFC 4193: unique local IPv6 addresses](https://www.rfc-editor.org/rfc/rfc4193.txt)

**10. D.** The cameras hold the second half of the /25 for good, so the old network can't grow. A /26 has 62 usable addresses for the 40 new sensors. (A) has 62 usable addresses, so at most four are left. (B) puts all 98 into one network of 126. But the 58 old sensors would get new addresses. (C) is right when the next 64 addresses are free. Here the cameras would lie inside the new network. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Cisco: Configure IP Addresses and Unique Subnets](https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13788-3.html)

</details>

## Submission checklist

- [ ] **Plan:** IPv4 and IPv6 for HQ and 40 branches, every subnet sized with a reason.
- [ ] **Your agent's mistake:** at least one found and fixed, recorded in `NOTES.md`.
- [ ] **NetBox:** the plan loaded and exported.
- [ ] **Calculator:** tests pass against your hand answers.
- [ ] **Speed:** ten in a row under 30 seconds each, AI closed, logged.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-02-done` and pushed to your fork.

## References

- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)
- [NetBox documentation](https://netboxlabs.com/docs/netbox/)

---

[← Step 01](../step-01-how-networks-work-and-cisco-ios/README.md) · [Roadmap](../README.md#roadmap) · [Step 03 →](../step-03-switching/README.md)
