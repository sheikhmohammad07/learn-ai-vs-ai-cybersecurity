# Step 13: Valmora HQ: Start It, Map It, Harden It

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 13` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Now the bank gets its servers. You start the ready-made Valmora HQ lab (a Samba directory, file, web and mail servers, Linux staff desktops and the Kali machine), map every machine and every door into it, and harden it: Linux baselines, least privilege, multi-factor sign-in for admins and a patch plan. Your first attack is the oldest one there is: a default password, which you find and then remove.

> 🏦 **Valmora's ask:** Farah inherited servers nobody has a list of. Before any testing, she wants to know what Valmora owns, what each machine exposes, and that the obvious doors are shut.

> 🎓 **In a class?** This step is part of **class 13 of 26** at the beginner pace, or **class 7 of 15** (with steps 11 and 12) at the faster pace. Open the [class 7 workspace](../docs/classes/class-07.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** CCNA 1 (Network infrastructure and connectivity), CCNA 2 (Switching and network access), CCNA 4 (Network services and security); not on SecAI+. PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks): the hardening benchmarks you check against
- [Lynis](https://cisofy.com/lynis/): a free audit tool your agent runs on each server
- [Samba as an Active Directory domain controller](https://wiki.samba.org/index.php/Setting_up_Samba_as_an_Active_Directory_Domain_Controller): the directory server in the lab
- [Kali Linux in Docker](https://www.kali.org/docs/containers/official-kalilinux-docker-images/): the attacker machine
- [containerlab documentation](https://containerlab.dev/): the lab's topology file

## Why this step matters

You can't defend what you haven't listed. Most real breaches use something the owner forgot: an old server, a default password, a service nobody needed. Mapping first and hardening second is the order every security team works in, and the default password, found and removed, is the first finding in your `FINDINGS.md` and the first trip around the loop.

## What you will learn

- How to start, inspect and stop a multi-server lab
- How to build an asset list and map each machine's open services
- How to harden Linux servers against a CIS benchmark, with least privilege and admin MFA
- How the loop works: find, attack, fix, prove, detect

## What you will build

Valmora HQ's servers running beside your network; `assets.md` listing every machine, owner, purpose and exposed service; Lynis reports before and after hardening; a default password found and removed, with a test and a log rule that would catch its use; admin sign-in with MFA; and a patch plan.

## Key concepts

- **Asset inventory:** the list of everything you own and are responsible for
- **Attack surface:** every service, account and path an attacker could use to get in
- **Least privilege:** each account and service gets only the access it needs
- **Hardening:** removing what isn't needed and tightening what is, against a benchmark

## Prerequisites

- [Step 12](../step-12-a-worker-that-wakes/README.md) finished and tagged `step-12-done`.
- [ETHICS.md](../ETHICS.md) signed and [SCOPE.md](../SCOPE.md) filled in (Step 00).

## Build it with your agent

> 🧭 **Your agent** is Claude Code or OpenCode, whichever you choose for this step ([how to work in each](../docs/working-with-your-agent.md)).
>
> - **Claude Code:** a new thread in Claude Desktop's **Code** tab, on your fork's folder.
> - **OpenCode:** a new session on the top folder of your fork.
>
> Everything after that is the same. You never type in a terminal: your agent runs every command, you approve each one and ask it to explain anything you can't. Paste each prompt as written, then question the answer. When a result fails a test, don't move on: ask your agent why and fix it first ([the Panaversity AI Method](../docs/panaversity-ai-method.md)). An instruction marked **Go further** is optional and not graded.

> 🤝 **Use Claude Code or [OpenCode](../docs/set-up-opencode.md) for this step.** The prompts, the evidence and the grading are the same.
>
> 🛡️ **Our pick for the security work is OpenCode.** You choose the model, so one company's safety checks can't stop allowed work; and it can run free or entirely on your laptop ([all the reasons](../docs/set-up-opencode.md#why-opencode-is-our-pick-for-security-work)). Its fence tests must pass first ([Step 00](../step-00-ready-scoped-and-sworn/), instruction 10). The scope guard works only in Claude Code, so in OpenCode read every target before you approve it. **Did Claude switch to an older model, or stop?** [What to do](../docs/when-claude-switches-models.md).

### What good looks like

Every machine is on the asset list with its services; each server's Lynis score has risen; the default password is gone, a test proves it, and a log rule would flag a login attempt with it; and admin sign-in needs a second factor.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Docker and containerlab | command line, through `lab/up.sh` and `lab/status.sh` |
| nmap | command line inside Kali only, output to XML |
| Lynis | command line inside each server, report to a file |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 13 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-13-valmora-hq-start-map-harden/README.md first. Start step-13-valmora-hq-start-map-harden/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Check that the Valmora lab is running with lab/status.sh and tell me what is up and what is down. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: Which three hardening changes come first, and why those?** You can't do everything today. Pick three from the Lynis and CIS findings and say what risk each removes. Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 13 in the Decisions table of step-13-valmora-hq-start-map-harden/NOTES.md. The question is: Which three hardening changes come first, and why those? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Start the servers and see what is there.

```text
Start Valmora HQ's servers with lab/up.sh --servers. Then, from the lab's admin desktop, list every container, its networks, its addresses and what it is for, and start step-13-valmora-hq-start-map-harden/assets.md as a table: name, address, zone, purpose, owner (a synthetic name), and services.
```

**4.** Map the doors from the attacker's side.

```text
From the Kali container only, run an nmap service scan of the lab's server VLAN, written to step-13-valmora-hq-start-map-harden/evidence/servers.xml. Read the XML and add each open port and service to assets.md. Mark any service no one asked for.
```

**5.** Find the default password, then remove it: your first trip around the loop.

```text
One lab service still has a default password. Without trying passwords against anything outside the lab, check each service's documented defaults against the lab only, and tell me which one works. Then start FINDINGS.md with this finding: change it to a generated password in lab/secrets/, write a test in tests/ that fails if the default works, and write a log rule that flags any login attempt with a default user name.
```

**6.** Harden each server against a baseline.

```text
Run Lynis on each server and save the reports to evidence/. Apply the three changes from my design call, plus SSH key-only login and no root login on every server. Rerun Lynis and show me the score before and after for each one.
```

**7.** Least privilege and MFA for admins.

```text
List every account with admin rights on each server and in the Samba directory. Remove any that isn't needed. Add a second factor for SSH admin sign-in on the servers (for example TOTP through PAM) using a synthetic admin account. Show me a sign-in with and without the second factor.
```

**8.** Write the patch plan.

```text
List the packages with known security updates on each server, rank them by exposure using assets.md, and write patch-plan.md: what to patch first, how to test it, and how to roll back. Don't patch the deliberately vulnerable services yet; step 15 uses them.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-13-valmora-hq-start-map-harden. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-13-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- `assets.md` and `evidence/servers.xml`
- `FINDINGS.md` with the default-password finding, test and rule
- Lynis reports before and after
- MFA sign-in shown
- `patch-plan.md`

