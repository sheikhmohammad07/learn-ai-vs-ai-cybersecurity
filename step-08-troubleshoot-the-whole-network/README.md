# Step 08: Troubleshoot the Whole Network

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 08` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Milestone 1 ends the way CCNA and real jobs do: with a broken network and a clock. Your agent plants faults across switching, routing, services and security; you find and fix them with a written, layer-by-layer method and AI closed, naming every command while your agent only runs it. Then you compare your diagnosis with your agent's, and you defend the milestone.

> 🏦 **Valmora's ask:** Before Farah trusts the network to the security work, she wants proof that you can fix it at 2 a.m. without help: five faults, one hour, and an explanation of each that her team could follow.

> 🎓 **In a class?** This step is part of **class 9 of 26** at the beginner pace, or **class 5 of 15** at the faster pace. Open the [class 5 workspace](../docs/classes/class-05.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. After this step, submit milestone 1. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 1 (Network infrastructure and connectivity), CCNA 2 (Switching and network access), CCNA 3 (IP routing), CCNA 4 (Network services and security), CCNA 5 (AI, and network operations and management); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

> ⚡ **Fast track.** If you already hold CCNA, you can test out of steps 1 to 7: set up the lab from their checklists (your agent may do it with you), then pass this step's timed lab and defence. You save about 55 to 70 hours ([fast track](../docs/fast-track.md)).

## Learn first

- [Chapter 11: When the Worker Goes Wrong](https://agentfactory.panaversity.org/managing-ai-workers/when-the-worker-goes-wrong/): how to work through something that has gone wrong, calmly and in order

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): all five domains: this step is the whole exam in one lab
- [FRRouting user guide](https://docs.frrouting.org/en/latest/): the show commands you'll name
- [tshark manual](https://www.wireshark.org/docs/man-pages/tshark.html): packets, when show commands aren't enough

## Why this step matters

Anyone can configure a network with a good guide and an AI. Troubleshooting is what employers pay for, and what CCNA tests hardest, because it needs the whole model in your head at once. Doing it with AI closed is the proof that the first seven steps made you an engineer, not a supervisor of one. It is also the base of every security step to come: an alert is a symptom, and finding its cause is troubleshooting.

## What you will learn

- A written troubleshooting method: bottom-up, top-down, divide and conquer, and follow the path
- How to choose the next command from a symptom instead of trying everything
- How to explain a fault and its fix so someone else can follow
- How your diagnosis compares with an AI's, and where each was faster

## What you will build

`troubleshooting-method.md`: your own method in one page; a timed lab of five planted faults (one per CCNA domain) found and fixed with AI closed, with each command you named and why; a comparison of your diagnoses with your agent's; and your milestone 1 defence.

## Key concepts

- **Bottom-up:** start at the physical layer and work up; good when the symptom is "nothing works"
- **Divide and conquer:** start in the middle (can I ping the gateway?) and go up or down from the result
- **Follow the path:** trace a packet hop by hop from source to destination
- **Symptom, cause, fix, proof:** the four parts of a good fault report

## Prerequisites

- [Step 07](../step-07-the-network-as-code/README.md) finished and tagged `step-07-done`.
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

Five faults found and fixed inside an hour, with AI closed: for each one, the symptom, the commands you named in order and why, the cause, the fix and the proof it works. Your comparison with your agent's diagnosis is honest about where it was faster and where it was wrong.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| FRRouting, Linux networking, tshark | command line; in the timed lab, your agent runs only the exact commands you name |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- In the timed lab, your agent doesn't suggest, hint or explain until you have written your answer.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 08 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-08-troubleshoot-the-whole-network/README.md first. Start step-08-troubleshoot-the-whole-network/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What is your troubleshooting method, and when do you switch from one approach to another?** Write your own one-page method before the lab: where you start for "nothing works", for "one site is slow" and for "one user can't reach one server". Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 08 in the Decisions table of step-08-troubleshoot-the-whole-network/NOTES.md. The question is: What is your troubleshooting method, and when do you switch from one approach to another? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Write your method, then ask your agent to attack it.

```text
Read my troubleshooting-method.md. Don't rewrite it. Tell me three faults it would be slow to find, and why, so I can improve it myself.
```

**4.** Practise one fault per domain with your agent as coach.

```text
Plant one fault from CCNA domain 1 (for example a wrong mask or an MTU mismatch). Coach me: after each command I name, ask me what I expect to see before you run it, then run it. Don't tell me the answer. Do the same for one fault from each of domains 2 to 5.
```

**5.** Run the timed lab: five faults, one hour, AI closed.

```text
Start the timed lab. Plant five faults, one from each CCNA domain, and record what you planted in a sealed file, step-08-troubleshoot-the-whole-network/evidence/planted.md, that you don't show me. Then run only the exact commands I name, show me their output, and say nothing else until I say "done" or the hour ends. Record each command I named and the time.
```

**6.** Compare your diagnosis with your agent's.

```text
Now open evidence/planted.md. For each fault, compare what I found with what you planted. Then diagnose the same five faults yourself from scratch on a fresh copy of the lab, and show me your commands. Tell me where you were faster than me, and where I was right and you weren't.
```

**7. AI-closed check.** The timed lab is the AI-closed check: five faults, one hour, you name every command. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**8. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-08-troubleshoot-the-whole-network. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**9. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-08-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `troubleshooting-method.md`
- The timed lab log: each fault's symptom, your commands, cause, fix and proof
- `evidence/planted.md` and the comparison with your agent
- Your defence video link in `NOTES.md`

## Testing targets

- All five faults fixed and proven inside the hour (or the overrun recorded honestly).
- The lab's full checks pass after your fixes: `tests/zones.sh`, OSPF neighbours, services and the VPN.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Pick one fault from the drill and ask me for the symptom, the cause, the fix and the proof. Then ask me where I lost time, and what I would look at first next time. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-08.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: The library opens at nine

> A public library in Torun has one branch. The branch router reaches the main library over a fast line, where it learns its routes by OSPF. A slow radio line stands by, with a static route.
>
> In the main library, the catalogue is at 10.20.0.80 and the DNS server at 10.20.0.53. At the branch, the readers' laptops use VLAN 20 with 10.20.8.0/24, and the staff use VLAN 30. The branch has two switches, SW-A and SW-B, joined by one trunk. The router hangs on SW-A.
>
> Last night, a contractor worked at the branch until midnight. The exhibit shows the state this morning. The library is open from 09:00 to 19:00.
>
> ```text
> Router, routes to the main library
>   O   10.20.0.0/16 [110/20] via 10.99.1.1, 09:12:40, GigabitEthernet0/0
>   S   10.20.0.0/24 [200/0] via 10.99.2.1
> Router, access list for what comes in from the readers
>   10 permit tcp 10.20.8.0 0.0.0.63 host 10.20.0.80 eq 443
>   20 permit udp 10.20.8.0 0.0.0.63 host 10.20.0.53 eq 53
>   30 deny   ip any 10.20.0.0 0.0.255.255
>   40 permit ip any any
> Trunk between the switches       on SW-A   on SW-B
>   VLANs allowed on the trunk     20,30     20,30
>   VLANs allowed and also active  20,30     20
> ```
>
> **Constraints**
>
> 1. If the fast line fails, the radio line must take over by itself.
> 2. In the main library, readers may reach the catalogue and DNS, and nothing else.
> 3. While the library is open, only a change that brings back a lost service is allowed, and it needs a technician's yes.

**1.** Since this morning, the catalogue opens at the branch, but very slowly. Both lines are up. Which change repairs this? *Choose one.*

- **A.** Give the routes from OSPF a distance of 90
- **B.** Write the static route for 10.20.0.0/16
- **C.** Give the static route a distance of 250
- **D.** Take the static route out of the router

**2.** The laptop 10.20.8.23 opens the catalogue. The laptop 10.20.8.91 doesn't, but it can ping an address on the internet. Which change to the access list serves all the readers? *Choose one.*

- **A.** In lines 10 and 20, use the wildcard 0.0.0.127
- **B.** Move line 40 up, so that it stands before line 30
- **C.** In lines 10 and 20, use the wildcard 0.0.0.255
- **D.** After line 40, add two permits for the other laptops

**3.** The staff computers on SW-B have no network. On SW-A they work, and so do the readers on both switches. What is the repair? *Choose one.*

- **A.** Make VLAN 30 the native VLAN on both
- **B.** Turn the staff ports of SW-B into trunks
- **C.** Allow VLAN 30 on SW-B's trunk port
- **D.** Create VLAN 30 on the switch SW-B

**4.** A week later, all of this is repaired. At 10:30, the network agent compares the devices with the network record, and offers to set these three back to what the record says:

```text
no.  device         now               in the record     note
1    SW-A port 3    no description    "info screen"     screen works
2    router syslog  10.20.0.51        10.20.0.50        server moved to .51 last night,
                                                        new messages arrive there
