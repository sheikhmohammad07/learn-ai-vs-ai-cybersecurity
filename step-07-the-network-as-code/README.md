# Step 07: AI and the Network as Code

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 07` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

You stop changing the network by hand. Every configuration now lives in Git, is generated from NetBox through its API, is checked before it is applied, and rolls back if it fails. Your agent reads the network through the NetBox MCP server and proposes each change as a pull request in your fork, and a check proves the change before you approve it. This is how AI and network operations meet: AI proposes, checks prove, a person decides.

> 🏦 **Valmora's ask:** Farah's team made 300 changes last year by hand and can't say who made half of them. She wants every change written down, checked by a machine, approved by a person and reversible in one step.

> 🎓 **In a class?** This step is part of **class 8 of 26** at the beginner pace, or **class 4 of 15** (with step 06) at the faster pace. Open the [class 4 workspace](../docs/classes/class-04.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 5 (AI, and network operations and management); SecAI+ 3 (AI-assisted security), SecAI+ 4 (AI governance, risk and compliance). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🖧 **Milestone 1 builds the network the rest of the bootcamp attacks and defends.** You configure FRRouting and Linux in the lab, and your agent shows the Cisco IOS form of every configuration beside it in `ios/`, so you learn to read IOS as CCNA expects. Typing IOS yourself in Cisco Packet Tracer is optional exam practice ([the practice network](../docs/the-practice-network.md)).

## Learn first

- [Chapter 15: Trusting Code in the AI Era](https://agentfactory.panaversity.org/building-ai-workers/code-review/): how to trust code and configs you didn't write: review, tests and checks
- [Chapter 17: Building Connectors](https://agentfactory.panaversity.org/building-ai-workers/connectors-and-mcp/): what an MCP server is, from NetBox's to the ones you will build

**Official docs**

- [Cisco CCNA 200-301 v2.0 exam topics (PDF)](https://learningcontent.cisco.com/documents/marketing/exam-topics/200-301_CCNA_v2.0_Exam_Topics_PDF.pdf): domain 5: AI, and network operations and management
- [NetBox documentation](https://netboxlabs.com/docs/netbox/): the source of truth and its API
- [NetBox MCP server](https://github.com/netboxlabs/netbox-mcp-server): NetBox's MCP server, which your agent uses to read the network
- [Batfish documentation](https://batfish.readthedocs.io/en/latest/): checks a configuration change before it touches the network

## Why this step matters

An AI that can change a network can break it faster than any person. The answer isn't to keep AI away; it is to put it behind the same discipline good network teams already use: a source of truth, changes as code, an automatic check and a human approval. Batfish is the check: it answers questions like "can a guest still reach the ATM controller after this change?" before anything is applied. This step is CCNA's domain 5, and it is also the pattern Sentinel follows later.

## What you will learn

- How a source of truth, configs as code and a pre-change check fit together
- How REST APIs, JSON and an MCP server let tools and AI read the network
- How to prove a change safe before applying it, and roll it back after
- Where AI helps in network operations, and why a person still approves

## What you will build

A `network/` folder that generates each router's configuration from NetBox with a TypeScript script, a Batfish check that answers your zone and reachability questions for every proposed change, an apply script that rolls back on a failed health check, and the NetBox MCP server connected so your agent can read the network. One real change (adding branch 4) goes through the whole path as a pull request in your fork.

## Key concepts

- **Source of truth:** NetBox: the record every configuration is generated from
- **Configuration as code:** configurations generated from data and kept in Git, so every change has a diff, an author and a history
- **Pre-change verification:** a model of the network (Batfish) answers reachability questions about a change before it is applied
- **Controller-based networking:** a central controller pushes policy to devices through APIs; the control plane is separated from the data plane
- **Intent:** what the network should do ("guests never reach ATMs"), written so a machine can check it

## Prerequisites

- [Step 06](../step-06-network-services-and-security/README.md) finished and tagged `step-06-done`.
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

Adding branch 4 is a pull request in your fork: data in NetBox, generated configs, a Batfish report showing every zone rule still holds, your approval, an apply that checks health and would roll back. A change that breaks a zone rule is caught by the check, not by a user.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| NetBox | REST API from your TypeScript scripts, and its MCP server for your agent to read |
| Batfish | the lab's ready-made `lab/tools/batfish/ask.sh`, called from your TypeScript checks, on the IOS form of each config |
| Git and GitHub Desktop | you commit and open the pull request in your own fork |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Every network change from now on goes through `network/` and its check; a hand change to a router is treated as a fault.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 07 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-07-the-network-as-code/README.md first. Start step-07-the-network-as-code/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which questions must the check answer before any change is applied?** Write your network's intents as yes-or-no questions ("Can a guest reach 10.x.x.x on any port?"). Decide which ones block a change outright and which only warn. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 07 in the Decisions table of step-07-the-network-as-code/NOTES.md. The question is: Which questions must the check answer before any change is applied? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Generate every router's configuration from NetBox.

```text
Create network/ as a small TypeScript project. Write a generator that reads sites, prefixes, VLANs and interfaces from NetBox's REST API and writes each router's FRRouting configuration to network/generated/frr/ and its Cisco IOS form to network/generated/ios/. Compare the output with the hand-written configs in lab/configs/ and show me every difference. Keep the NetBox token in lab/secrets/.
```

**4.** Write your intents as checks, and run Batfish against today's network.

```text
Turn my design-call questions in NOTES.md into Batfish checks in network/checks/: reachability between zones, no route leaks, no ACL line that is never matched. Start Batfish with lab/up.sh --with batfish, have each check call lab/tools/batfish/ask.sh on network/generated/ios/, and show me the report. Every check should pass on today's network; if one fails, show me why before we change anything.
```

**5.** Connect the NetBox MCP server so your agent can read the network.

```text
Connect NetBox's MCP server to yourself with read-only access, using the token from lab/secrets/ without printing it or writing it into a committed file. If you are Claude Code, put the server in this project's .mcp.json. If you are OpenCode, put it in my own settings file, ~/.config/opencode/opencode.json, under mcp.servers, and save a copy of the entry without the token as evidence/netbox-mcp.json in this step's folder. Tell me if I need to restart you. Then, using only its tools, answer: which prefixes does branch 2 have, and which VLAN is the ATM zone at HQ? Tell me which MCP tool you called for each answer.
```

**6.** Add branch 4 as a change: data, configs, check, then your approval.

```text
Propose adding branch 4 following my address plan: add it to NetBox, regenerate the configs, run the checks, and add the router to lab/valmora.clab.yml. Put everything on a new branch in my fork, called network/branch-4, and write a pull-request description with the Batfish report. Don't apply anything to the lab and don't commit: I'll review the diff and commit in GitHub Desktop.
```

**7.** Apply it with a health check and automatic rollback.

```text
Write network/apply.ts: it applies the generated configs to the lab routers one at a time, checks OSPF neighbours and a ping after each, and restores the previous config if a check fails. Apply branch 4 and show me the result. Then make a deliberately broken change, apply it, and show me the rollback.
```

**8.** Let your agent propose a bad change, and see the check stop it.

```text
Propose a change that sounds reasonable but opens the guest VLAN to the file server (for example "let guests print"). Run the checks on it and show me which check fails and why. Don't apply it.
```

**9. Go further (optional, not graded).** Build the config generator in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/netgen: it reads the same NetBox data as my generator in network/ and writes each router's FRRouting configuration with Go's text/template to go/out/, never to network/generated/. Compare its output with the TypeScript version file by file: the goal is no difference. It only writes files; applying a change still goes through the checks and network/apply.ts. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**10. AI-closed check.** Read a Batfish report with AI closed and say which intent failed, which line of the change caused it, and how you'd fix it. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**11. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-07-the-network-as-code. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**12. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-07-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `network/` with the generator, checks and apply script
- The branch-4 pull request in your fork, with its Batfish report
- The read-only NetBox server's settings, with no token in them: `.mcp.json` (Claude Code) or `evidence/netbox-mcp.json` (OpenCode)
- The rollback output

## Testing targets

- The generator's output matches the working configs.
- Every intent check passes on the current network, and the guest-printing change fails.
- A broken change rolls back automatically.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me what I check before a change reaches the network, and what no check can tell me. Then ask me what I let the AI do here, and where I decide. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-07.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the CCNA style, tagged with the PCCD-F paper and domain they practise. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other four stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Twelve depots, one record

> A bus company in Konya has twelve depots, each with one router. A central record holds all networks and settings. Every night at 02:00, a script builds the twelve configurations from the record and loads them, one depot after the other. A depot that fails its health check gets its old version back, and the run stops.
>
> An AI agent may read the record and propose changes to it. In all depots, staff use 10.30.0.0/17 and guests use 10.30.128.0/17. The ticket servers are in 10.9.1.0/24. The first buses need the network at 05:00.
>
> **Constraints**
>
> 1. The nightly run always covers all twelve depots, and it replaces whatever is on the routers.
> 2. In an emergency, the engineer on call may change a router by hand. A change to the record needs the yes of the duty lead, who can be reached day and night.
> 3. Guests never reach the ticket servers.
> 4. All depots exchange data with each other from 05:00.

**1.** At 22:40, the engineer on call repairs the router of depot 7 by hand. Buses run again. What else has to happen? *Choose one.*

- **A.** Save the router's running configuration as its startup configuration
- **B.** Get the duty lead's yes tonight, and put the change in the record
- **C.** Write a ticket, so that the day team adds the change to the record
- **D.** Ask the agent to note the change for the next weekly review

**2.** Staff need the ticket printer service on 10.9.1.20, TCP port 9100. The agent proposes line 15, and the check says no:

```text
  10 permit tcp host 10.30.4.9 host 10.9.1.10 eq 443