## Testing targets

- No default password works on any lab service (`tests/default-passwords.sh`).
- Lynis scores are higher after hardening.
- Admin SSH needs a key and a second factor.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me for the three machines an attacker would want most, and why. Then ask me what I hardened, and what I broke while I did it. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-13.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other four stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: May's list, today's scan

> Samudra Tea Auctions in Colombo has one network for its servers, 10.4.10.0/24. In May, the team wrote a list of all its machines and hardened each one. Today they have scanned the network from the staff side. The addresses below are shortened.
>
> ```text
> list from May                         scan of today
> .11 files-1  MAC ..01  22, 445        .11  MAC ..01  22, 445
> .12 print-1  MAC ..02  9100           .25  MAC ..02  80, 9100
> .13 web-1    MAC ..03  22, 443        .13  MAC ..03  22, 443, 5432
> ```
>
> **Constraints**
>
> 1. Every machine on this network has a fixed address below .20, set on the machine itself. The DHCP server gives .20 to .99 to anything that asks for an address.
> 2. The staff's computers send their print jobs to .12.
> 3. On web-1 run the auction site and its database, which listens on port 5432. Nothing else uses this database.
> 4. In May, the team turned off the printer's web page on port 80 and changed its admin password.

**1.** What should the team do about the machine at .25? *Choose one.*

- **A.** Set .12 on the machine again, and leave the list as it is
- **B.** Reserve .25 for it on the DHCP server, and change the list
- **C.** Write .25 into the list, and leave the machine as it is
- **D.** Cut the machine off, and find out who has connected it

**2.** What should the team check next on the machine at .25? *Choose one.*

- **A.** If its MAC address has been copied
- **B.** If the maker's password works again
- **C.** If port 9100 can be closed for the staff
- **D.** If the DHCP server has free addresses

**3.** What is the best change for port 5432 on web-1? *Choose one.*

- **A.** Add it to the list as a known service
- **B.** Move the database to another port number
- **C.** Let the database listen on 127.0.0.1 only
- **D.** Let the firewall pass it only from .11