3    SW-A port 12   VLAN 20           VLAN 30           loans desk, no staff
                                                        network since 09:00
```

What should the technician approve now? *Choose one.*

- **A.** Nothing before 19:00
- **B.** Only number 3
- **C.** All three, one by one
- **D.** Numbers 1 and 3

#### Single questions

**5.** A cold store in Tema copies its stock files to a server. Pings are fine, but the copies crawl. The two ends of the cable show:

```text
switch  Gi1/0/7   Full-duplex, 100Mb/s  (set by hand)
                  4102 CRC, 812 runts, 0 late collisions
server  eth0      Half-duplex, 100Mb/s  (auto)
                  0 CRC, 0 runts, 913 late collisions
```

What should be done first? *Choose one.*

- **A.** Move the server to an unused switch port
- **B.** Replace the cable between the switch and the server
- **C.** Set the server to half-duplex by hand
- **D.** Set the switch port to auto, like the server

**6.** A glove factory in Ipoh needs a range for 300 new scanners, which must reach a server at head office. Head office can't be changed this month. The plan says:

```text
offices               10.44.16.0/22
printers and servers  10.44.20.0/23
route to the factory, set at head office:  10.44.16.0/21
```

Which range should the scanners get? *Choose one.*

- **A.** 10.44.18.0/23
- **B.** 10.44.23.0/24
- **C.** 10.44.22.0/23
- **D.** 10.44.24.0/23

**7.** A ferry office in Gdynia reaches its server through a tunnel that nobody can change. Staff can sign in there, but each download of a passenger list hangs. Pings that may not be split show:

```text
data in the ping   1373 bytes or more   no answer
data in the ping   1372 bytes or less   answer

