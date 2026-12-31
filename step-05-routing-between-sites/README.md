# Step 05: Routing Between Sites

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 05` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You join head office and the branches into one network. You start with static routes so you see exactly what a routing table is, then move to OSPF, which learns the routes itself. You add gateway redundancy so a branch survives losing a router, and a backup path that takes over when a link drops. Your agent proposes the design; you break a link and watch the network heal.

> 🏦 **Valmora's ask:** When a branch's link to head office went down last year, its tellers sat idle for four hours. Farah wants every branch to find another path on its own, in seconds, and to know why each packet goes the way it does.

> 🎓 **In a class?** This step is part of **class 6 of 26** at the beginner pace, or **class 3 of 15** (with step 04) at the faster pace. Open the [class 3 workspace](../docs/classes/class-03.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 3 (IP routing); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 3's routing topics
- [FRRouting user guide](https://docs.frrouting.org/en/latest/): FRRouting's routing table and `show` commands
- [FRRouting: OSPFv2](https://docs.frrouting.org/en/latest/ospfd.html): OSPF in FRRouting
- [FRRouting: VRRP](https://docs.frrouting.org/en/latest/vrrp.html): gateway redundancy with VRRP

## Why this step matters

Routing is where the network's shape becomes behaviour. Attackers who understand a routing table know where traffic will go and where it might be diverted; defenders who understand it know which path an alert's packets took. The skills are exactly CCNA's: reading a table, knowing which route wins and why, and making a network that heals itself.

## What you will learn

- How a router picks a route: longest prefix match, then administrative distance, then metric
- How OSPF forms neighbours, elects a DR, and floods link states in one area
- How a floating static route gives a backup path
- How a first-hop redundancy protocol (VRRP, and Cisco's HSRP) keeps a gateway alive

## What you will build

Static routes between HQ and one branch, then single-area OSPF across HQ and all three branches with summarised branch blocks, a floating static backup route, VRRP on HQ's staff gateway, and a failover test that measures how many pings are lost when a link or router fails.

## Key concepts

- **Longest prefix match:** the most specific route that matches the destination always wins, whatever its source
- **Administrative distance:** how much a router trusts a route's source: connected 0, static 1, eBGP 20, OSPF 110, RIP 120
- **OSPF adjacency:** two routers agree on area, subnet, hello and dead timers and MTU, then exchange link states
- **Floating static route:** a static route given a higher administrative distance so it is used only when the dynamic route disappears
- **First-hop redundancy:** two routers share one virtual gateway address so hosts keep working if one fails (VRRP, HSRP, GLBP)

## Prerequisites

- [Step 04](../step-04-wireless-and-network-access/README.md) finished and tagged `step-04-done`.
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

Every branch reaches every other site through OSPF; HQ sees each branch as one summary; you can explain any line of any routing table; and pulling the HQ-to-branch-1 link or stopping HQ's main staff router loses only a few seconds of pings.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| FRRouting | command line: `vtysh -c 'show ip route'`, `show ip ospf neighbor` inside each router |
| ping and tshark | command line inside lab hosts, output to files |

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
This is step 05 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-05-routing-between-sites/README.md first. Start step-05-routing-between-sites/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which links should OSPF prefer, and what is the backup path for each branch?** Decide costs so traffic takes the path you want, and name each branch's backup. The sharp question: if two paths have equal cost, what will OSPF do, and do you want that? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 05 in the Decisions table of step-05-routing-between-sites/NOTES.md. The question is: Which links should OSPF prefer, and what is the backup path for each branch? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Route by hand first, so you know what OSPF will automate.

```text
Remove dynamic routing from HQ and branch 1, then add static routes so a branch-1 desktop can reach an HQ server and back. Show me both routing tables and explain each line: the prefix, the next hop, the administrative distance and metric in brackets. Write the IOS form beside it in ios/routing.txt (ip route).
```

**4.** Turn on OSPF in one area across all four routers.

```text
Replace the static routes with single-area OSPF across HQ and the three branches, with router IDs, passive interfaces on host-facing ports and the link costs from my design call. Show me the neighbours on each router, the DR and BDR on any shared segment and why each was elected, and HQ's routing table. Write the IOS form in ios/routing.txt (router ospf, router-id, network ... area 0 or ip ospf area, passive-interface).
```

**5.** Break an adjacency on purpose and have your agent find it. Then race it on the next one.

```text
Change the hello timer on branch 2's uplink so its OSPF neighbour drops, without telling me which setting you changed. Then I'll race you: we both diagnose it from show commands and I write my answer in NOTES.md before you give yours.
```

**6.** Add a floating static backup route.

```text
Add a floating static route on branch 1 to HQ over the backup path from my design call, with an administrative distance higher than OSPF's 110. Show me that it isn't in the routing table while OSPF is up. Then take down branch 1's OSPF link and show me the floating route appear, and how many pings a continuous ping lost.
```

**7.** Make HQ's staff gateway redundant.

```text
Add a second HQ router for the staff VLAN and run VRRP so both share one virtual gateway address, with the first as master. Run a continuous ping from a staff desktop to a branch, stop the master router, and show me the backup take over and how many pings were lost. Explain how HSRP, Cisco's version, differs, and write its IOS form in ios/routing.txt (standby ip, standby priority, standby preempt).
```

**8. AI-closed check.** Your agent shows you three routing tables with one wrong route planted. With AI closed, find it and say which route a packet to a given address will take, and why. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-05-routing-between-sites. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-05-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Router configurations in `lab/configs/`
- `ios/routing.txt`
- Routing tables before and after each failure
- Failover ping counts for a link and a router

## Testing targets

- Every site reaches every other site.
- HQ sees each branch as one summary route.
- A link failure and a router failure each lose only a few seconds of pings.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Give me one destination at a time and ask me which route the router chooses, and why. Then ask me what happens in the first seconds after a link fails. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-05.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other four stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Cranes, cameras and a radio

> A port company in San Antonio has its office at the gate and a warehouse on the far pier. All warehouse networks are inside 10.50.16.0/20. The rest of 10.50.0.0/16 is at the head office in Santiago.
>
> The office router has four links: a fibre to Santiago, a radio and a satellite link to the warehouse, and an internet line. OSPF runs over the fibre and the radio. The satellite link has only static routes. Satellite traffic is paid by the megabyte.
>
> ```text
> Office router, show ip route (shortened)
> C   10.41.0.0/24              the office's own LAN
> O   10.50.0.0/16    [110/30]  via 10.40.0.2    fibre
> O   10.50.16.0/20   [110/45]  via 10.40.0.6    radio
> S   10.50.20.0/24   [1/0]     via 10.40.0.10   satellite
> S*  0.0.0.0/0       [1/0]     via 10.40.0.14   internet
> ```
>
> **Constraints**
>
> 1. The cranes, in 10.50.20.0/24, are always reached over the satellite link.
> 2. All other warehouse traffic uses the radio. It may use the satellite link only while the radio is down.
> 3. Santiago has no link of its own to the warehouse.

**1.** Many packets from the office to the camera server, 10.50.24.9, get lost on the way. Which link should the engineer test first? *Choose one.*

- **A.** The radio link
- **B.** The fibre link
- **C.** The internet line
- **D.** The satellite link

**2.** The team adds one static route on the office router, so that it is ready for a failure of the radio. Which one? *Choose one.*

- **A.** 10.50.16.0/20 via 10.40.0.10, distance 100
- **B.** 0.0.0.0/0 via 10.40.0.10, distance 200
- **C.** 10.50.16.0/20 via 10.40.0.10, distance 200
- **D.** 10.50.0.0/16 via 10.40.0.10, distance 200

**3.** For a test, the first rule changes for the new cranes, 10.50.20.8 to 10.50.20.15. The office should reach them over the radio. Nothing changes for the other cranes. The way back is set already. Which route should be added on the office router? *Choose one.*

- **A.** 10.50.20.0/28 via 10.40.0.10
- **B.** 10.50.20.8/29 via 10.40.0.6
- **C.** 10.50.20.0/28 via 10.40.0.6
- **D.** 10.50.20.8/29 via 10.40.0.10

#### Case 2: Two routers, one sewing floor

> A shirt factory in Nam Dinh has two routers on its sewing floor. They share one gateway address with HSRP, and each has its own line to the head office. R1's line is fast. R2's line is slow. A router whose own line is down can't reach the head office.
>
> The machines and PCs get their settings from DHCP, with the shared address as their gateway. A few old devices were set up by hand.
>
> ```text
> HSRP group 10        R1                      R2
> own address          10.6.10.1/24            10.6.10.2/24
> shared address       10.6.10.3               10.6.10.3
> priority             110                     100
> preempt              yes, at once            no
> if its line fails    priority minus 20       no change
> ```
>
> **Constraints**
>
> 1. The floor uses R1's line whenever R1 and that line work. Nobody has to do anything for this.
> 2. After a restart, R1 needs three minutes to learn its routes.
> 3. The machines stop when the head office is out of reach for more than one minute.

**4.** One night, a digger cuts R1's line. Both routers are running, but the floor can't reach the head office. Which change prevents this next time? *Choose one.*

- **A.** Let R1 lose more points of priority when its line fails
- **B.** Let both routers send their hellos more often
- **C.** Let R2 take over when its priority is the higher one
- **D.** Give R1 a normal priority that is lower than R2's

**5.** Later, R1 is without power for an hour, and R2 does the work. At 08:00, R1 starts again. The machines stop at 08:01. At 08:03, all is well. What should change? *Choose one.*

- **A.** R2 gets a higher priority than R1
- **B.** R2 waits longer before it counts R1 as dead
- **C.** R1 no longer takes the role back from a working R2
- **D.** R1 waits four minutes, then takes the role

**6.** During that hour without R1, the PCs worked, but the time clock at the door lost the head office. When R1 came back, the clock worked again. Its settings, made by hand, are:

```text
address   10.6.10.40
mask      255.255.255.0
gateway   10.6.10.1
```

What should be changed on the clock? *Choose one.*

- **A.** The gateway, to 10.6.10.3
- **B.** Nothing, as R1 is back
- **C.** The mask, to 255.255.255.128
- **D.** The gateway, to 10.6.10.2

#### Single questions

**7.** A bus company in Samsun has five OSPF routers on one Ethernet network. R4 has all the routes that it should have. A new colleague wants to repair the last neighbour in this list:

```text
R4# show ip ospf neighbor
Neighbor ID   Pri   State           Dead Time
10.0.0.9      1     FULL/DR         00:00:34
10.0.0.1      1     FULL/BDR        00:00:38
10.0.0.7      1     2WAY/DROTHER    00:00:31
10.0.0.20     1     2WAY/DROTHER    00:00:36
```

What should be done about 10.0.0.20? *Choose one.*

- **A.** Set the same hello timer on both routers
- **B.** Set the same MTU on both routers
- **C.** Raise the OSPF priority of 10.0.0.20
- **D.** Leave the neighbour as it is

**8.** A fruit cooperative in Chillan runs OSPF between four routers. Traffic from R1 to R4 can go two ways. All of it should use the fibre. The mobile line is paid by use, and should take over by itself if the fibre fails.

```text
way 1    R1 to R2   cost 10   mobile line
         R2 to R4   cost 40   cable