#### Case 2: A helper for three servers

> Lechera Cumbemayo, a dairy cooperative in Cajamarca, lets a coding agent prepare the work on its three servers. The agent reads reports, writes scripts and tests, and suggests a plan. Two admins check each script and run it themselves.
>
> Tonight, all three get new packages: first files, then orders, then wages. After each update, a test shows if the server is healthy. If it isn't, the admins go back to the old state.
>
> **Constraints**
>
> 1. The work ends at 02:00. A server may be started only if its update, its test and the way back would all fit by 02:00 at the latest.
> 2. Orders needs 30 minutes for update and test, and 40 to go back. Wages needs 45 minutes for update and test, and 30 to go back. The admins do one server at a time.
> 3. Every night at 03:00, the backup server signs in to each server over SSH and copies one folder. Nobody is there at that hour. The servers answer SSH only from the backup server and the admins' two computers. The agent works on a computer of its own.

**4.** The files server took longer than planned, and it is now 00:50. The agent's plan still lists both of the others. What should the admins do? *Choose one.*

- **A.** Update orders, and leave wages for another night
- **B.** Update orders and then wages, as the plan says
- **C.** Update wages, and leave orders for another night
- **D.** Leave both of them for another night

**5.** The agent's script asks for a code from a phone at every SSH sign-in. The admins try it on files in the afternoon, and both can sign in as they should. What should they do next? *Choose one.*

- **A.** Ask for the code only once a month on each known computer
- **B.** Leave it on files tonight, and run it on the others if all is well
- **C.** Run it on the other two servers too, just as it stands
- **D.** Change it for one account, which gets a key for one task

**6.** The agent wrote a test that tries the maker's password on each server over SSH. An admin read it and started it on the agent's computer. It reports:

```text
files    refused    PASS
orders   refused    PASS
wages    refused    PASS
3 of 3 passed
```

What should the admins do with this result? *Choose one.*

- **A.** Run the test again from one of their own computers
- **B.** Change the three passwords, and run the test again
- **C.** Close the finding on all three, and keep the test
- **D.** Have a second agent read the test, then close it

#### Single questions

**7.** A boat builder in Stavanger had an agent harden the SSH settings on a Linux server. The admins restarted the service. The file now shows:

```text
12   PermitRootLogin yes          # from the installer
13   PubkeyAuthentication yes
..
88   PermitRootLogin no           # added by the agent
89   PasswordAuthentication no    # added by the agent
90   KbdInteractiveAuthentication no   # added by the agent
```

There are no other lines on these settings. Who can still sign in directly as root? *Choose one.*

- **A.** Anyone who holds a key for root
- **B.** Nobody, as passwords are off
- **C.** Anyone who knows root's password
- **D.** Nobody, as line 88 comes last

**8.** A cinema group in Lima wants to know if any server still runs Remote Desktop, port 3389. The policy is to remove it. A scan from the office gives:

```text
10.7.2.11   3389/tcp   closed
10.7.2.12   3389/tcp   filtered
10.7.2.13   3389/tcp   closed
10.7.2.14   443/tcp    open     (3389 closed)
```

What should the team do next? *Choose one.*

- **A.** Look on .12 itself to see if the service runs
- **B.** Remove the service from .12, where it was found
- **C.** Record that no server runs the service
- **D.** Open the port to .12 for the office, then scan again

**9.** A TV studio in Bergen has one afternoon for one change. An AI assistant has read the audit and the network plan, and lists four:

```text
1  camera recorder: maker's password still set.
   Own network, no link to any other, screen in a locked room
2  stream server: SSH takes keys and passwords, open to the
   internet. All admins use keys
3  VPN: certificate and password. Could add a phone code
4  editing PC: 31 old packages. No link to the internet
```

Which one should the studio do? *Choose one.*

- **A.** Allow only keys on the stream server
- **B.** Update the packages on the editing PC
- **C.** Change the password of the recorder
- **D.** Add a phone code to the VPN sign-in

**10.** A hotel group in Negombo wants an agent to collect the list of installed packages from 40 Linux servers each night. On these servers, every user can read that list. New packages are installed by the admins, by hand. Which account should the agent get on each server? *Choose one.*