sizes of the headers, in bytes
  ICMP 8    IPv4 20    TCP 20
```

The office router can limit how much data one TCP segment carries. Which is the highest limit that lets the lists through? *Choose one.*

- **A.** 1380 bytes
- **B.** 1400 bytes
- **C.** 1360 bytes
- **D.** 1372 bytes

**8.** A shipping agent in Takoradi has opened a second floor, 172.16.5.0/24. From there, pings to the server 10.8.1.10 at head office fail. A capture beside the server shows each request coming in and each reply going out. Head office's router shows:

```text
S*   0.0.0.0/0 [1/0] via 198.51.100.1       (internet)
S    172.16.4.0/24 [1/0] via 192.0.2.2      (branch, first floor)
C    10.8.1.0/24 is directly connected, GigabitEthernet0/1
```

What is missing? *Choose one.*

- **A.** At head office, a route to 172.16.5.0/24 by 192.0.2.2
- **B.** On the server, a rule that lets pings from outside in
- **C.** At head office, a default route by 192.0.2.2 instead
- **D.** At the branch, a route to 10.8.1.0/24 by head office

**9.** A hotel in Kota Kinabalu has 240 Wi-Fi addresses for guests, with a lease of 8 days. In the holidays, about 110 new devices come every day and stay for one night. Since the third day, new guests get no address. Nothing can be bought or rebuilt before the holidays end. Tonight, the team clears all old leases. What else is needed, so that the problem doesn't come back in the holidays? *Choose one.*

- **A.** Cut the lease to four days
- **B.** Clear all leases again every Sunday
- **C.** Cut the lease to one day
- **D.** Double the addresses to 480

**10.** At a print shop in Penang (UTC+8), router r1 lost its OSPF neighbour behind switch sw1. An AI agent read the logs and reports: "The switch port failed first. Replace its cable." The logs say:

```text
sw1  (local time)  02:06:20  Gi1/0/1 down
sw1  (local time)  02:06:50  Gi1/0/1 up
r1   (UTC)         18:04:01  OSPF neighbour 10.0.0.2 down, dead timer expired
push (UTC)         18:03:25  r1: OSPF hello 10 to 5, dead 40 to 15
```

The neighbour is still down. What should the engineer try first? *Choose one.*

- **A.** Restart OSPF on router r1
- **B.** Set the dead timer on r1 to 60
- **C.** Undo the push to router r1
- **D.** Replace the cable at sw1

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** The static /24 is the longer match for 10.20.0.80, so the radio line carries the traffic. With the same /16 as OSPF, it loses on distance (200 against 110) and still stands by (constraint 1). (A) makes OSPF more trusted, but only against another route to the same /16. The /24 still wins. (C) is right when both routes have the same prefix and the static one has the lower distance. Distance is never compared between a /24 and a /16. (D) brings the speed back, but then nothing takes over when the fast line fails (constraint 1). *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [Step 05, Key concepts](../step-05-routing-between-sites/README.md#key-concepts)

**2. C.** The wildcard 0.0.0.63 covers .0 to .63 only, so .91 falls through to line 30. The readers have a /24, and its wildcard is 0.0.0.255. (A) helps this laptop, and every address up to .127. The readers' network goes on to .254. (B) would open the catalogue too, but with it every other server of the main library (constraint 2). (D) names the right addresses in the wrong place. Line 30 has already dropped these packets. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Configure IP Access Lists](https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html)

**3. D.** SW-B allows VLAN 30 on the trunk, but the VLAN isn't active there, because the switch doesn't have it. Only VLAN 20 goes through. (A) changes only how frames of VLAN 30 are tagged. SW-B would still have no VLAN 30 to put them in. (B) is for a port that must carry several VLANs. A staff computer needs one, and it has to exist on the switch. (C) is right when 30 is missing from the list of allowed VLANs. It stands there on both sides. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Configure 802.1Q Trunking Between Catalyst Switches](https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6000-series-switches/10599-88.html)

**4. B.** The loans desk has lost its service, so number 3 is allowed at once (constraint 3). Number 1 can wait until the library is closed, and in number 2 the record is out of date. (A) is right when nothing is broken. Here the loans desk would stay without its network for the whole day. (C) trusts the record in every line. Number 2 would send the messages to an address that the server has left. (D) adds a change that brings back no service. The screen works without its description (constraint 3). *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [Step 07, Key concepts](../step-07-the-network-as-code/README.md#key-concepts)

**5. D.** The server negotiates, gets no answer from the fixed port, and falls back to half-duplex. Late collisions on one end and CRC errors on the other fit a duplex mismatch. (A) helps when the port itself is broken. This port does what it was told to do. (B) is right for CRC errors when both ends run the same duplex. Here the two ends don't agree. (C) writes down what the server already does. The other end would still be full-duplex. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Configure and Verify Ethernet 10/100/1000Mb Half/Full Duplex Auto-Negotiation](https://www.cisco.com/c/en/us/support/docs/lan-switching/ethernet/10561-3.html)

**6. C.** The /21 covers 10.44.16.0 to 10.44.23.255. Offices take 16 to 19, printers and servers 20 and 21, so 22 and 23 are free, with 510 usable addresses. (A) lies inside the offices' /22, which runs from 16 to 19. (B) is free and inside the /21, but it holds only 254 hosts. (D) is free and large enough. But it lies just outside the /21, so head office has no way back to it. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Step 02, Key concepts](../step-02-address-plan-and-subnetting/README.md#key-concepts)

**7. C.** The largest ping that gets through is a packet of 1372 + 8 + 20 = 1400 bytes. A TCP segment travels with 20 + 20 bytes of headers, so 1360 are left for data. (A) takes only one header of 20 bytes away. The packet needs both, IPv4 and TCP. (B) is the size of the whole packet that fits, with its headers. With 1400 bytes of data, the packet would have 1440. (D) takes the ping's data as the limit. But a TCP header is 12 bytes longer than an ICMP header, so the packet would have 1412 bytes. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [RFC 6691: TCP Options and Maximum Segment Size (MSS)](https://www.rfc-editor.org/rfc/rfc6691.html)

**8. A.** The reply to 172.16.5.x matches only the default route, so it leaves towards the internet. The second floor needs its own way back. (B) is right when the server stays silent. It answers each request. (C) would bring the replies back, and send all of head office's internet traffic to the branch. (D) is right when no request reaches head office. The capture shows them coming in. *PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).* *Read:* [Step 05, Key concepts](../step-05-routing-between-sites/README.md#key-concepts)

**9. C.** An address stays taken until its lease ends, so 8 days need 8 x 110 = 880 addresses. With one day, guests of today and yesterday hold about 220, and 240 are enough. (A) still needs about 4 x 110 = 440 addresses. (B) works when the addresses last for a week. Here 240 are gone on the third day after each clearing. (D) helps when each guest stays for a few days. With 8-day leases, even 480 are gone in the fifth day. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [RFC 2131: Dynamic Host Configuration Protocol](https://www.rfc-editor.org/rfc/rfc2131.html)

**10. C.** In UTC, the port went down at 18:06:20, two minutes after the neighbour. The push came 36 seconds before the loss, and it changed timers that both routers must share. (A) starts the search for the neighbour again with the same timers, which still don't match. (B) changes one timer to a third value. Before the push, the two routers agreed on 10 and 40. (D) follows the agent, which compared 02:06 with 18:04 as if both clocks were the same. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [Step 05, Key concepts](../step-05-routing-between-sites/README.md#key-concepts)

</details>

## Submission checklist

- [ ] **Method:** your one-page troubleshooting method, improved after your agent's critique.
- [ ] **Timed lab:** five faults, AI closed, every command you named recorded with its reason.
- [ ] **Comparison:** your diagnosis against your agent's, honestly.
- [ ] **Milestone 1:** the lab passes every check from steps 1 to 7.
- [ ] **Defence:** a recorded project defence (up to five minutes) linked from `NOTES.md` ([SUBMITTING.md, section 10](../SUBMITTING.md#10-defend-your-project)), and the milestone's AI-closed check recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-08-done` and pushed to your fork.

## References

- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)
- [SUBMITTING.md, section 10: defend your project](../SUBMITTING.md#10-defend-your-project)

---

[← Step 07](../step-07-the-network-as-code/README.md) · [Roadmap](../README.md#roadmap) · [Step 09 →](../step-09-typescript-zod-and-your-first-worker/README.md)
