# Step 01: How Networks Work, and Cisco IOS

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 01` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You learn the network the way an engineer does: by watching it. Your agent captures traffic in Valmora's lab and explains each packet, layer by layer, and you check every claim against the bytes. Then you set up the lab's routers from a blank state: a name, a banner, local users, saved configuration and management over SSH only, with the Cisco IOS form of every line beside it. The step ends with AI closed: you name every command to set up a blank router, and your agent only runs them.

> 🏦 **Valmora's ask:** Farah's first question to any engineer is simple: "When a customer opens our app, what actually crosses the wire?" She wants you able to answer it from a capture, not from memory, and every router managed over an encrypted line from day one.

> 🎓 **In a class?** This step is part of **class 2 of 26** at the beginner pace, or **class 1 of 15** (with step 00) at the faster pace. Open the [class 1 workspace](../docs/classes/class-01.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 1 (Network infrastructure and connectivity), CCNA 4 (Network services and security); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** About 600 FortiGate firewalls were taken in five weeks in early 2026 by an AI-assisted actor who logged in with weak credentials and pulled their configurations ([AWS Security Blog](https://aws.amazon.com/blogs/security/ai-augmented-threat-actor-accesses-fortigate-devices-at-scale/)). Every device you configure from today gets strong local users and SSH only.

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): the exam topics for domains 1 and 4, read once now
- [tshark manual](https://www.wireshark.org/docs/man-pages/tshark.html): the command-line Wireshark that your agent runs
- [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html_chunked/): how to read what a capture shows
- [FRRouting user guide](https://docs.frrouting.org/en/latest/): the router software in the lab: its `vtysh` shell looks like IOS
- [containerlab documentation](https://containerlab.dev/): how the lab's topology file starts and wires the devices
- [Cisco Packet Tracer (Networking Academy)](https://www.netacad.com/cisco-packet-tracer): optional: type the same commands in Packet Tracer

## Why this step matters

Every attack and every defence later in this bootcamp is a story told in packets. A scan is a burst of SYNs, a stolen session is a cookie in a header, a leak is a DNS query that shouldn't exist. Learners who can read a capture can check what an AI tells them about one, and that is the habit this whole bootcamp runs on. Setting up the routers by hand, with AI closed at the end, makes sure the commands are yours before your agent starts typing them for you.

## What you will learn

- The TCP/IP layers, and what Ethernet, IPv4 and IPv6, TCP and UDP, DNS and TLS each add to a packet
- How to read a capture and check an AI's explanation against it
- Router command modes, show commands, and running versus startup configuration, in FRRouting and in Cisco IOS
- How to manage a device over SSH only, with local users and no default passwords

## What you will build

Packet captures of your own lab traffic (a DNS lookup, a web request over TLS, a ping across a branch), each explained in `NOTES.md` with the layer each field belongs to; the lab's four routers set up with a hostname, a login banner, local users with strong passwords and SSH-only management, configuration saved, and the IOS form of each in `ios/basic-setup.txt`.

## Key concepts

- **Encapsulation:** each layer wraps the one above it: an HTTP request inside TCP, inside IP, inside an Ethernet frame
- **Three-way handshake:** SYN, SYN-ACK, ACK: how TCP opens a connection before any data moves
- **Running and startup configuration:** the configuration in use now, and the one loaded at the next boot; changes are lost unless saved
- **Command modes:** IOS user EXEC (`>`), privileged EXEC (`#`) and global configuration (`(config)#`); FRRouting's `vtysh` copies them
- **SSH-only management:** remote management over an encrypted channel with named users, never Telnet and never a shared password

## Prerequisites

- [Step 00](../step-00-ready-scoped-and-sworn/README.md) finished and tagged `step-00-done`.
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