+ 15 permit tcp 10.30.0.0 0.0.255.255 host 10.9.1.20 eq 9100
  20 deny   ip any 10.9.1.0 0.0.0.255
  30 permit ip any any

FAIL  guests never reach 10.9.1.0/24
```

What should be done with the proposal? *Choose one.*

- **A.** Give line 15 the wildcard 0.0.63.255
- **B.** Give line 15 the wildcard 0.0.127.255
- **C.** Move line 15 to a place below line 20
- **D.** Let the check accept port 9100 for guests

**3.** Version 58 changes the settings of the tunnels between depots. A depot on 58 can't reach a depot on 57. At 02:30, the engineer reads:

```text
02:00  depots 1 to 4   version 58 loaded, health check passed
02:16  depot 5         version 58 loaded, health check failed
02:18  depot 5         version 57 is back
02:18  run stopped     depots 6 to 12 still on 57
```

Nobody knows yet why depot 5 failed. What is the best plan for the morning? *Choose one.*

- **A.** Put depots 1 to 4 back on version 57
- **B.** Load version 58 on depot 5 once more, then go on with 6 to 12
- **C.** Leave all the depots as they are until the cause is found
- **D.** Load version 58 on depots 6 to 12, and leave depot 5 out

#### Case 2: Two assistants for the ferries

> A ferry operator in Rach Gia has twelve switches and two AI assistants for its network team. One model runs on a server of the company. The other is an outside service, which the security lead has approved. Neither can change a switch.
>
> The ticket gates on the pier work only on Saturdays and Sundays. All port counters are set to zero every Monday at 06:00.
>
> **Constraints**
>
> 1. Passwords, keys and customers' names stay inside the company. Switch names, port names and private addresses may go to the outside service.
> 2. The company's own model can take 300 lines of text at a time. The outside service has no such limit in daily work.
> 3. An assistant's advice is a proposal. The person on shift compares it with what the devices show.

**4.** A link has failed again and again since midnight. The log has 2,400 lines, with switch names, port names, times and private addresses. The first failure is at line 40. The team wants help to find a pattern from the first failure to the last. What should it send? *Choose one.*

- **A.** The whole log in one piece, to the company's own model
- **B.** The whole log, to the outside service
- **C.** The last 300 lines, to the company's own model
- **D.** The whole log and all configurations, to the outside service

**5.** On a Thursday, the team gives an assistant the port counters of all switches. The prompt says: "List the ports that nobody uses, so that we can shut them. One port per line." The answer names 41 ports, and three of them belong to the ticket gates. How should the team change its request? *Choose one.*

- **A.** Ask for a short reason behind each port
- **B.** Ask it to act as a careful network engineer
- **C.** Ask for a table with switch, port and speed
- **D.** Send the counters as they stand on a Sunday evening

**6.** On a Monday, an assistant writes: "Port Gi1/0/7 has 1,096 CRC errors. Replace the cable today." The person on shift finds two readings of this port:

```text
Sunday 22:00   1204 CRC errors   full duplex, 1 Gbit/s at both ends
Monday 16:00   1096 CRC errors   full duplex, 1 Gbit/s at both ends
```

What should the person do? *Choose one.*

- **A.** Set speed and duplex by hand at both ends
- **B.** Leave the cable, as the errors are getting fewer
- **C.** Change the network card at the other end
- **D.** Replace the cable today, as the assistant says

#### Single questions

**7.** A hospital group in Kayseri lets an AI agent draft network changes. Selin asked it for a new route at one clinic. The route also carries the clinic's X-ray images. All automatic checks pass, and the clinic needs it by Friday. Today is Tuesday. Selin is the duty lead. The network owner is away until Monday and has named Baris in writing as deputy.

```text
what the change touches       who approves (never the author)
labels, comments              any member of the team
routing at one site           the duty lead
a path for patient data       the network owner, or a deputy named in writing
```

Whose approval does this change need? *Choose one.*

- **A.** That of any colleague of Selin's in the team
- **B.** The network owner's own, on Monday
- **C.** Baris's, as deputy of the network owner
- **D.** Selin's, as duty lead for this one site

**8.** An observatory in Vicuna watches its routers from a server in the valley. The server asks each router for its values every five minutes. A link was down for 40 seconds last night, and nobody saw it. The radio path to the server loses single packets now and then. Every such failure must reach the server. The routers have memory to spare. What fits best? *Choose one.*

- **A.** Faster polling
- **B.** SNMP informs
- **C.** Syslog over UDP
- **D.** SNMP traps

**9.** A rice mill in Long Xuyen uses an Ansible playbook to set VLANs, the time server and the log server on four switches. It is the second run this month. The result is:

```text
PLAY RECAP ***********************************
sw1  : ok=5  changed=1  unreachable=0  failed=0
sw2  : ok=5  changed=0  unreachable=0  failed=0
sw3  : ok=0  changed=0  unreachable=1  failed=0
sw4  : ok=3  changed=1  unreachable=0  failed=1
```

On which switches is there still work to do? *Choose one.*

- **A.** sw2 and sw3
- **B.** Only sw4
- **C.** sw2, sw3 and sw4
- **D.** sw3 and sw4

**10.** A bakery chain in Valparaiso has 60 shops, each with an internet line, one router and one switch. It has no data centre and no servers. Shop staff can only plug in a cable. A replaced device should fetch its settings by itself, and two engineers want one view of all shops. No rule forbids keeping settings with a provider. Which way of management fits? *Choose one.*

- **A.** Playbooks from an engineer's laptop
- **B.** SSH to each device, with a saved copy
- **C.** A management service in the cloud
- **D.** A controller on the chain's own premises

### Answers

<details>
<summary>Show the answers</summary>

**1. B.** At 02:00, the script loads what the record says (constraint 1). Without the change in the record, the fault is back before the first bus. (A) protects the change from a restart of the router. The nightly run replaces it all the same. (C) is good practice when the next run is days away. Here the run comes before the day team. (D) keeps a trace for later, but the record would still hold the old setting tonight. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [Key concepts](#key-concepts)

**2. B.** With 0.0.255.255, the line covers all of 10.30.0.0/16, and guests too. 0.0.127.255 ends at 10.30.127.255, which covers all staff and no guest. (A) ends at 10.30.63.255. The check would pass, but staff in the upper half of 10.30.0.0/17 could not print. (C) makes the check pass, but line 20 then stops the staff as well. (D) changes the rule to fit the mistake. Guests may not reach any ticket server (constraint 3). *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [Cisco: Configure IP Access Lists](https://www.cisco.com/c/en/us/support/docs/security/ios-firewall/23602-confaccesslists.html)

**3. A.** At 05:00, all depots must reach each other (constraint 4). Only one version everywhere does that, and 57 is known to work in all twelve. (B) repeats a step that has failed for an unknown reason. If it fails again, the same split is there and less time is left. (C) is the calm choice when old and new versions work together. Here depots 1 to 4 would be cut off from the other eight. (D) leaves depot 5 alone on version 57, out of reach for the other eleven. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [What good looks like](#what-good-looks-like)

**4. B.** The log holds nothing that must stay inside (constraint 1). The pattern runs over all 2,400 lines, and only the outside service can take them at once. (A) is eight times what this model can take (constraint 2). (C) keeps everything in the house. But the log may go out, and these lines leave out the first failure. (D) gives more context, but configurations hold passwords and keys, which must stay inside. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [The AI Agent Factory: Can this data go in?](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/can-this-data-go-in/)

**5. D.** On a Thursday, the counters go back only to Monday, and the gates were closed since then. On Sunday evening, they show almost a full week with the weekend. (A) helps a person to check the list. But the reason would be "no traffic", and in this data that is true. (B) can change the tone and the depth of an answer. It adds no traffic that the data doesn't show. (C) is a matter of form. The list would hold the same three gates. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [The AI Agent Factory: Claims, evidence, assumptions](https://agentfactory.panaversity.org/how-ai-works/critical-thinking/claims-evidence-assumptions/)

**6. D.** The counter went back to zero on Monday at 06:00. So all 1,096 errors of the second reading are new, made in ten hours. The two ends agree on speed and duplex, so the cable is the first suspect. (A) is right when the two ends don't agree. They show the same speed and duplex. (B) compares the two numbers as if they covered the same time. The first one took almost a week, and the second one ten hours. (C) is a later step, when a new cable has not helped. A cable is cheaper and quicker to change. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [Cisco: Troubleshoot Switch Port and Interface Problems](https://www.cisco.com/c/en/us/support/docs/switches/catalyst-6500-series-switches/12027-53.html)

**7. C.** X-ray images are patient data, so the last line of the table counts. The owner is away and has named Baris in writing. (A) is enough for labels and comments. The author is out of the question here, but the change is more than a label. (B) is allowed too, but it comes after Friday. The table gives a deputy the same right. (D) fits a route at one site that carries no patient data. And Selin asked for the change, so somebody else must approve it. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [The AI Agent Factory: Decide what it may do](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/envelope-brief-permissions/)

**8. B.** The router sends an inform by itself, and sends it again until the server confirms it. So one lost packet doesn't hide a failure. (A) finds more failures, and sees the state only at the moment of each poll. A short failure can still fall between two polls. (C) sends each message once too, without a confirmation. (D) come at once too, but nobody confirms them. If the radio path loses one, it is gone. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [Cisco: Configuring SNMP Support](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/snmp/configuration/xe-17-x/snmp-xe-17-book/nm-snmp-cfg-snmp-support.html)

**9. D.** Ansible never reached sw3. On sw4, one task failed, and the tasks after it did not run. (A) takes changed=0 for a problem. On sw2, all five tasks found the settings already right. And sw4 is missing. (B) looks only for the word "failed". On sw3 nothing failed, because nothing was tried. (C) has the right two, but adds sw2, where nothing was left to change. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [Ansible: Error handling in playbooks](https://docs.ansible.com/projects/ansible/latest/playbook_guide/playbooks_error_handling.html)

**10. C.** The devices reach the service over the shop's internet line and get their settings there. The chain needs no server of its own. (A) repeat a change well on devices that they can reach. A new device in a shop can't be reached before it has settings. (B) is enough for a few devices that rarely change. With 120, there is no common view, and a new device has no settings yet. (D) gives one view as well, and keeps the settings in the house. But the chain has nowhere to run it. *PCCD-F Paper N, Domain 5 (CCNA 5: AI, and network operations and management).* *Read:* [Cisco Meraki: Meraki Cloud Architecture](https://documentation.meraki.com/Platform_Management/Dashboard_Administration/Design_and_Configure/Architectures_and_Best_Practices/Cisco_Meraki_Best_Practice_Design/Meraki_Cloud_Architecture)

</details>

## Submission checklist

- [ ] **Source of truth:** configs generated from NetBox.
- [ ] **Intents:** your design-call questions as Batfish checks.
- [ ] **MCP:** your agent answered from NetBox's MCP server, tools named.
- [ ] **Branch 4:** added through a pull request in your fork with its check report.
- [ ] **Rollback:** a broken change rolled back.
- [ ] **AI-closed:** the Batfish report read and explained.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-07-done` and pushed to your fork.

## References

- [NetBox MCP server](https://github.com/netboxlabs/netbox-mcp-server)
- [Batfish documentation](https://batfish.readthedocs.io/en/latest/)

---

[← Step 06](../step-06-network-services-and-security/README.md) · [Roadmap](../README.md#roadmap) · [Step 08 →](../step-08-troubleshoot-the-whole-network/README.md)
