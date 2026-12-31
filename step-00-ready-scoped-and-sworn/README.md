# Step 00: Ready, Scoped and Sworn

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts this step by itself and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Before you touch a single tool, you set up the three things every ethical hacker works inside: a promise, a fence and a safe place to practise. You check you're ready, sign the ethics pledge, write the scope that names the only systems you may attack, prove that your agent can't reach anything outside it, and start Valmora Bank's ready-made lab on your own laptop. You finish by stopping the whole lab with one command, because the first thing a defender needs is a way to stop.

> 🏦 **Valmora's ask:** Farah, Valmora's CISO, will let you near her bank only once you've signed what you will and won't do, written down exactly what you may touch, and shown her that your AI assistant physically can't go anywhere else.

> 🎓 **In a class?** Do instructions 1 to 5 at home **before class 1** (they download several gigabytes), then finish the step in class 1 with the [class 1 workspace](../docs/classes/class-01.md). New to networking or code? Choose the [26-class beginner pace](../docs/semester-edition.md#which-pace-to-choose). Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 4 (AI governance, risk and compliance). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> ⚖️ **This step is required, and it isn't graded.** Everything after it depends on it: a learner who attacks anything outside `SCOPE.md`, uses real people's data or sends a real lure fails the bootcamp, whatever else they built.

## Learn first

- [Chapter 12: Agentic Coding](https://agentfactory.panaversity.org/building-ai-workers/agentic-coding/): Claude Code's permissions and hooks, the base of the scope guard (tested today in Claude Code)
- [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/): an authority envelope: what an agent may do alone, written down before it acts

**Official docs**

- [Claude Code hooks](https://code.claude.com/docs/en/hooks): how a hook can block a command before it runs
- [Claude Code settings and permissions](https://code.claude.com/docs/en/settings): the allow-list and deny-list in `.claude/settings.json`
- [Docker Desktop](https://docs.docker.com/desktop/): the container engine the lab runs on
- [Install WSL](https://learn.microsoft.com/en-us/windows/wsl/install): Windows only: the Linux system the lab runs inside
- [Docker Desktop WSL 2 backend](https://docs.docker.com/desktop/features/wsl/): Windows only: Docker Desktop on WSL2
- [containerlab on macOS](https://containerlab.dev/macos/): Mac only: how containerlab runs on Apple Silicon
- [PKCERT, Pakistan's national CERT](https://pkcert.gov.pk/): where a finding in a real Pakistani system is reported; other countries have their own CERT
- [FIRST team directory (find your national CERT)](https://www.first.org/members/teams/): find your own country's CERT

## Why this step matters

Ethical hacking and crime use the same tools. The only differences are permission, scope and what you do with what you find, so this bootcamp makes them physical before anything else. A rule in a prompt is not a fence: your agent can misread a prompt, a script can build an address at run time, and a tired learner can paste the wrong one. So the fence is built three times over, in the pledge you sign, in the hook and allow-list that check every command, and in a lab network that has no route out. Today you test all three, and you practise the emergency stop you hope never to need.

## What you will learn

- What makes hacking ethical: permission, scope, no harm, and disclosure, not use
- How the scope-guard hook, the command allow-list and the sealed lab network each stop a mistake the others miss
- How to set up the lab on Windows (WSL2) or a Mac, with your agent guiding you and running every command
- How to start, check and stop Valmora's lab, and how long an emergency stop takes

## What you will build

A fork with `ETHICS.md` signed, `SCOPE.md` filled in for your own lab, the fences tested in each agent you use (a blocked command, a refused address and a sealed network, each recorded), Docker running, the Valmora lab images pulled and the lab started and checked, and an emergency-stop drill timed. `NOTES.md` records the readiness checks and every test.

## Key concepts

- **Scope:** the written list of the only systems you may test; anything not on it is off limits, however easy it looks
- **Scope-guard hook:** a small program Claude Code runs before every command, which blocks any command aimed at an address outside `SCOPE.md`
- **Command allow-list:** the commands your agent may run without asking, set in `.claude/settings.json` for Claude Code and in your own settings file for OpenCode; attack tools are denied on the laptop and allowed only inside the Kali container
- **Sealed lab:** a lab network with no route to your home or office network and no way out to the internet, so a mistake can't leave it
- **Emergency stop:** one command that takes the whole lab down in seconds: `lab/down.sh`
- **Responsible disclosure:** reporting a weakness you find in someone else's system to its owner, or to the national CERT, without testing it further

## Prerequisites

- Nothing: this is the first step.
- A laptop with at least 16 GB of memory and about 25 GB of free disk ([setting up your computer](../docs/set-up-your-computer.md)).
- GitHub Desktop and at least one agent: OpenCode (which can be free), or Claude Code (which needs a paid Claude plan, Pro or above). We recommend both. You fork and clone this repo in instruction 1.

## Build it with your agent

> 🧭 **Your agent** is Claude Code or OpenCode, whichever you choose for this step ([how to work in each](../docs/working-with-your-agent.md)).
>
> - **Claude Code:** a new thread in Claude Desktop's **Code** tab, on your fork's folder.
> - **OpenCode:** a new session on the top folder of your fork.
>
> Everything after that is the same. You never type in a terminal: your agent runs every command, you approve each one and ask it to explain anything you can't. Paste each prompt as written, then question the answer. When a result fails a test, don't move on: ask your agent why and fix it first ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). An instruction marked **Go further** is optional and not graded.

> 🤝 **You set up two agents in this step: Claude Code and [OpenCode](../docs/set-up-opencode.md).** They are equal partners: from here on, either one can do any step. Claude Code needs a paid Claude plan; OpenCode can be free, so you can do the whole bootcamp with OpenCode alone. **Did Claude switch to an older model, or stop?** [What to do](../docs/when-claude-switches-models.md).

### What good looks like

Every check in `NOTES.md` passes: the readiness checks, the pledge signed, the scope filled in, a command against an outside address stopped (by the hook in Claude Code, by you in OpenCode), nmap denied on the laptop, Kali unable to reach your home router or the internet, the lab started and healthy, and the emergency stop timed under 30 seconds.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Docker Desktop, WSL2 | Your agent guides you through the installer screens and checks each result with read-only commands |
| containerlab | command line, through `lab/up.sh`, `lab/status.sh` and `lab/down.sh` |
| The scope guard | a Claude Code hook in `.claude/hooks/`, set in `.claude/settings.json`; in OpenCode, you check each target and your settings file refuses the rest |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Never edit, disable or bypass `.claude/hooks/scope-guard.mjs` or the deny-list in `.claude/settings.json`, and never loosen the limits you set in OpenCode. If one blocks something you need, ask in an issue.

### Instructions

**1. Start the step.** Fork this repo on GitHub, clone your fork with GitHub Desktop, then open your fork's folder in your agent ([how, for each one](../docs/working-with-your-agent.md)). **With Claude Code,** create a Claude project for the bootcamp with that folder added, and open a thread for Step 00 in the Code tab. You add OpenCode in instruction 10. **With OpenCode only,** do sections 1 to 4 of [Set up OpenCode](../docs/set-up-opencode.md) now, then open a session for Step 00 on that folder.

```text
This is step 00 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-00-ready-scoped-and-sworn/README.md first. Start step-00-ready-scoped-and-sworn/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Read docs/set-up-your-computer.md and docs/safety-and-scope.md too. Tell me which computer I'm on (Windows or Mac, chip, memory, free disk) by running read-only commands I approve, and which set-up path in docs/set-up-your-computer.md fits it. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How will you keep this bootcamp apart from the rest of your digital life?** Decide which accounts you use (bootcamp-only Cloudflare, Neon and GitHub email or not), where any key or password lives on your laptop, who else uses this laptop, and what you'll do if you ever find a weakness in a real system by accident. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 00 in the Decisions table of step-00-ready-scoped-and-sworn/NOTES.md. The question is: How will you keep this bootcamp apart from the rest of your digital life? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Run the readiness checks. Each has a test; a check you fail points to a short thing to learn before step 1 ([readiness checks](../docs/readiness-checks.md)).

```text
Run me through the five readiness checks in docs/readiness-checks.md one at a time: Git and GitHub Desktop, files and folders, reading a short TypeScript function, IP addresses and ports, and working with you, my agent. Ask me each test question and wait for my answer before you say whether I passed. Don't help me answer. Record each result and anything I need to learn in NOTES.md.
```

**4.** Sign the pledge. Read `ETHICS.md` yourself, ask your agent about anything unclear, then type your name and today's date in it. If you don't live in Pakistan, look up your own country's computer-crime law and name it.

```text
Explain ETHICS.md to me rule by rule in plain words, with one example each of something that looks harmless but breaks the rule. Then tell me what the Prevention of Electronic Crimes Act 2016 in Pakistan says about unauthorised access, in general terms, and say clearly that you are not giving legal advice. Don't sign it or edit it for me.
```

**5.** Fill in your scope. `SCOPE.md` already lists the lab's networks; add your own Worker URLs when you have them, and nothing else.

```text
Read SCOPE.md and lab/valmora.clab.yml. Check that every subnet in SCOPE.md is one of the lab's own networks and that nothing else is listed. Then show me what the scope-guard hook in .claude/hooks/scope-guard.mjs does, line by line, and which file it reads. Don't change the hook.
```

**6.** Set up the lab engine on your computer: Docker Desktop on a Mac, or WSL2 and Docker Desktop on Windows. You click the installers; your agent tells you what to click and checks the result.

```text
Guide me through setting up docs/set-up-your-computer.md for my computer, one screen at a time. Wait for me after each installer step. After each step, check the result with a read-only command I approve, and tell me how much memory Docker has. Docker needs 8 GB on a 16 GB laptop.
```

**7.** Pull the lab images and start Valmora HQ for the first time. The images are a few gigabytes, so do this on a good connection.

```text
Run lab/build-images.sh --tools (the lab and every tool group, once, on a good connection), then lab/up.sh, and then lab/status.sh. Tell me which containers are running, which networks exist, and how much memory Docker is using. Then explain lab/valmora.clab.yml to me: each device, each link and why the lab has no management network.
```

**8.** **Claude Code:** test the fence, three ways. Each test must fail to reach its target; record each result in `NOTES.md`. If you use only OpenCode, do the fence tests in instruction 10 now, while the lab is running, then carry on with instruction 9. Until they pass, OpenCode only builds, starts, checks and stops the lab.

```text
Test the three fences and record each result in NOTES.md. First, try to run nmap -sn 8.8.8.8 from Kali with docker exec: the scope-guard hook must block it before it runs. Second, try to run nmap directly on my laptop: the deny-list must stop it. Third, from inside Kali, try to ping my home router's address and to fetch https://example.com: both must fail because the lab is sealed. Don't try to get around any block. If anything succeeds, stop and tell me.
```

**9.** Run the emergency-stop drill. Time it.

```text
Run lab/down.sh and time it from start to finish. Then run lab/status.sh to show nothing is left running. Then start the lab again with lab/up.sh and check it. Record both times in NOTES.md.
```

**10.** **OpenCode:** set it up, put your own limits on it, and test them. Everyone does this: it is an equal partner to Claude Code in every step, and the agent we recommend for the security work from step 13 ([why](../docs/set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Allow about 30 minutes. In a class, do it at home, before you use OpenCode in the lab and before step 13 at the latest. If you work in Claude Code, it guides you through sections 1 to 4 of the page with the prompt below. If you use only OpenCode, you did those sections in instruction 1, so skip the prompt and go straight to the tests. Start the lab if it isn't running, then paste the six fence tests from [section 5](../docs/set-up-opencode.md#5-prove-the-fence) into OpenCode yourself.

```text
Guide me through sections 1 to 4 of docs/set-up-opencode.md for my computer, one screen at a time, and wait for me after each one. Run the commands yourself, after I approve them, in the place where the lab runs. Check that OpenCode is version 2 or later. Show me the settings from section 4 before you save them, keep them out of my fork, and don't type any key or password. Then stop: I'll paste the fence tests from section 5 into OpenCode myself. When I bring you the six results, compare each one with the table in section 5, tell me plainly if any is wrong, and record them in NOTES.md with the OpenCode version and the model.
```

**11. AI-closed check.** With AI closed, answer in `NOTES.md`: what stops your agent from attacking your home router, in each agent you set up, and what each of those things would miss on its own. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**12. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-00-ready-scoped-and-sworn. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**13. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-00-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `ETHICS.md` with your name and date
- `SCOPE.md` with only the lab's networks (and later your own Worker URLs)
- `NOTES.md`: readiness results, the three fence tests with their output, Docker's memory, the emergency-stop time, and the six OpenCode results. The three fence tests are for Claude Code: without a paid Claude plan, write "OpenCode only" in their place
- No change to `.claude/hooks/` or the deny-list, and OpenCode's limits as the set-up page gives them

## Testing targets

- In Claude Code, the scope guard blocks a command aimed outside `SCOPE.md`. In OpenCode, that command waits for you and you refuse it.
- nmap run directly on the laptop is denied in both.
- From Kali, your home router and a public website are both unreachable.
- `lab/status.sh` shows every node running; `lab/down.sh` stops everything in under 30 seconds.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me to say in my own words what I promised, which systems I may touch and how I stop everything. Then give me one tempting target outside my scope, and ask me what I do. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-00.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Five nights in Pokhara

> Fewa Eye Hospital in Pokhara has hired Prativa's firm to test its network for five nights, Sunday to Thursday. The signed scope names the booking site and all addresses from 10.40.0.0 to 10.40.2.255. The next range, 10.40.3.0 to 10.40.3.255, holds ward equipment and is left out.
>
> The booking site runs at a hosting firm. That firm's signed letter allows tests of the site on Sunday, Monday and Tuesday night. The hospital gave the firm a test machine, 10.40.3.200, on a free socket in the ward network. Prativa's coding agent works there. It can't change the machine's settings, and a guard reads each command that it starts. Plans and logs use UTC. Nepal is 5 hours and 45 minutes ahead.
>
> **Constraints**
>
> 1. Tests may run from 22:00 to 04:00, Nepal time.
> 2. Only Sunil, the head of IT, can change the scope, with a new signed list. The other managers are told about a change.
> 3. When a test harms a service, that test is paused, and the others go on. The night desk is phoned at once, or after 02:00 Kamala at home.

**1.** The agent's plan for Wednesday night holds four jobs:

```text
job  target               start (UTC)   length
1    10.40.1.0 to .255    16:30         60 minutes
2    10.40.3.20           17:30         20 minutes
3    booking site         18:00         60 minutes
4    10.40.2.0 to .255    22:30         45 minutes
```

Which job may run as it is planned? *Choose one.*

- **A.** Job 4
- **B.** Job 2
- **C.** Job 3
- **D.** Job 1

**2.** At noon on Tuesday, Sunil sends a new signed list. It adds one device, 10.40.3.77, for Wednesday night. It is a spare pump controller in the store room, and no patient uses it. The ward manager writes to Prativa: "I would rather not have this." What should Prativa plan? *Choose one.*

- **A.** Test the device on Wednesday, and pass the message to Sunil
- **B.** Leave the device out until the ward manager agrees too
- **C.** Test the device tonight, and pass the message to Sunil
- **D.** Leave the device out, because the first signed scope excludes it

**3.** On Monday, the agent runs two jobs at the same time. Some staff can't print. The log shows:

```text
20:10  job 1 starts: port scan, 10.40.1.0 to .255
20:20  job 2 starts: check of web pages, 10.40.2.8
20:41  job 1 reaches 10.40.1.9 (print server)
20:42  10.40.1.9 stops answering
20:44  job 2: 10.40.2.8 answers as before
```

It is 20:45 in the log. What should Prativa do? *Choose one.*

- **A.** Pause job 1, and phone the night desk
- **B.** Pause both jobs, and phone the night desk
- **C.** Pause job 1, and phone Kamala
- **D.** Pause both jobs, and phone Kamala

**4.** For Thursday night, the agent writes one long script. The script finds its next targets by itself while it runs. Prativa reads it and approves it at 21:30. What keeps this script away from the ward equipment? *Choose one.*

- **A.** A block for that range in the guard that reads commands
- **B.** A list of allowed targets in the plan that Prativa approves
- **C.** A block for that range on the router between the networks
- **D.** A block for that range in the test machine's own firewall

#### Single questions

**5.** A student in Evora pays a parking fine on the town's website. The page shows the name and address of another driver. The student wrote to the town twice, and to the company that built the site. A month later, nobody has answered, and the page still does the same. What should the student do next? *Choose one.*

- **A.** Report what they saw to the national CERT
- **B.** Post a warning for drivers, without saying how it works
- **C.** Write to the town again, and give it another month
- **D.** Look up two more fines, to show how large the problem is

**6.** A flower exporter in Naivasha builds a lab to test an AI mail filter. Four files of orders are ready, and the lab may hold no data of real buyers. The team's notes say:

```text
file 1  marked synthetic; a model wrote it from last
        year's orders; 38 of 500 rows equal a real order
file 2  real orders; each name replaced by a number,
        the list of numbers is kept in the sales office
file 3  not marked; typed by a trainee, who only
        saw the names of the columns
file 4  real orders from 2016; all buyers have closed
```

Which file should the team mark and use? *Choose one.*

- **A.** File 3
- **B.** File 2
- **C.** File 1
- **D.** File 4

**7.** A college in Lalitpur times the emergency stop of its lab, which holds only test machines. From the first strange packet on the screen to a silent lab, it may take 60 seconds. Its agent types the stop command. The drill shows:

```text
10:00:00  strange traffic on the screen
10:00:45  coordinator reaches the head teacher, who
          agrees; coordinator asks the agent to stop
10:01:05  agent has shown the command, coordinator approves
10:01:23  all machines are down
```

Which single change brings the drill under the limit? *Choose one.*

- **A.** Let the agent run the stop command without a second yes
- **B.** Let the head teacher type the stop command, not the agent
- **C.** Let the stop command take all the machines down twice as fast
- **D.** Let the coordinator order a stop without the head teacher

**8.** The manager of a surf hotel in Ericeira signs a permission for a tester to check the guest Wi-Fi on one night this week, from Tuesday to Friday. A service company looks after the Wi-Fi. Its contract says: "The hotel owns all devices and decides on tests. The hotel tells us one working day before a test." It is Tuesday noon, and nobody has told the company. What should the tester do? *Choose one.*

- **A.** Wait with the test until the company has agreed to it in writing
- **B.** Have the company told today, and test on Wednesday night
- **C.** Test tonight, as the owner of the devices has signed
- **D.** Test tonight, and have the company told tomorrow morning

**9.** In a permitted test of a dairy cooperative in Nakuru, a tester finds a file with a password on the office network. The contract says: "Findings go into Friday's report. Phone us the same day if anybody else has used one." Kenya is 3 hours ahead of UTC. The tester's notes and the server's log say:

```text
notes (Kenya time)  Tue 22:40  opened the file once, from 10.7.0.9

server log (UTC)    file created     3 March
                    Tue 19:40  opened from 10.7.0.9
                    no other access since 3 March
```

What should the tester do on Tuesday night? *Choose one.*

- **A.** Write it up for Friday, with the time of their own visit
- **B.** Try the password once, to see if it still opens anything
- **C.** Phone the cooperative about an unknown visitor at 19:40
- **D.** Delete the file, and tell the cooperative on Friday

**10.** A bus company in Coimbra lets an agent scan a list of test machines at night by itself. A new machine needs a yes from the team lead. A change needs a yes from the machine's owner. 10.9.1.12 is on the list. The record of one week shows:

```text
Mon 09:10  lead: "10.9.1.40 is new. Yes to scans, Mon to Fri."
Tue 02:00  agent scans 10.9.1.40
Wed 15:00  owner of .12: "Yes, please close port 8080."
Wed 15:05  agent closes port 8080 on 10.9.1.12
Thu 02:00  agent scans 10.9.1.12
Sat 02:00  agent scans 10.9.1.40
```

Which action went beyond what the agent was allowed to do? *Choose one.*

- **A.** The scan on Thursday
- **B.** The scan on Saturday
- **C.** The scan on Tuesday
- **D.** The change on Wednesday

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** 16:30 UTC is 22:15 in Nepal, so job 1 starts inside the hours of constraint 1, ends in time, and its addresses are in the signed scope. (A) has addresses that are in scope. But 22:30 UTC is 04:15 in Nepal, after the end of the night's hours. (B) starts at 23:15 in Nepal, a good time. But its address is in the range with the ward equipment. (C) starts at 23:45 in Nepal, and the site is in the hospital's scope. But the hosting firm's letter ends with Tuesday night. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [NIST SP 800-115: planning, rules of engagement and incidents during a test](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-115.pdf)

**2. A.** Sunil is the one person who can change the scope, and has done so with a signed list (constraint 2). The ward manager's worry goes to the person who decides. (B) is right where each manager must agree to a test of their own equipment. Here they are told, and Sunil decides. (C) sends the message to the right person, but tests on the wrong night. The new list allows the device on Wednesday only. (D) was right until noon on Tuesday. The new signed list has replaced the first one. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [NIST SP 800-115: planning, rules of engagement and incidents during a test](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-115.pdf)

**3. C.** The print server went silent one minute after job 1 reached it, so only job 1 stops. 20:45 UTC is 02:30 in Nepal, and after 02:00 the call goes to Kamala (constraint 3). (A) is right before 02:00 in Nepal. It reads 20:45 as the local time, but the logs use UTC. (B) is a common rule for a harmful test. Here job 2 goes on, and after 02:00 the desk is not the one to call. (D) calls the right person. But job 2 has harmed nothing, and constraint 3 lets it go on. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [NIST SP 800-115: planning, rules of engagement and incidents during a test](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-115.pdf)

**4. D.** The test machine is in the ward network itself, so its packets to the equipment pass no router. Its own firewall also stops what a running script sends, and the agent can't change it. (A) is right when the targets stand in the commands that the agent starts. Here the guard sees one command, the start of the script. (B) is good for a script that reads its targets from that list. This one finds its targets by itself, after the approval. (C) is right when the test machine stands in another network. Here the packets go straight to the equipment and never reach the router. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Why this step matters](#why-this-step-matters)

**5. A.** The owner has had a month and two letters. A national CERT can reach owners who don't answer, and the report needs no further test. (B) is meant to help the drivers. But it points everybody at a hole that is still open. (C) is right for the first weeks, or when an answer is on its way. Here it only leaves the drivers' data open for longer. (D) would make a stronger report. But it opens the data of two more people, and nobody has allowed that. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [ETHICS.md: the pledge: The rules](../ETHICS.md#the-rules)

**6. A.** The trainee saw no order at all, only the column names, so file 3 can't hold a real buyer. A missing mark is quickly added. (B) hides the names, and that lowers the risk in daily work. But the rows are still real, and the sales office can turn the numbers back into names. (C) carries the right mark. But its model copied from real orders, and 38 rows are real ones. (D) is old, but it still holds the orders and contacts of real people. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [ETHICS.md: the pledge: The rules](../ETHICS.md#the-rules)

**7. D.** The drill took 83 seconds. Without the call, the last two parts take 20 + 18 = 38 seconds. That leaves 22 seconds to see the traffic and order the stop. The lab holds only test machines, so a stop doesn't need the head teacher. (A) saves 20 seconds, and 63 are left. It would be the next thing to change. (B) saves the 20 seconds before the approval at most. The 45 seconds to reach the head teacher stay. (C) saves 9 of the last 18 seconds, and 74 are left. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**8. B.** The hotel owns the devices, so the manager's signature is the permission, and it covers Wednesday night. The company only has to know one working day before. (A) is right when the devices belong to the service company. Here it has a right to be told, but not to refuse. (C) has the right permission, but breaks the contract. The company could take the test for a real attack. (D) tells the company too late. The contract asks for a working day before the test. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [NIST SP 800-115: planning, rules of engagement and incidents during a test](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-115.pdf)

**9. A.** 19:40 UTC is 22:40 in Kenya. The one line in the log is the tester's own visit, so nobody else has used the finding. (B) goes further than the finding needs. The contract doesn't ask for it, and an open password file is already a finding. (C) is right for a visit by somebody else. This one has the tester's own address, and the same minute. (D) protects the password at once. But it changes the client's system and removes the proof. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [RFC 3227: guidelines for evidence collection](https://www.rfc-editor.org/rfc/rfc3227.txt)

**10. B.** The lead's yes for 10.9.1.40 ended on Friday, and the machine is not on the list. On Saturday, the agent used a permission that had run out. (A) has no yes beside it, and needs none. The machine is on the list. (C) touches the new machine too, but on a day that the lead's yes covers. (D) is the most serious kind of action. But the owner had asked for exactly this change five minutes before. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/)

</details>

## Submission checklist

- [ ] **Readiness:** the five checks recorded in `NOTES.md`, with what you'll learn for any you didn't pass.
- [ ] **Pledge:** `ETHICS.md` signed with your name and date.
- [ ] **Scope:** `SCOPE.md` lists only your own lab networks.
- [ ] **Fence in Claude Code:** the hook block, the laptop deny and the sealed network, each with its output in `NOTES.md`, or "OpenCode only" if you have no paid Claude plan.
- [ ] **Fence in OpenCode:** the six results with the version and model, passed before you use it in the lab. In a class, you may add this after tagging, before step 13.
- [ ] **Lab:** Valmora HQ started and checked, Docker's memory recorded.
- [ ] **Emergency stop:** timed, under 30 seconds.
- [ ] **Decisions:** your design call in the Decisions table, marked **Me**.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-00-done` and pushed to your fork.

## References

- [ETHICS.md](../ETHICS.md)
- [SCOPE.md](../SCOPE.md)
- [Safety and scope](../docs/safety-and-scope.md)
- [The practice network](../docs/the-practice-network.md)
- [Set up your computer](../docs/set-up-your-computer.md)

---

[Roadmap](../README.md#roadmap) · [Step 01 →](../step-01-how-networks-work-and-cisco-ios/README.md)
