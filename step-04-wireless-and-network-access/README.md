# Step 04: Wireless and Network Access

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 04` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You control who gets onto Valmora's network at all. In the lab, staff sign in to the wired network through 802.1X against a RADIUS server, and port security limits what can plug in. For the branches' Wi-Fi, you write a reviewed design: WPA3, lightweight access points under a wireless LAN controller, one WLAN per zone, and the right AP modes and roaming. Your agent designs the Wi-Fi and you check every WLAN against the zones of step 3.

> 🏦 **Valmora's ask:** A contractor once plugged a laptop into a branch wall socket and got the staff network. Farah wants the network to ask who you are before it lets you in, and branch Wi-Fi where a guest can never reach a teller.

> 🎓 **In a class?** This step is part of **class 5 of 26** at the beginner pace, or **class 3 of 15** (with step 05) at the faster pace. Open the [class 3 workspace](../docs/classes/class-03.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 2 (Switching and network access); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

> 📶 **Wi-Fi is a reviewed design, not a lab.** Containers can't radiate, so the wireless half of this step is a written design that you check and defend. Building it hands-on in Cisco Packet Tracer is in **Go further**, optional and not graded.

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 2's wireless and network-access topics
- [FreeRADIUS documentation](https://www.freeradius.org/documentation/): the RADIUS server in the lab
- [hostapd and IEEE 802.1X (wpa_supplicant project)](https://w1.fi/hostapd/): the 802.1X authenticator on the switch port

## Why this step matters

Most break-ins start with getting onto the network. 802.1X turns a wall socket from an open door into a sign-in, and port security limits the damage of a laptop that shouldn't be there. Wi-Fi is the door without a wall: a guest WLAN that lands in the wrong VLAN undoes all of step 3's work, so every WLAN is checked against the zones.

## What you will learn

- How 802.1X works: supplicant, authenticator and authentication server, with RADIUS between them
- How port security limits MAC addresses on a port, and what each violation mode does
- How a WLC and lightweight APs work (CAPWAP), the AP modes, and how WLANs map to VLANs
- Why WPA3 (SAE) replaces WPA2's pre-shared key, and how to plan channels

## What you will build

A FreeRADIUS server in the lab with staff accounts (synthetic), 802.1X on staff access ports so only signed-in devices reach the staff VLAN and the rest are blocked or quarantined as your design call says, port security on ATM ports, and `wifi-design.md`: a branch Wi-Fi design with a WLC, lightweight APs, WLANs mapped to zones, WPA3, AP modes, channels and roaming.

## Key concepts

- **Supplicant, authenticator, authentication server:** the device asking in, the switch port or AP enforcing, and the RADIUS server deciding
- **RADIUS:** the protocol switches and APs use to ask a central server whether a user or device may connect
- **Port security:** a limit on which or how many MAC addresses a switch port accepts, with a violation mode: protect, restrict or shutdown
- **WLC and lightweight AP:** a controller that manages many APs over CAPWAP tunnels, so policy lives in one place
- **WPA3-Personal (SAE):** a Wi-Fi handshake that resists offline password guessing, unlike WPA2's pre-shared key

## Prerequisites

- [Step 03](../step-03-switching/README.md) finished and tagged `step-03-done`.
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

A staff desktop that signs in lands in the staff VLAN; one that doesn't is blocked or quarantined as you decided; a second device on an ATM port is blocked; and the Wi-Fi design passes your own zone check line by line, with a guest provably unable to reach staff systems.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| FreeRADIUS | command line inside its container, `radtest` to check users |
| hostapd and wpa_supplicant | command line on the switch and desktop containers |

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
This is step 04 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-04-wireless-and-network-access/README.md first. Start step-04-wireless-and-network-access/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What happens to a device that fails 802.1X: blocked, or a quarantine VLAN?** Blocking is simple; a quarantine VLAN lets a broken laptop reach the help desk. Decide, and say what the quarantine VLAN may reach. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 04 in the Decisions table of step-04-wireless-and-network-access/NOTES.md. The question is: What happens to a device that fails 802.1X: blocked, or a quarantine VLAN? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Start a RADIUS server with synthetic staff accounts.

```text
Use the lab's FreeRADIUS server (the radius node, cabled to hq-sw1 port 4) and put it on the management VLAN. Create five synthetic staff accounts (marked fake) with generated passwords stored in lab/secrets/. Test one with radtest and show me the Access-Accept and an Access-Reject for a wrong password.
```

**4.** Turn on 802.1X for the staff ports.

```text
Configure 802.1X on the staff access ports of the HQ switch using hostapd's wired authenticator against our RADIUS server, with the failure behaviour from my design call. Configure a staff desktop as a supplicant. Show me a desktop that signs in reaching the staff VLAN and one that doesn't landing where my design call says. Write the IOS form beside it in ios/access.txt (aaa new-model, radius server, dot1x system-auth-control, authentication port-control auto).
```

**5.** Lock the ATM ports with port security.

```text
Limit each ATM access port to one known MAC address with a violation mode that shuts the port. Then connect a second container to an ATM port and show me what happens. Explain the three violation modes (protect, restrict, shutdown) and write the IOS form in ios/access.txt (switchport port-security maximum 1, mac-address sticky, violation shutdown).
```

**6.** Have your agent design branch Wi-Fi. Then check it against your zones.

```text
Write step-04-wireless-and-network-access/wifi-design.md: Wi-Fi for a typical Valmora branch with a WLC at HQ and lightweight APs in the branch over CAPWAP. Give one WLAN per zone (staff with WPA3-Enterprise against our RADIUS, guest with WPA3-Personal and client isolation), the VLAN each WLAN maps to, the AP mode for each AP (local or FlexConnect, and one monitor-mode AP for rogue detection), 2.4 GHz channels 1, 6 and 11, 5 GHz channel plan and how roaming works. I'll check each WLAN against my step 3 zones myself.
```

**7.** Check every WLAN against the zones, with AI closed, and record what you'd change.

**8. Go further (optional, not graded).** Build the branch Wi-Fi in Cisco Packet Tracer with a WLC and two lightweight APs, and show a guest can't reach a staff host.

**9. AI-closed check.** Read the 802.1X log from a failed sign-in and say, without AI, which of the three roles refused it and why. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-04-wireless-and-network-access. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-04-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- RADIUS and 802.1X configurations in `lab/configs/`
- `ios/access.txt`
- Captures of an 802.1X sign-in (EAPOL and RADIUS)
- `wifi-design.md` with your zone check
- Port-security violation output

## Testing targets

- A signed-in staff desktop reaches the staff VLAN; an unsigned one doesn't.
- A second MAC on an ATM port shuts it.
- Every WLAN in `wifi-design.md` maps to the right zone, checked by you.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Tell me that a visitor has plugged a laptop into a meeting-room socket. Ask me what the network does, step by step. Then ask me why a shared Wi-Fi password isn't enough for staff. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-04.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Wall sockets in Temuco

> A clinic in Temuco has turned on 802.1X for all its wall sockets. The RADIUS server stands in Concepcion, behind one leased line. That line fails for some hours every winter. The clinic has no room for a server of its own.
>
> VLAN 20 is for staff. VLAN 30 holds the label printers and reaches only the label server. VLAN 90 shows a help page and nothing else. Nurses' rooms open only with a staff badge. On each desk there, an IP phone hangs on the wall socket, and one desktop is plugged into the phone. Visitors walk freely in the corridors, where sockets are too.
>
> ```text
> What a socket does today
> sign-in accepted        at once        the VLAN that RADIUS names
> sign-in rejected        at once        VLAN 90
> RADIUS server silent    after 15 s     VLAN 90
> no 802.1X answer        after 30 s     asks RADIUS about the MAC address
> ```
>
> **Constraints**
>
> 1. Nurses must be able to work in their rooms at any hour, also when the leased line is down.
> 2. A visitor's device must never get into VLAN 20. A stranger in VLAN 30 does no harm, as the label server takes no orders from there.
> 3. The label printers can't do 802.1X. RADIUS knows them by their MAC addresses.
> 4. A socket accepts no more devices than the work there needs.

**1.** A nurse calls, because the desktop shows only the help page. The switch has written:

```text
09:14:02  Gi1/0/7  802.1X answer from the desktop, user n.rojas
09:14:17  Gi1/0/7  now in VLAN 90
```

What should the help desk look at first? *Choose one.*

- **A.** The path from the switch to the RADIUS server
- **B.** The nurse's password and account on the RADIUS server
- **C.** The 802.1X settings on the nurse's desktop
- **D.** The VLAN that RADIUS names for nurses

**2.** What should a socket do when RADIUS is silent? *Choose one.*

- **A.** Give VLAN 90 at every socket, as it does today
- **B.** Give VLAN 20 at every socket until RADIUS is back
- **C.** Give VLAN 30 in the nurses' rooms, and VLAN 90 elsewhere
- **D.** Give VLAN 20 in the nurses' rooms, and VLAN 90 elsewhere

**3.** An auditor shows that a laptop can copy the MAC address of a label printer. Plugged into a corridor socket, it is accepted. What should the clinic do about this? *Choose one.*

- **A.** Leave the printers' sign-in as it is
- **B.** Give each label printer a certificate
- **C.** Pin one MAC address to each printer's socket
- **D.** Send all the devices without 802.1X to VLAN 90

**4.** How should the sockets in the nurses' rooms count sign-ins? *Choose one.*

- **A.** One voice device and one data device, each with its own sign-in
- **B.** One device only, and its sign-in opens the socket
- **C.** Any number of devices, each with its own sign-in
- **D.** Any number of devices, once the first one has signed in

#### Single questions

**5.** A cinema in Bursa has replaced a broken ticket machine for good. The new machine has the MAC address 0050.5600.0b22 and gets no network. The switch shows:

```text
Port Status                : Secure-up
Violation Mode             : Restrict
Maximum MAC Addresses      : 1
Total MAC Addresses        : 1
Sticky MAC Addresses       : 1
Last Source Address:Vlan   : 0050.5600.0b22:40
Security Violation Count   : 318
```

What should the technician do on this port? *Choose one.*

- **A.** Remove the stored sticky address
- **B.** Shut the port down and bring it up again
- **C.** Raise the maximum from one address to two
- **D.** Set the violation mode to shut the port down

**6.** A timber merchant in Valdivia has access points whose controller stands in Santiago. The line to Santiago fails twice a month. Handheld scanners must reach the printer in the yard even then. Guests may surf only through the web filter, which is in Santiago. Where should the access points put the traffic of the two WLANs? *Choose one.*

- **A.** Scanners into the local LAN, guests to the controller
- **B.** Both WLANs through a tunnel to the controller
- **C.** Guests into the local LAN, scanners to the controller
- **D.** Both WLANs into the local LAN of the yard

**7.** In a hotel in Antalya, the access points send Wi-Fi traffic straight into the hotel's switches: staff to VLAN 20, guests to VLAN 30. Staff are online. Guests join the Wi-Fi but get no IP address. A laptop on a cable in VLAN 30 gets one. The access point's port shows:

```text
interface GigabitEthernet1/0/12
 description access point, lobby
 switchport trunk native vlan 50
 switchport trunk allowed vlan 20,50
 switchport mode trunk