You can open a capture of the lab and say, for any packet, which layer each field belongs to and why it is there, and you catch at least one thing your agent got wrong or left vague. Every router answers SSH with a named user and refuses Telnet, and its saved configuration survives a restart.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| tshark | command line inside a lab node: `tshark -w` to a file, then `tshark -r` with filters |
| FRRouting | command line: `vtysh -c` inside each router container |
| ssh | command line from the lab's admin desktop to each router |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- No default or shared passwords on any device; each password is generated and kept in `lab/secrets/`, which git ignores.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 01 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-01-how-networks-work-and-cisco-ios/README.md first. Start step-01-how-networks-work-and-cisco-ios/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What should every Valmora router's login banner say, and what must it never reveal?** A banner is the first thing an attacker reads. Decide what it warns, whether it names the bank, and what it must not leak (model, version, the admin's name). Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 01 in the Decisions table of step-01-how-networks-work-and-cisco-ios/NOTES.md. The question is: What should every Valmora router's login banner say, and what must it never reveal? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Capture three conversations in the lab and have your agent explain them.

```text
Capture traffic on the HQ router's staff-side interface for 30 seconds while a staff desktop looks up the web server's name, fetches its home page over HTTPS, and pings a branch desktop. Save it to step-01-how-networks-work-and-cisco-ios/evidence/first.pcap. Then read it with tshark and explain each conversation layer by layer: Ethernet, IP, TCP or UDP, then DNS, TLS or ICMP. For every claim, show me the field in the capture that proves it.
```

**4.** Check your agent's explanation yourself. Pick five claims and find each one in the packets. Note in `NOTES.md` anything that was wrong, vague or missing.

```text
I'm going to check your explanation. For the TCP handshake to the web server, show me only the three packets with their flags, sequence numbers and acknowledgment numbers, and nothing else. Don't explain them: I'll write the explanation myself.
```

**5.** Compare IPv4 and IPv6 in the same lab.

```text
Show me one IPv6 packet from the lab next to one IPv4 packet: the header fields of each, the link-local address the branch router uses, and why IPv6 has no broadcast. Then list what IPv6 uses instead of ARP, and capture one example of it.
```

**6.** Set up every router for management: hostname, banner, local users, SSH only, configuration saved. Your agent writes the IOS form beside each line.

```text
On each of the four routers, set the hostname, the banner from my design call, a local admin user with a generated strong password stored in lab/secrets/ (never in the chat), SSH-only access, and save the configuration. Show me the FRRouting commands and, beside them, the Cisco IOS equivalent (hostname, banner motd, username secret, ip domain-name, crypto key generate rsa modulus 2048, line vty with transport input ssh and login local, copy running-config startup-config) in ios/basic-setup.txt. Then prove Telnet is refused and SSH works.
```

**7.** Prove the configuration survives a restart.

```text
Restart the branch-1 router container. Before and after, show me its running configuration and tell me which lines changed, if any. Then show me the IOS commands that would show the same thing on a Cisco router: show running-config, show startup-config, show version, show ip interface brief.
```

**8. AI-closed check.** Your agent resets branch 3's router to a blank configuration. You name every command, in order, to give it a hostname, a banner, a local user, SSH-only access and a saved configuration; your agent runs only what you name. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-01-how-networks-work-and-cisco-ios. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-01-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `evidence/first.pcap` and your agent's explanation, with your corrections in `NOTES.md`
- Router configurations in `lab/configs/`
- `ios/basic-setup.txt` with the IOS form of every line
- Proof that Telnet is refused, SSH works, and the configuration survives a restart

## Testing targets

- Every router: SSH with a named user works, Telnet is refused, no default password exists.
- The configuration is identical before and after a restart.
- The AI-closed setup of branch 3 works first time or is fixed by you.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me to tell the story of one message from my capture, layer by layer. Then ask me what an attacker on the same network could read, and why we manage routers only over SSH. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-01.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other four stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: The router up at the leaf house

> A tea factory in Ilam has one Cisco router, GATE, in its leaf house on the hill. It links the factory to the internet. Bina, the engineer, works in the town below and reaches GATE with SSH through its internet port.
>
> The factory's power often fails for a minute, and GATE then restarts, which takes eight minutes. GATE's console port is in a locked box. Dorje, the mechanic, has the key and knows GATE well. Dorje works in the leaf house on Mondays, from 17:00 to 23:00. On other evenings nobody is there. GATE's configuration holds, among other lines:
>
> ```text
> username bina privilege 15 secret 9 $9$...
> username dorje privilege 15 secret 9 $9$...
> line con 0
>  login local
> line vty 0 4
>  password 7 ...
>  login
>  transport input telnet
> line vty 5 15
>  login local
>  transport input ssh
> ```
>
> **Constraints**
>
> 1. Remote sign-in is by SSH only, and each person uses their own name.
> 2. Every day at 13:00, Bina saves the running configuration, if all works. Nobody saves it at another time.
> 3. The factory's orders arrive by internet all night. A break may last 15 minutes at most.

**1.** On Wednesday at 11:00, Bina gives GATE's inside port a new address. It works at once. At 14:20 the power fails for a minute. How does GATE come back? *Choose one.*

- **A.** With its first setup questions on the console
- **B.** With the new address on its inside port
- **C.** With no address on its inside port
- **D.** With the old address on its inside port

**2.** The provider has given GATE a new internet address, and the old one works until Friday. Bina wants to change it with SSH on Monday at 20:00. A slip would cut Bina off. How should Bina make the change? *Choose one.*

- **A.** Save the running configuration, change, and save it again if SSH works
- **B.** Change the address, and have it put back at the console if SSH fails
- **C.** Change the address and save it at once, so that a power cut can't undo it
- **D.** Schedule a restart in 10 minutes, change, and cancel it if SSH works

**3.** A check from outside finds that GATE sometimes asks for a password without asking for a name. Which change closes this gap? *Choose one.*

- **A.** Give line con 0 a password and the command login
- **B.** Give lines vty 0 to 4 the same settings as 5 to 15
- **C.** Generate a new and longer RSA key for SSH on GATE
- **D.** Give lines vty 5 to 15 the same settings as 0 to 4

#### Case 2: Silence at the radio station

> Radio Bahari in Mombasa plays its night music from a web server at a partner, 198.51.100.7. The server offers plain HTTP only. One studio PC, 10.5.1.20, can't open it. The PC has the mask 255.255.255.0. Its router is 10.5.1.53, and its DNS server is 10.5.1.1. A second PC, 10.5.1.21, opens the same page at the same minute.
>
> All traffic to the internet goes through the router and then through a firewall. Aisha, the technician, takes this capture at the cable of the first PC:
>
> ```text
> no  time   from           to             what
> 1   0.000  10.5.1.20      10.5.1.1       DNS query, night.example.net
> 2   0.002  10.5.1.1       10.5.1.20      DNS answer, 198.51.100.7
> 3   0.003  10.5.1.20      198.51.100.7   TCP 80, SYN
> 4   1.004  10.5.1.20      198.51.100.7   TCP 80, SYN (again)
> 5   3.006  10.5.1.20      198.51.100.7   TCP 80, SYN (again)
> ```
>
> **Constraints**
>
> 1. The firewall has a list of inside addresses that may open web pages. It drops everything else, and sends nothing back.
> 2. The partner's server answers every packet that reaches it. For a closed port, it answers with RST.

**4.** Where should Aisha look first? *Choose one.*

- **A.** At the address that the DNS server gives out
- **B.** At the web service on the partner's server
- **C.** At the line that leads to the partner's server
- **D.** At the firewall's list of inside addresses

**5.** Aisha wants a filter for the next capture. It should keep packets 3 to 5, and leave out packets 1 and 2. The capture tool can only filter by one MAC address as the destination. Whose address should it be? *Choose one.*

- **A.** The one of 10.5.1.1
- **B.** The one of 10.5.1.20
- **C.** The one of 198.51.100.7
- **D.** The one of 10.5.1.53

**6.** The PC works again. A listener complains that Juma, a presenter, opened the page /private on the partner's server. What is the most that a new capture at the PC's cable could prove about such a visit? *Choose one.*

- **A.** That this PC opened night.example.net
- **B.** That this PC reached 198.51.100.7
- **C.** That Juma opened the page /private
- **D.** That this PC opened the page /private

#### Single questions

**7.** A cork factory in Santa Maria da Feira has a cutting machine on switch port 7. Files reach it very slowly. The machine's network card is fixed at 100 Mb/s, full duplex, and its maker allows no change. Port 7 is set to auto for speed and duplex. The switch shows:

```text
GigabitEthernet1/0/7 is up, line protocol is up (connected)
  Half-duplex, 100Mb/s, media type is 10/100/1000BaseTX
  0 runts, 0 giants, 0 throttles
  0 input errors, 0 CRC, 0 frame, 0 overrun, 0 ignored
  2874 output errors, 6120 collisions, 1 interface resets
  0 babbles, 2874 late collision, 0 deferred
```

What should the technician change? *Choose one.*

- **A.** Fix port 7 at 1000 Mb/s, full duplex
- **B.** Replace the cable between port 7 and the machine
- **C.** Set both ends to auto for speed and duplex
- **D.** Fix port 7 at 100 Mb/s, full duplex

**8.** A clinic in Kisumu turns on IPv6 for its PCs. They should build their own addresses, as there is no DHCPv6 server. Each PC now has only an address that starts with fe80. A capture on a PC shows, every few minutes:

```text
ICMPv6 Router Advertisement, from fe80::1 to ff02::1
  M flag: 0   O flag: 0   router lifetime: 1800
  Prefix: 2001:db8:12:5::/80
    on-link: 1   autonomous: 1   valid: 86400
```

What should be changed on the router? *Choose one.*

- **A.** The length of the prefix that it announces
- **B.** IPv6 routing, which has to be turned on first
- **C.** The M flag, so that the PCs ask for an address
- **D.** The router's own address, which starts with fe80

**9.** The fish market in Olhao wants a camera on the quay, 150 metres of cable away from its switch. The camera has a copper port and a fibre port. The only power socket on the way is in a kiosk, 70 metres from the switch. At the quay there is none. What should the market lay? *Choose one.*

- **A.** Copper of the best category in one piece to the camera
- **B.** Fibre in one piece from the switch to the camera
- **C.** Copper in one piece, with the port fixed at 100 Mb/s
- **D.** Copper to a PoE switch in the kiosk, and on to the camera

**10.** A ferry office in Lamu moves its booking site to a new address on Saturday at 06:00. The site's DNS record has a TTL of 24 hours. The office will lower it to 5 minutes before the move. From 06:10 on Saturday, no visitor should still get the old address. Which is the latest of these times at which lowering the TTL still works? *Choose one.*

- **A.** Saturday at 05:50
- **B.** Saturday at 04:30
- **C.** Friday at 05:30
- **D.** Friday at 18:00

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** At 13:00 Bina saved the running configuration, and the new address was in it (constraint 2). After a restart, a router loads its startup configuration. (A) happens to a router that has no startup configuration at all. GATE has one. (C) takes the change for a deleted line. The saved configuration has an address for this port. (D) is right for a change that nobody has saved yet. The daily save came two hours after this one. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Key concepts](#key-concepts)

**2. B.** Dorje is beside GATE on Monday evening and has the key to the console. A slip is undone within minutes, and the orders wait less than 15 minutes (constraint 3). (A) goes against constraint 2, and it doesn't help after a slip. Nothing loads the saved copy by itself. (C) goes against constraint 2, and it makes a slip permanent. Not even a restart would bring the old address back. (D) is the usual way when nobody is beside the router. Here 10 minutes and a restart of eight make a break of 18, and 15 are allowed. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Cisco IOS XE: device setup and scheduled reload](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9600/software/release/17-8/configuration_guide/sys_mgmt/b_178_sys_mgmt_9600_cg/performing_device_setup_configuration.html)

**3. B.** Lines 0 to 4 accept Telnet with one shared password, so a sign-in that lands there is asked for no name. That goes against constraint 1. (A) changes the local port. Nobody outside can reach it, and it already asks for a name. (C) helps when a key is short or has leaked. Telnet doesn't use the key at all. (D) makes all lines alike too, but it opens the good ones to Telnet and the shared password. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Cisco: Configure SSH on Routers](https://www.cisco.com/c/en/us/support/docs/security-vpn/secure-shell-ssh/4145-ssh.html)

**4. D.** Three SYNs got no answer at all, not even a RST, while the second PC gets through. That fits a silent drop for this one address (constraint 1). (A) is right when the answer is missing or wrong. Packet 2 gives the partner's true address. (B) is right when a RST comes back: the server is reached, but nothing listens on that port. Here nothing came back. (C) is right when packets get lost for everybody. The second PC uses the same line at the same minute, and it works. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [RFC 9293: TCP, connection setup and reset](https://www.rfc-editor.org/rfc/rfc9293.txt)

**5. D.** 198.51.100.7 is outside the PC's own network, so the PC sends the frame to its router, 10.5.1.53. The IP packet inside still names the web server. (A) is the destination of packet 1, which has to stay out. The DNS server is in the same network, so the frame goes straight to it. (B) is the PC's own. It is the source of packets 3 to 5, and the destination of packet 2. (C) never appears on this cable. A frame's MAC addresses are good only for one network, and the server is in another one. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [RFC 1122: requirements for hosts, local or remote destination](https://www.rfc-editor.org/rfc/rfc1122.txt)

**6. D.** The server offers plain HTTP only. The request, with the path of the page, travels inside TCP without encryption, so the capture shows it. (A) is right for a site with TLS, when the browser sends only the site's name in the clear. Here the whole request can be read. (B) is the most that is left when the names in DNS and in the request are encrypted too. Here nothing is. (C) names a person. The capture shows which PC sent the request, and not who sat in front of it. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Key concepts](#key-concepts)

**7. D.** The machine doesn't negotiate, so the switch found the speed but fell back to half duplex. One end is full and the other half. Only the switch can be changed. (A) gives the port a speed that the machine doesn't have, and the link would go down. (B) is right for a bad cable, which shows up as CRC errors. This port has none, and its late collisions fit the half duplex. (C) is the best cure for most ports. Here the machine's card can't be set to auto. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Cisco: Troubleshoot Switch Port and Interface Problems](https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6500-series-switches/12027-53.html)