way 2    R1 to R3   cost 20   fibre
         R3 to R4   cost 30   fibre
```

Which change does this? *Choose one.*

- **A.** R1 to R3: cost 25
- **B.** R1 to R2: passive port
- **C.** R1 to R2: cost 5
- **D.** R1 to R2: cost 15

**9.** A radio station in Da Lat has 2001:db8:30::/48. OSPF leads the whole block to the new building. One static route leads part of it to the old studio. The studio has only the /64 networks 2001:db8:30:8:: to 2001:db8:30:b::. The networks 2001:db8:30:c:: to 2001:db8:30:f:: have moved to the new building, and now nobody can reach them there. The static route is 2001:db8:30:8::/61. Which prefix should it have? *Choose one.*

- **A.** 2001:db8:30::/60
- **B.** 2001:db8:30:8::/64
- **C.** 2001:db8:30:8::/62
- **D.** 2001:db8:30:8::/63

**10.** A cement firm in Kars has a quarry with its own router. The head office sends 10.8.0.0/21 to it. The quarry's default route points to the head office, which is also its way to the internet. The quarry uses 10.8.1.0/24 to 10.8.6.0/24. A scan from the head office for 10.8.7.5 fills the link, and traceroute shows:

```text
1   10.99.0.2   quarry
2   10.99.0.1   head office
3   10.99.0.2   quarry
4   10.99.0.1   head office
```

What should the firm change? *Choose one.*

- **A.** At the quarry: add 10.8.0.0/21 to Null0
- **B.** At the head office: send only 10.8.0.0/22 to the quarry
- **C.** At the head office: add 10.8.7.0/24 via the quarry
- **D.** At the quarry: remove the default route

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** 10.50.16.0/20 covers 10.50.16.0 to 10.50.31.255, so 10.50.24.9 is in it. It is the longest prefix that matches. (B) compares the metrics, 30 and 45. That counts only between routes to the same prefix, and /20 is longer than /16. (C) is the way for addresses that match no other line. This one matches two. (D) is where 10.50.20.0/24 points. That prefix holds only addresses that begin with 10.50.20. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [Cisco: Configure Route Selection for Routers](https://www.cisco.com/c/en/us/support/docs/ip/enhanced-interior-gateway-routing-protocol-eigrp/8651-21.html)

**2. C.** With distance 200, it waits behind the OSPF route to the same prefix (110). When the radio fails, that route goes and the static one takes its place. (A) beats OSPF's 110 at once, so the satellite link would carry everything on normal days too (constraint 2). (B) is never reached for these addresses, because the /16 over the fibre still matches them. (D) stays behind the /16 that comes over the fibre, which is still up. Packets would go to Santiago and end there (constraint 3). *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [Key concepts](#key-concepts)

**3. B.** A /29 holds eight addresses, here .8 to .15, and it is longer than the cranes' /24. The radio's next hop is 10.40.0.6. (A) takes too many addresses, and sends them where the /24 sends them already. (C) holds 10.50.20.0 to 10.50.20.15. It would also move the cranes below .8 to the radio. (D) has the right addresses, but 10.40.0.10 is the satellite link. The new cranes use that already, through the /24. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [Cisco: Configure Route Selection for Routers](https://www.cisco.com/c/en/us/support/docs/ip/enhanced-interior-gateway-routing-protocol-eigrp/8651-21.html)

**4. C.** R1 fell from 110 to 90, below R2's 100. But R2's preempt is set to no, so it does not take the role from a router that is still running. (A) is right when R1 stays above R2. It fell to 90 already, which is low enough. (B) helps R2 to notice a dead router sooner. R1 was alive and kept sending hellos. (D) puts R2 in front from the start, and the floor would use the slow line on normal days (constraint 1). *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [Cisco: Configuring HSRP](https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ntw-servs/b-network-services/m_fhp-hsrp-0.html)

**5. D.** R1 took the role at once, but it knew no routes for three minutes (constraint 2). After a wait of four minutes, it can do the job from its first second. (A) ends the same trouble, but then the slow line is used every day. (B) is about the moment when R1 fails. This stop came when R1 returned. (C) would also keep the machines running this morning. But the floor would stay on the slow line until somebody acts (constraint 1). *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [Cisco: Configuring HSRP](https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ntw-servs/b-network-services/m_fhp-hsrp-0.html)

**6. A.** 10.6.10.1 is R1's own address, and it disappears with R1. The shared address, 10.6.10.3, moves to the router that is active. (B) leaves the clock tied to one router. It would be lost again at the next failure. (C) is right when the mask is wrong for the network. The routers use a /24, and the clock has the same. (D) is R2's own address. The clock would use the slow line, and would fail when R2 is off. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [Cisco: Configuring HSRP](https://www.cisco.com/c/en/us/td/docs/routers/ios/config/17-x/ntw-servs/b-network-services/m_fhp-hsrp-0.html)

**7. D.** R4 and 10.0.0.20 are neither DR nor BDR. Two such routers stop at 2WAY and learn the routes through the DR, so this is normal. (A) is right when a neighbour is missing from the list. With different timers, 10.0.0.20 would not appear at all. (B) is right for neighbours that hang in EXSTART or EXCHANGE. 2WAY comes before that point. (C) could make it the DR one day, after a new election. No route would be better for it. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [Cisco: Troubleshoot OSPF Neighbor Problems](https://www.cisco.com/c/en/us/support/docs/ip/open-shortest-path-first-ospf/13699-29.html)

**8. D.** Both ways cost 50 today, so OSPF uses both. With 15 + 40 = 55, only the fibre is used, and the mobile line stays ready. (A) makes the fibre way dearer, 55 against 50, and all traffic moves to the mobile line. (B) keeps traffic off the mobile line, but also when the fibre fails. (C) makes way 1 the cheaper one, 45 against 50. A lower cost attracts traffic. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [FRRouting: OSPFv2](https://docs.frrouting.org/en/latest/ospfd.html)

**9. C.** A /62 holds four /64 networks: 8, 9, a and b. The networks c to f then follow the /48 to the new building. (A) goes the wrong way. A /60 holds sixteen networks, 0 to f, and so still takes c to f to the studio. (B) holds only network 8. The studio would lose three of its four networks. (D) holds only 8 and 9. The studio would lose a and b. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [Cisco: Configure Route Selection for Routers](https://www.cisco.com/c/en/us/support/docs/ip/enhanced-interior-gateway-routing-protocol-eigrp/8651-21.html)

**10. A.** The quarry has no network for 10.8.7.5, so its default route sends the packet back. A route to Null0 drops such packets, and the longer /24 routes still win for the networks in use. (B) covers only 10.8.0.0 to 10.8.3.255, so the quarry would lose 10.8.4.0/24 to 10.8.6.0/24. (C) sends the packet where it goes already. The quarry would still return it. (D) ends the loop too, but the quarry would lose the internet. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [RFC 4632: Classless Inter-domain Routing (CIDR)](https://www.rfc-editor.org/rfc/rfc4632.html)

</details>

## Submission checklist

- [ ] **Static first:** routing tables explained line by line.
- [ ] **OSPF:** four routers in one area, passive host ports, costs from your design call.
- [ ] **The race:** your diagnosis written before your agent's.
- [ ] **Backup:** a floating static route shown taking over.
- [ ] **Gateway:** VRRP failover with ping loss measured.
- [ ] **AI-closed:** the planted wrong route found.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-05-done` and pushed to your fork.

## References

- [FRRouting OSPFv2](https://docs.frrouting.org/en/latest/ospfd.html)
- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)

---

[← Step 04](../step-04-wireless-and-network-access/README.md) · [Roadmap](../README.md#roadmap) · [Step 06 →](../step-06-network-services-and-security/README.md)
