# Step 06: Network Services and Security Basics

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 06` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You give Valmora the services every network quietly depends on (DHCP, DNS, NAT, time, SNMP, syslog and QoS for voice) and the basic security that guards them: access lists, device hardening and VPNs from branches to head office. Your agent plants a fault and you name the cause before it does; your agent reviews your access lists for holes, and you test each one.

> 🏦 **Valmora's ask:** Farah's auditors found branch routers sending logs nowhere, clocks ten minutes apart, and an access list that allowed "any any" at the bottom. She wants the services that make logs trustworthy, and traffic between sites encrypted.

> 🎓 **In a class?** This step is part of **class 7 of 26** at the beginner pace, or **class 4 of 15** (with step 07) at the faster pace. Open the [class 4 workspace](../docs/classes/class-04.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 4 (Network services and security); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 4's services and security topics
- [dnsmasq manual](https://thekelleys.org.uk/dnsmasq/docs/dnsmasq-man.html): DHCP and DNS in the lab
- [chrony documentation](https://chrony-project.org/documentation.html): NTP time
- [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page): access lists and NAT on the Linux routers
- [WireGuard quick start](https://www.wireguard.com/quickstart/): a modern VPN between sites
- [strongSwan documentation](https://docs.strongswan.org/docs/latest/index.html): IPsec, the VPN CCNA tests

## Why this step matters

Logs are only evidence if their clocks agree and they arrive somewhere safe. DHCP and DNS are what attackers poison first, and NAT hides a whole branch behind one address. Access lists are the first security control a network engineer writes, and the place where small mistakes (a rule in the wrong order, a missing deny) open big holes. Every later detection step depends on what you set up here.

## What you will learn

- How DHCP (with relay), DNS, NAT and PAT, NTP, SNMPv3 and syslog work, and what goes wrong with each
- How QoS marks and queues voice so calls survive a busy link
- How standard and extended access lists are read, ordered and placed
- How site-to-site VPNs work, with WireGuard in the lab and IPsec as CCNA expects

## What you will build

DHCP with relay to each branch, DNS for the bank's internal names, PAT at the internet edge, NTP from one source, SNMPv3 and syslog to the management VLAN, QoS marking voice as EF, access lists between zones with a test per rule, hardened routers (unused services off), and WireGuard tunnels from each branch to HQ, with the IPsec form written beside them.

## Key concepts

- **DORA:** Discover, Offer, Request, Acknowledge: how a DHCP client gets an address
- **DHCP relay:** a router forwarding DHCP broadcasts to a server on another subnet (`ip helper-address` in IOS)
- **PAT:** many inside addresses sharing one outside address, told apart by port numbers
- **Syslog severity:** 0 emergency to 7 debugging; a lower number is more serious
- **Implicit deny:** every access list ends with an invisible deny-everything rule
- **DSCP EF:** the Expedited Forwarding mark (46) that puts voice in the priority queue

## Prerequisites

- [Step 05](../step-05-routing-between-sites/README.md) finished and tagged `step-05-done`.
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

A branch desktop gets its address from HQ through relay, resolves internal names, reaches the internet through PAT, and has the same time as every router; every router logs to the syslog server; each access-list rule has a test that proves it; and branch-to-HQ traffic crosses an encrypted tunnel you can show in a capture.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| dnsmasq, chrony, rsyslog | command line inside their containers |
| nftables | command line on the routers, rules saved to files in `lab/configs/` |
| WireGuard | command line, `wg show` for status |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Access lists change only through a file in `lab/configs/` that you reviewed, never by a one-off command.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 06 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-06-network-services-and-security/README.md first. Start step-06-network-services-and-security/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which traffic gets priority on a branch's link to head office?** Voice? ATM transactions? The core banking app? Decide the order and what gets dropped first when the link is full. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 06 in the Decisions table of step-06-network-services-and-security/NOTES.md. The question is: Which traffic gets priority on a branch's link to head office? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Set up DHCP with relay, and DNS.

```text
Run DHCP and DNS for Valmora in one dnsmasq container at HQ: a scope per branch staff subnet from my plan, and internal names for every server. Set up DHCP relay on each branch router. Show me a branch desktop's DORA exchange in a capture, and its DNS lookup of the web server. Write the IOS form in ios/services.txt (ip dhcp pool, ip helper-address).
```

**4.** Add PAT at the internet edge, time and logging.

```text
On HQ's edge router, add PAT so internal hosts share the edge address on the lab's simulated internet segment, which is still inside the sealed lab. Point every router and server at one NTP source and every router at the syslog server with a severity level you choose and explain. Show me a translation table entry, the time offset on each router, and one log message from each router arriving. Write the IOS form in ios/services.txt (ip nat inside source list ... overload, ntp server, logging host, logging trap).
```

**5.** Turn on SNMPv3 and QoS for voice.

```text
Turn on SNMPv3 with authentication and encryption (authPriv) on the routers for the monitoring server, no v1 or v2c. Then mark voice traffic as DSCP EF and put it in a priority queue on each branch uplink, with the priorities from my design call. Show me a marked packet in a capture.
```

**6.** Write the access lists between zones, then have your agent look for holes.

```text
Write access rules between the zones from step 3 following least privilege: staff may reach the web and file servers on their ports only, ATMs may reach only the ATM controller, guests only the internet, and nothing reaches the management VLAN except the admin desktop. Put them in lab/configs/ with a comment per rule. Write the IOS form as extended ACLs in ios/acls.txt and say where each would be placed and why. Then review them as an attacker: list every hole you can find, but don't fix them.
```

**7.** Prove every rule with a test.

```text
Extend tests/zones.sh so it tests every allow and every deny rule in my access lists, one line each, and prints pass or fail. Fix only the holes I approve, one at a time, rerunning the tests after each.
```

**8.** Plant a fault for me to find, and race me.

```text
Break one network service (DHCP relay, DNS, NTP or a NAT rule) without telling me which. I'll diagnose it from symptoms and write my answer in NOTES.md before you give yours.
```

**9.** Encrypt branch-to-HQ traffic with WireGuard, and write the IPsec form CCNA expects.

```text
Build WireGuard tunnels from each branch router to HQ, with keys generated into lab/secrets/, and route branch-to-HQ traffic through them. Show me a capture on the WAN link before and after: plain packets, then only encrypted UDP. Then write in ios/vpn.txt how the same site-to-site VPN would be built with IPsec on Cisco routers (IKE phases, transform set, crypto map or tunnel interface).
```

**10. AI-closed check.** Read an access list of eight lines with AI closed and say which of five packets it permits, and why. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**11. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-06-network-services-and-security. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**12. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-06-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Service and router configurations in `lab/configs/`
- `ios/services.txt`, `ios/acls.txt`, `ios/vpn.txt`
- Captures of DORA, a marked voice packet, and the WAN before and after the tunnel
- `tests/zones.sh` with a line per rule

## Testing targets

- `tests/zones.sh`: every allow and deny rule passes.
- Every router's clock agrees within a second and its logs arrive.
- The WAN capture shows only encrypted traffic between sites.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what users would notice first if DNS, DHCP or the clock failed, one at a time. Then ask me what the last line of an access list does when nobody wrote it. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-06.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Bottles, labels and one list

> A winery in Talca has one router. VLAN 10 (10.7.10.0/24) is the office. VLAN 20 (10.7.20.0/24) holds the bottling machines. The bottling server is 10.7.30.5. A second server, 10.7.30.8, gives out IP addresses and collects the logs. The router relays DHCP requests from both VLANs to it.
>
> FROM-MACHINES filters what comes in from VLAN 20. No other list filters traffic. FOR-PAT names the addresses that may share the router's public address. For NAT, the interface of VLAN 10 is set as inside, and the internet interface as outside.
>
> The router sends log messages of severity 0 to 4. It reports a port change with %LINK-3-UPDOWN and %LINEPROTO-5-UPDOWN, and a blocked packet with %SEC-6-IPACCESSLOGP.
>
> ```text
> ip access-list extended FROM-MACHINES
>  10 permit tcp 10.7.20.0 0.0.0.255 host 10.7.30.5 eq 443
>  20 deny   ip 10.7.20.0 0.0.0.255 10.7.0.0 0.0.255.255 log
>  30 permit ip host 10.7.20.9 any
>  40 deny   ip any any log
>
> ip access-list standard FOR-PAT
>  10 permit 10.7.10.0 0.0.0.255
>  20 permit host 10.7.20.9
> ```
>
> **Constraints**
>
> 1. Machines may open connections only to the bottling server. The label machine, 10.7.20.9, may also open them to its maker on the internet.
> 2. Office staff open SSH sessions (TCP 22) to the machines. A machine never opens a session to the office.
> 3. The log server gets every message about a port change, and no severity level that this doesn't need. Blocked packets are read on the router.

**1.** A new machine in VLAN 20 is set to get its address by DHCP. It gets none. The office PCs do. Which change solves this? *Choose one.*

- **A.** Line 15: permit udp 10.7.20.0 0.0.0.255 host 10.7.30.8 eq 67
- **B.** Line 5: permit udp any eq 68 any eq 67
- **C.** Line 45: permit udp any eq 68 any eq 67
- **D.** On VLAN 20: ip helper-address 10.7.30.8

**2.** Since the list is in place, no SSH session from the office to a machine opens. Which line should be added? *Choose one.*

- **A.** Line 15: VLAN 10, any source port, to VLAN 20, port 22
- **B.** Line 15: VLAN 20, any source port, to VLAN 10, port 22
- **C.** Line 15: VLAN 20, source port 22, to VLAN 10, established
- **D.** Line 25: VLAN 20, source port 22, to VLAN 10, established

**3.** The log server gets only some of the messages that it should get. Up to which severity should the router send? *Choose one.*

- **A.** 6, informational
- **B.** 5, notifications
- **C.** 3, errors
- **D.** 7, debugging

**4.** The label machine can't reach its maker's website. The router shows:

```text
show ip access-lists FROM-MACHINES (shortened)
 30 permit ip host 10.7.20.9 any (57 matches)