**8. A.** A PC adds a 64-bit part of its own to the prefix. 80 and 64 don't make 128, so it ignores the prefix. A /64 fits. (B) is right when no such message arrives. The router is already announcing itself. (C) sends the PCs to a DHCPv6 server, and the clinic has none. (D) looks strange, but it is normal. A router always announces itself from its link-local address. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [RFC 4862: IPv6 stateless address autoconfiguration](https://www.rfc-editor.org/rfc/rfc4862.txt)

**9. D.** The two pieces are 70 and 80 metres, both under the 100 metres that copper allows. The switch in the kiosk can also send power to the camera. (A) is still limited to 100 metres. A better category doesn't make the run longer. (B) is the usual answer for more than 100 metres. But fibre carries no power, and the quay has no socket. (C) has the same limit of 100 metres as a port at 1 Gb/s. *PCCD-F Paper N, Domain 1 (CCNA 1: Network infrastructure and connectivity).* *Read:* [Cisco: switch installation, cable lengths and PoE](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst3650/hardware/installation/guide/Cat3650hig_book/HIGINSTL.html)

**10. C.** A resolver that asked just before the change may keep the record, with its old TTL, for 24 hours. After a change on Friday at 05:30, the last such copy is gone on Saturday at 05:30. (A) counts with the new TTL. But copies that were taken before still live for 24 hours. (B) would do for an old TTL of one hour. (D) is only 12 hours before the move. Some resolvers would keep the old address until Saturday evening. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [RFC 1034: domain concepts, TTL before a change](https://www.rfc-editor.org/rfc/rfc1034.txt)

</details>

## Submission checklist

- [ ] **Captures:** three conversations captured and explained, with at least one correction of your own.
- [ ] **IPv6:** one IPv6 packet explained next to an IPv4 one.
- [ ] **Routers:** hostname, banner, local users, SSH only, saved, on all four.
- [ ] **IOS:** `ios/basic-setup.txt` complete.
- [ ] **AI-closed:** branch 3 set up from blank with your commands, recorded in `NOTES.md`.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-01-done` and pushed to your fork.

## References

- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)
- [The practice network](../docs/the-practice-network.md)
- [How your agent drives each tool](../docs/how-the-agent-drives-tools.md)

---

[← Step 00](../step-00-ready-scoped-and-sworn/README.md) · [Roadmap](../README.md#roadmap) · [Step 02 →](../step-02-address-plan-and-subnetting/README.md)