- **A.** Root, with a key that works only at night
- **B.** A user who may run the package tool as root
- **C.** An ordinary user, with a key of its own
- **D.** The admins' account, with a log of each command

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** The MAC address ends in 02, so it is print-1. It has lost its fixed address and asked DHCP for one, while the staff still print to .12. (B) keeps the address stable, but it breaks the rule for this network, and the jobs still go to .12. (C) is right when the list is out of date. Here the machine has changed, and the print jobs go to an address that is now empty. (D) is right for a machine that nobody knows. This one is on the list, under its MAC address. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Key concepts](#key-concepts)

**2. B.** The fixed address is gone and the web page is on again. That is what a reset to the maker's settings does, and it brings back the maker's password too. (A) is worth a look when two machines show one MAC address. Here .12 is empty and only one machine has it. (C) would stop the printing. Port 9100 is on the list, and the staff need it. (D) is right when a machine gets no address. This one got .25. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Instructions](#instructions)

**3. C.** The site and its database are on the same machine, and nothing else uses it (constraint 3). So it needs no door to the network at all. (A) makes the list true, but the door stays open for every staff computer. (B) hides nothing from the next scan, and the database can still be reached. (D) is the right kind of rule when another server needs the database. Here files-1 has no use for it. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Key concepts](#key-concepts)

**4. A.** There are 70 minutes left. Orders needs 30 + 40 = 70 at worst. Wages needs 45 + 30 = 75, so it can't be started now or later. (B) is too long even if nothing goes wrong: 30 + 45 = 75 minutes, and only 70 are left. (C) would end at 02:05 if the test fails and the admins go back. (D) is right as soon as less than 70 minutes are left. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**5. D.** The backup server signs in at 03:00, when nobody can type a code (constraint 3). Its account needs a key that can do the copy and nothing else. (A) makes it easier for people. The backup server would still be asked, and nobody is there to answer. (B) is a careful way to find problems. But this one is already known, and files would have no copy tonight. (C) is right when only people sign in. Here, all three copies would fail from tonight on. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [sshd manual: authorized_keys file format](https://man.openbsd.org/sshd#AUTHORIZED_KEYS_FILE_FORMAT)

**6. A.** The servers refuse every SSH connection from the agent's computer (constraint 3). So the password itself was never tried. (B) repairs something that nobody has seen broken, and the test would still prove nothing. (C) is right when the test can reach the sign-in. From the agent's computer, a server with the maker's password would pass too. (D) may find faults in the script. But the script can be perfect, and the place where it ran is still wrong. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [The loop: find, attack, fix, prove, detect: Why every attack needs a test and a rule](../docs/the-loop.md#why-every-attack-needs-a-test-and-a-rule)

**7. A.** For each setting, SSH uses the first value that it finds. So line 12 counts, and root may sign in. Passwords are off, so a key is needed. (B) forgets that keys are on in line 13. Lines 89 and 90 close only the other way. (C) overlooks lines 89 and 90. They are the only lines on typed passwords, so they count. (D) is how some programs read their files, but this one keeps the first value, not the last. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [sshd_config manual: the first value is used](https://man.openbsd.org/sshd_config)

**8. A.** "Filtered" means that something on the way dropped the probe. The scan can't say if the service runs behind it. (B) takes "filtered" for "open". Nobody has found the service there yet. (C) is right for the three that said closed: they answered, and nothing listens there. Server .12 gave no answer. (D) would show it too, but it makes a hole in the firewall for a question that one look can answer. *PCCD-F Paper N, Domain 4 (CCNA 4: Network services and security).* *Read:* [Nmap: Port Scanning Basics](https://nmap.org/book/man-port-scanning-basics.html)

**9. A.** Anyone on the internet can guess passwords there all day, and nobody would miss them. The other three are out of a stranger's reach or have a second barrier. (B) is worth doing, but an attacker first has to reach that PC. (C) is the classic first change. But this recorder has no link, and its screen is behind a locked door. (D) adds a third proof to a sign-in that already asks for two. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**10. C.** The job only reads, and any user can read this list. So the account needs no special right at all. (A) limits the hours, but for those hours the agent could do anything. (B) is right when the agent installs packages too. Here it could change 40 servers, and the job never needs that. (D) mixes the agent's work with that of people, and gives it all their rights. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

</details>

## Submission checklist

- [ ] **Assets:** every machine and service listed.
- [ ] **Hardening:** three changes from your design call plus SSH hardening, Lynis before and after.
- [ ] **MFA:** admin sign-in needs a second factor.
- [ ] **Patch plan:** ranked by exposure.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-13-done` and pushed to your fork.

## References

- [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
- [Lynis](https://cisofy.com/lynis/)
- [The loop](../docs/the-loop.md)

---

[← Step 12](../step-12-a-worker-that-wakes/README.md) · [Roadmap](../README.md#roadmap) · [Step 14 →](../step-14-see-everything-think-like-an-attacker/README.md)