show ip nat translations | include 10.7.20.9
 (no line)
```

What should the team do? *Choose one.*

- **A.** Mark VLAN 20's interface as inside for NAT
- **B.** Permit the maker's answers in FROM-MACHINES
- **C.** Move line 30 above line 20 in FROM-MACHINES
- **D.** Permit the address 10.7.20.9 in FOR-PAT

#### Single questions

**5.** A shoe maker in Gaziantep moved its mail server at 09:00 today. The DNS record was changed at the same minute. Two hours later, some customers' mail still goes to the old server, which is running. The zone shows:

```text
name                 TTL     type   value
example.com.         86400   MX     10 mail.example.com.
mail.example.com.    86400   A      203.0.113.25   (until 09:00: 198.51.100.20)
```

What should the shoe maker do? *Choose one.*

- **A.** Write 203.0.113.25 straight into the MX record
- **B.** Lower the TTL of both records to 300 seconds now
- **C.** Restart the shoe maker's own DNS server now
- **D.** Let the old server take mail until 09:00 tomorrow

**6.** A language school in Vinh turned on DHCP snooping on a classroom switch last night. This morning, no PC there gets an address. The school's one DHCP server, 0050.5600.00aa, is in the main building. The switch logs, again and again:

```text
DHCP snooping: message dropped on untrusted port
port Gi1/0/24, type DHCPOFFER, source MAC 0050.5600.00aa