```

Which change brings the guests online? *Choose one.*

- **A.** Allow VLAN 30 on this trunk port
- **B.** Set up a DHCP relay for VLAN 30 on the router
- **C.** Make the port an access port in VLAN 50
- **D.** Change the native VLAN of the port to 30

**8.** A library in Hue wants to connect five new access points to one switch, with as few extra power injectors as possible. The switch can give 240 W to its devices. It reserves the full figure for each one:

```text
device          number   at the switch   at the device
IP phone        10       7.0 W           6.5 W
camera          4        15.4 W          13.0 W
access point    5 (new)  30.0 W          25.5 W
```

How many of the five can the switch power? *Choose one.*

- **A.** Three of them
- **B.** Only two of them
- **C.** Four of them
- **D.** All five

**9.** A noodle factory in Can Tho has 30 old scanners that know only WPA2 with a password. They stay for another year. The office laptops can do WPA3. Today all share one password. The owner accepts a risk for the scanners. But nobody outside the fence may record a sign-in and then test guesses at the laptops' password at home. What should the factory set up? *Choose one.*

- **A.** One WLAN for all that offers both WPA2 and WPA3, with the present password
- **B.** Two WLANs with the present password: one for WPA2, one for WPA3
- **C.** Two WLANs with two passwords: WPA2 for scanners, WPA3 for laptops
- **D.** One WLAN for all that offers only WPA3, with a new password

**10.** A ferry terminal in Izmir runs one access point that only listens. It reports an unknown transmitter:

```text
network name        Blue Cup Cafe
signal              -84 dBm, near the street side
seen                every day for 40 days
its MAC addresses   on none of our switches
our clients on it   none
our network name    not used by it
```

What should the terminal do with this report? *Choose one.*

- **A.** Have the access points push its clients off the air
- **B.** Warn the staff about a copy of the terminal's Wi-Fi
- **C.** Look for the wall socket that it is plugged into
- **D.** List it as a neighbour, and go on listening

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** The socket moved to VLAN 90 after 15 seconds. A rejected sign-in would have done that at once, so the server gave no answer. (B) is right after a rejected sign-in, and that puts the socket in VLAN 90 at once. Here it took 15 seconds. (C) is right when the desktop gives no 802.1X answer. The first line shows that it did. (D) matters only when a sign-in is accepted. Then the socket would not wait for 15 seconds. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco: Configuring IEEE 802.1x Port-Based Authentication](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/sec/b_1718_sec_9300_cg/configuring_ieee_802_1x_port_based_authentication.html)

**2. D.** Nurses need VLAN 20 while the line is down (constraint 1). Only staff can enter their rooms, so no visitor gets in there (constraint 2). (A) is the strict choice, and right where work can wait for the line. Nurses can't wait (constraint 1). (B) keeps the nurses working, but it also opens the corridor sockets to any visitor. (C) would be harmless, but the nurses' desktops would reach only the label server. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco: Configuring IEEE 802.1x Port-Based Authentication](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/sec/b_1718_sec_9300_cg/configuring_ieee_802_1x_port_based_authentication.html)

**3. A.** The laptop lands where the printers are, in VLAN 30. A stranger does no harm there (constraint 2). (B) is the strong answer for devices that can use one. These printers can't do 802.1X (constraint 3). (C) looks at the printers' sockets, but the laptop is in the corridor. A copied address would pass that test as well. (D) keeps the laptop out, but also the printers. They would no longer reach the label server. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco: Configuring IEEE 802.1x Port-Based Authentication](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/sec/b_1718_sec_9300_cg/configuring_ieee_802_1x_port_based_authentication.html)

**4. A.** The desk needs exactly a phone and a desktop, and the socket should accept no more than that (constraint 4). (B) is right for a desk with a desktop alone. Here the second device would break the rule of the port. (C) checks every device too. But it would also accept a third and a fourth, which nobody needs (constraint 4). (D) lets the desktop in on the phone's sign-in, and anything else that is plugged in later. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco: Configuring IEEE 802.1x Port-Based Authentication](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/sec/b_1718_sec_9300_cg/configuring_ieee_802_1x_port_based_authentication.html)

**5. A.** The one place is still held by the old machine's sticky address. The port is up, but it drops every frame from the new machine. (B) is right when a violation has disabled the port. The status is Secure-up, and a sticky address is still there after that. (C) would let the new machine in. But it also leaves a place for the old address, and a port for one machine needs only one. (D) changes how hard the port reacts. The new machine would still be the one it reacts to. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco: Port Security](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-18/configuration_guide/sec/b_1718_sec_9300_cg/port_security.html)

**6. A.** Scanner traffic that stays in the yard survives a failure of the line. Guest traffic has to pass the filter in Santiago. (B) keeps one policy in one place. But the scanners would lose the printer twice a month. (C) has the two the wrong way round: the scanners stop with the line, and the guests miss the filter. (D) keeps everybody online in the yard, but the guests would go around the filter. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco: FlexConnect](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/17-3/config-guide/b_wl_17_3_cg/m_vewlc_flex_connect.html)

**7. A.** The guests' frames leave the access point with the tag 30, and this trunk carries only 20 and 50. (B) is right when no device in VLAN 30 gets an address. The laptop on the cable does. (C) is the usual port for an access point that tunnels everything to its controller. Here it would cut off the staff as well. (D) moves the access point's own traffic out of VLAN 50, and VLAN 30 still isn't allowed on the trunk. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco: FlexConnect](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/17-3/config-guide/b_wl_17_3_cg/m_vewlc_flex_connect.html)

**8. A.** Phones take 70 W and cameras 61.6 W, so 108.4 W are left. Three access points need 90 W, and four would need 120 W. (B) keeps a spare that nobody asked for. A third one still fits, and the library wants few injectors. (C) counts 25.5 W for each new device. The switch has to reserve what leaves the port, 30 W. (D) forgets the four cameras. Without them, 170 W would be left. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco: Configuring Power over Ethernet](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst9300/software/release/17-11/configuration_guide/int_hw/b_1711_int_and_hw_9300_cg/configuring_poe.html)

**9. C.** A WPA2 sign-in can be recorded and guessed at later. The laptops' password is safe from that only if no WPA2 device uses it. (A) is the usual way through a change of standard. But the scanners' sign-ins would give away the password that the laptops use too. (B) looks separate, but a guess that fits the scanners' WLAN also fits the laptops'. (D) protects the laptops, but the scanners would be offline for a year. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco: WPA3 Deployment Guide](https://www.cisco.com/c/en/us/td/docs/wireless/controller/9800/technical-reference/wpa3-dg.pdf)

**10. D.** It has its own name, a weak signal from the street, and no trace on the terminal's switches. It is most likely the network of a cafe next door. (A) attacks somebody else's network. Nobody has shown that it harms the terminal, and in many countries this is against the law. (B) is right when it uses the terminal's own network name to catch staff. It doesn't. (C) is right when its addresses show up on a switch. Here nothing says that it is connected to the terminal. *PCCD-F Paper N, Domain 2 (CCNA 2: Switching and network access).* *Read:* [Cisco: Resolve Rogue Detection and Mitigation](https://www.cisco.com/c/en/us/support/docs/wireless/4400-series-wireless-lan-controllers/112045-handling-rogue-cuwn-00.html)

</details>

## Submission checklist

- [ ] **RADIUS:** synthetic staff accounts, accept and reject shown.
- [ ] **802.1X:** staff ports require sign-in; failures handled as your design call says.
- [ ] **Port security:** ATM ports limited and a violation shown.
- [ ] **Wi-Fi design:** WLC, APs, WLANs per zone, WPA3, AP modes, channels and roaming, checked against the zones.
- [ ] **AI-closed:** the failed sign-in explained from the log.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-04-done` and pushed to your fork.

## References

- [Cisco CCNA v2.0 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf)
- [FreeRADIUS documentation](https://www.freeradius.org/documentation/)

---

[← Step 03](../step-03-switching/README.md) · [Roadmap](../README.md#roadmap) · [Step 05 →](../step-05-routing-between-sites/README.md)