Gi1/0/24    description: uplink to main building
```

What should the technician do? *Choose one.*

- **A.** Shut down Gi1/0/24 and look for the device
- **B.** Make the classroom ports trusted ports
- **C.** Make Gi1/0/24 a trusted port
- **D.** Turn DHCP snooping off for this VLAN

**7.** A water company in Antofagasta lets engineers sign in to its routers through a TACACS+ server. While that server runs, it must check and record every sign-in. Since yesterday, a new engineer has a local account on router R5. The sign-in there fails, and the log shows:

```text
R5: aaa authentication login default group tacacs+ local

11:20:04  R5       asks TACACS+ about user m.soto
11:20:04  TACACS+  answers FAIL, no such user
11:20:04  R5       access denied
```

What should the company do? *Choose one.*

- **A.** Repair the connection between R5 and the TACACS+ server
- **B.** Write "local" before "group tacacs+" on R5
- **C.** Set a new password for the local account on R5
- **D.** Create the engineer's account on the TACACS+ server

**8.** A credit union in Concepcion finds that a customer list was copied with the account c.vidal. It wants to know from which session. Three devices have a record:

```text
VPN gateway   clock UTC, right                     12:16:10  VPN session opens, c.vidal
switch        clock UTC-3, right                   09:09:30  meeting room: laptop signs in, c.vidal
file server   clock UTC-3, five minutes ahead      09:12:40  list copied, c.vidal
```

What do these records show? *Choose one.*

- **A.** The copy came before both sessions, so there is another one
- **B.** The copy came after both, so either session is possible
- **C.** The copy came after the laptop's sign-in, and before the VPN session
- **D.** The copy came after the VPN session, and before the laptop's sign-in

**9.** A hazelnut trader in Giresun links two offices across the internet. Nobody on the way may read the traffic. The routers at both ends must be OSPF neighbours over the link. OSPF sends its hellos to a multicast address. Which link fits? *Choose one.*

- **A.** A remote access VPN client on every PC
- **B.** A GRE tunnel between the routers, with a tunnel key
- **C.** An IPsec tunnel with a crypto map for the two LANs
- **D.** A GRE tunnel between routers, protected by IPsec

**10.** A taxi call centre in Hai Phong has a line of 1,800 kbit/s. Voice has a priority queue of 540 kbit/s. Each call needs 90 kbit/s. When a seventh call begins, all calls crackle, but only while the line is full. Company policy gives voice at most a third of the line. What should be changed? *Choose one.*

- **A.** Give voice packets a higher DSCP mark
- **B.** Allow at most six calls at a time
- **C.** Raise the voice queue to 630 kbit/s
- **D.** Raise the voice queue to 600 kbit/s

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** The machine has no address yet, so its request comes from 0.0.0.0 and falls to line 40. A line above that has to permit it from any source. (A) fits a machine that already has an address and renews it. The first request comes from 0.0.0.0. (C) is the right rule in the wrong place. Line 40 matches everything, so no line after it is ever read. (D) is the usual missing piece. But the router relays for both VLANs already, and the list drops the request before that. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Cisco: Configure IP Access Lists](https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html)

**2. C.** The office's packets reach the machine, but its answers come in from VLAN 20 with source port 22, and line 20 drops them. Only packets of an open session may pass (constraint 2). (A) describes the way to the machine. Such packets never come in from VLAN 20, so the line would match nothing. (B) would let machines open sessions to the office, which is forbidden. The answers use port 22 as their source. (D) comes after line 20, which has dropped the packet already. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Cisco: Configure Commonly Used IP ACLs](https://www.cisco.com/c/en/us/support/docs/ip/access-lists/26448-ACLsamples.html)

**3. B.** A port change is reported with severity 3 and severity 5. The router sends 0 to 4 today, so the second message is missing. (A) is right when the log server also collects blocked packets. They are read on the router (constraint 3). (C) sends less than today. It still covers %LINK-3-UPDOWN, but not %LINEPROTO-5-UPDOWN. (D) sends everything, with two levels that nobody needs there (constraint 3). *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [Cisco: Configuring System Message Logs](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-12/configuration_guide/sys_mgmt/b_1712_sys_mgmt_9300_cg/configuring_system_message_logs.html)

**4. A.** The filter lets the packets through, and FOR-PAT names the machine. But NAT works only on packets from an inside interface, and only VLAN 10 has one. (B) treats the list as if it saw both directions. The answers come in from the internet side, where no list filters. (C) is right when line 20 catches the packets. That line stops only traffic to 10.7.0.0/16, and line 30 is counting. (D) is the usual cause when a translation is missing. Here line 20 of FOR-PAT permits the machine already. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Cisco: Verify and Troubleshoot Basic NAT Connectivity](https://www.cisco.com/c/en/us/support/docs/ip/network-address-translation-nat/221481-8605-13.html)

**5. D.** Other DNS servers may keep the old address for 86,400 seconds, which is 24 hours. Until then, some mail will go there. (A) doesn't work, because an MX record must hold a name. And the present records are right. (B) is right some days before a move. The copies that are out there were given a day, and they keep it. (C) clears nothing that matters. The old address is stored at the customers' providers. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [RFC 1034: Domain Names, Concepts and Facilities](https://www.rfc-editor.org/rfc/rfc1034.html)

**6. C.** The offer comes from the school's own server, over the uplink. After snooping is turned on, every port is untrusted until somebody marks it. (A) is right when an unknown server answers from a classroom port. This is the known server, and the port is the way to the main building. (B) would let a student's device play DHCP server, and the offers on the uplink would still be dropped. (D) brings the addresses back, but it removes the protection. Only one port is set wrongly. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Cisco: Configuring DHCP](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-15/configuration_guide/ip/b_1715_ip_9300_cg/configuring_dhcp.html)

**7. D.** The server answered, and its answer was no. R5 asks its local list only when the server gives no answer at all. (A) is right when the request gets no answer. This one came within the same second. (B) would let the engineer in, but past the server, which must check and record every sign-in. (C) is right when the server is silent and the local sign-in still fails. Here R5 never looked at the local account. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Cisco: Configuring Authentication](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/sec_usr_aaa/configuration/xe-17/sec-usr-aaa-xe-17-book/sec-cfg-authentifcn.html)

**8. A.** In UTC-3, the copy was at 09:07:40, the laptop signed in at 09:09:30, and the VPN session opened at 09:16:10. (B) adds the five minutes instead of taking them away. The copy would then be at 09:17:40. (C) takes 09:12:40 as it stands. The file server's clock is five minutes ahead. (D) needs a VPN session before 09:07:40. In UTC-3, it opened at 09:16:10. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [RFC 3227: Guidelines for Evidence Collection and Archiving](https://www.rfc-editor.org/rfc/rfc3227.txt)

**9. D.** GRE can carry multicast such as OSPF's hellos, and IPsec encrypts the GRE packets. (A) is right for single people on the move. It makes no link between the routers. (B) carries OSPF, but everybody on the way can read it. A tunnel key only labels the tunnel. (C) encrypts the traffic between the LANs, and is enough with static routes. But it takes only the unicast traffic named in it, so the routers never become neighbours. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Cisco: GRE over IPsec](https://www.cisco.com/c/en/us/td/docs/switches/lan/c9000/lyr3-fwd/gre/gre-configuration-guide/m-gre-over-ipsec.html)

**10. B.** Seven calls need 630 kbit/s, and a third of the line is 600. The queue holds six calls (540), so the seventh must not start there. (A) helps when voice is not in the priority queue. It is there already, and the queue is too small. (C) fits seven calls exactly, but it is more than a third of the line. (D) goes up to the limit of the policy. The seventh call still lacks 30 kbit/s, and its missing packets hurt all calls. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Cisco: Troubleshooting QoS Choppy Voice Issues](https://www.cisco.com/c/en/us/support/docs/voice/voice-quality/20371-troubleshoot-qos-voice.html)

</details>

## Submission checklist

- [ ] **Services:** DHCP with relay, DNS, PAT, NTP, SNMPv3, syslog, each shown working.
- [ ] **QoS:** voice marked EF and prioritised as your design call says.
- [ ] **Access lists:** least privilege between zones, every rule tested, your agent's holes reviewed.
- [ ] **VPN:** WireGuard between sites, IPsec form written.
- [ ] **The race:** your diagnosis written before your agent's.
- [ ] **AI-closed:** the access-list reading recorded.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-06-done` and pushed to your fork.

## References

- [nftables wiki](https://wiki.nftables.org/wiki-nftables/index.php/Main_Page)
- [WireGuard quick start](https://www.wireguard.com/quickstart/)
- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)

---

[← Step 05](../step-05-routing-between-sites/README.md) · [Roadmap](../README.md#roadmap) · [Step 07 →](../step-07-the-network-as-code/README.md)
