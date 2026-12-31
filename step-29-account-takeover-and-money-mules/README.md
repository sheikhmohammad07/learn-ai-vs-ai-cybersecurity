# Step 29: Account Takeover and Money Mules

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 29` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

This is the pattern behind the Bank of Khyber case: logins from thousands of addresses, then money moved fast into dozens of accounts and wallets. You build the bank's defences: velocity limits per account and per device, new-device and impossible-travel signals, limits on new payees, a hold-and-review queue for risky transfers, and a query that finds money fanning out to many wallets. You test them by replaying synthetic logs of a takeover from thousands of addresses into your own detector, never by sending real traffic.

> 🏦 **Valmora's ask:** Farah reads the Bank of Khyber report every morning. She wants Valmora to notice a takeover in minutes, hold the money before it leaves, and find the mule accounts it was heading for.

> 🎓 **In a class?** This step is part of **class 24 of 26** at the beginner pace, or **class 13 of 15** (with steps 28 and 30) at the faster pace. Open the [class 13 workspace](../docs/classes/class-13.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 3 (AI-assisted security). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 📰 **The real case:** Bank of Khyber, December 2026: about PKR 320 million taken, says Pakistan's cyber crime agency ([Profit, 15 Dec 2026](https://profit.pakistantoday.com.pk/2026/12/15/bank-of-khyber-cyberattack-nccia-arrests-suspect-in-multan-recovers-rs47-million-in-rs320-million-fraud-probe)), using AI tools and more than 6,000 IP addresses, moved fast into dozens of accounts and wallets ([Times of Islamabad](https://timesofislamabad.com/18-12-2026/bank-of-khyber-hit-by-ai-driven-cyberattack-over-160-million-rupees-stolen/)). The same month in Bangladesh, money from about 3,600 Krishi Bank accounts was moved to about 3,500 mobile money accounts and 100 bank accounts in two evenings ([The Daily Star](https://www.thedailystar.net/business/news/krishi-bank-customers-lose-about-tk-3cr-cyberattack-4366411)). On 24 December, Bank of India stopped online transfers and new beneficiaries while it investigated an attempted attack ([The Tribune](https://www.tribuneindia.com/news/business/bank-of-india-suspends-digital-fund-transfers-after-cyber-alert-sbi-life-spots-suspicious-activity/amp/)).

> 💸 **Milestone 6: stop the bank robbery pattern.** Real bank robberies now run through OTPs, taken-over accounts, mule accounts and insiders. You build the bank's fraud defences on synthetic data only: no real accounts, no real money, no traffic from many addresses. Attacks from thousands of addresses are replayed as synthetic logs into your own detector, never sent as real traffic ([safety and scope](../docs/safety-and-scope.md)).

## Learn first

- [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/): queries over business data, here the money-mule query

**Official docs**

- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html): signals for account takeover
- [Neon documentation](https://neon.com/docs): where the transfers live for the query
- [MITRE ATT&CK](https://attack.mitre.org/): valid-account abuse and its traces

## Why this step matters

Takeovers at scale defeat per-login checks: each address tries once, each login looks normal. The defence looks across accounts, devices and time, which is exactly what Sentinel's sweep and a good query do. And speed matters: once money reaches a mule account it moves again within minutes, so a hold-and-review queue that stops a risky transfer before it leaves is worth more than any report written after.

## What you will learn

- How large-scale account takeover works, and why per-login checks miss it
- How velocity, new-device and impossible-travel signals catch it
- How new-payee limits and hold-and-review queues stop the money
- How a query over transfers finds fan-out to mule accounts

## What you will build

Risk signals (velocity per account and device, new device, impossible travel) scored for each synthetic login; limits on new payees; a hold-and-review queue for risky transfers that an approver releases or blocks; a Neon query that finds fan-out to many wallets; Sentinel's sweep using all of these; and a replay of a synthetic takeover from thousands of addresses.

## Key concepts

- **Account takeover:** an attacker signing in as a real customer, often with stolen or guessed passwords
- **Velocity limit:** a cap on how many attempts or transfers happen in a time window
- **Impossible travel:** two sign-ins from places too far apart for the time between them
- **Money mule:** an account that receives stolen money and passes it on
- **Fan-out:** money from one or a few accounts spreading quickly to many

## Prerequisites

- [Step 28](../step-28-otp-done-right/README.md) finished and tagged `step-28-done`.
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

Replaying the synthetic takeover, Sentinel raises a case within minutes, the risky transfers land in the hold queue before any money leaves, and the fan-out query names the synthetic mule accounts; and normal customers in the same replay aren't blocked.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| The risk signals and hold queue | TypeScript on the Agent Factory Stack |
| The fan-out query | SQL on Neon under row-level security |
| Replay | synthetic log files fed to your own detector |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- No traffic from many addresses is ever sent: the takeover is a synthetic log replayed into your own detector.
- All accounts, wallets and transfers are synthetic.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 29 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-29-account-takeover-and-money-mules/README.md first. Start step-29-account-takeover-and-money-mules/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How long does a new payee wait, and which transfers go to hold-and-review?** Decide the new-payee wait and the rules that send a transfer to review (amount, new device, new payee, velocity). The sharp question: how many honest customers does your rule delay each day, and is that acceptable? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 29 in the Decisions table of step-29-account-takeover-and-money-mules/NOTES.md. The question is: How long does a new payee wait, and which transfers go to hold-and-review? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Score every login with risk signals.

```text
Build risk signals in TypeScript for synthetic logins: attempts per account and per device in a window, new device, and impossible travel from synthetic locations. Give each login a score and a reason. Test it on sentinel/test/samples/logins-normal.jsonl and show me the highest-scoring normal logins, so we can tune before the attack.
```

**4.** Limit new payees and hold risky transfers.

```text
Add the new-payee wait from my design call and a hold-and-review queue: transfers that match my rules wait for an approver, who releases or blocks them, with the reason shown. Write tests for a normal transfer passing, a risky one held, and a block.
```

**5.** Write the money-mule query.

```text
Write a Neon query, run under row-level security, that finds money moving from a few accounts to many new payees or wallets in a short window, and returns the receiving accounts ranked. Test it on the synthetic transfers and explain each part.
```

**6.** Replay a takeover from thousands of addresses.

```text
Replay sentinel/test/samples/takeover-replay.jsonl (a synthetic log of logins from thousands of addresses followed by fast transfers) into Sentinel. Show me, with times: when the first case was raised, how many transfers were held before leaving, and which mule accounts the query found. Then show how many normal customers in the replay were held by mistake.
```

**7.** Tune and detect.

```text
Tune the thresholds to cut the honest customers held without missing the takeover, within my design call. Add detection rules for the takeover pattern and the fan-out, each mapped to ATT&CK, and record the before-and-after in FINDINGS.md.
```

**8. Go further (optional, not graded).** Build the login risk scorer in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/risk: it reads the synthetic login log as a stream and scores each login with the same signals as my TypeScript code (velocity per account and device, new device, impossible travel), giving a reason for each score. Run both on sentinel/test/samples/takeover-replay.jsonl. Show me that the scores match, and compare time and memory. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI versus AI drill.** Raider replays a takeover from thousands of addresses; Sentinel holds the money.

```text
Approve this drill: Raider generates a new synthetic takeover log that the test set doesn't have, with different timings and amounts, and replays it into Sentinel. Show me time to detect, time to hold, money held versus money that would have left, and the mules found. Record it in NOTES.md.
```

**10. AI-closed check.** Read a page of synthetic login and transfer events with AI closed and point out the takeover and the first mule account. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**11. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-29-account-takeover-and-money-mules. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**12. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-29-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Risk signals with scores and reasons
- New-payee limits and the hold queue with tests
- The fan-out query and its results
- The takeover replay: time to case, transfers held, mules found, honest customers held
- Tuned thresholds and detection rules

## Testing targets

- The takeover replay raises a case within minutes and holds risky transfers before money leaves.
- The fan-out query names the synthetic mule accounts.
- Honest customers held stays within your design call.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Give me one account's activity at a time and ask me whether it is a customer, a thief or a mule. Then ask me what I do to an honest customer whom I stop by mistake. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-29.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other four stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: A wallet for island travellers

> Kymata Lines, a ferry company in Piraeus, Greece, has a travel wallet. Passengers load money, buy tickets and send money to other wallets. An AI Worker scores each sign-in and each transfer. A risky transfer is held until Rena or Stavros releases or blocks it.
>
> The team tests its rules on made-up logs. The test month copies March. In July and August, Kymata has twice as many transfers on a normal day as in March. Every evening, a hired firm also tests the sign-in page from many addresses. It uses only test wallets, which hold no money. Their numbers start with T, and customers' numbers start with K.
>
> ```text
> warnings "nobody can travel so fast", last month
>                                  warnings   thefts
> ship's address,  known device       1,380        0
> ship's address,  new device            24        9
> other address,   known device          60        0
> other address,   new device            16        5
> ```
>
> **Constraints**
>
> 1. Rena and Stavros can review 60 held transfers a day between them, in every season. A held transfer must be answered the same day.
> 2. A rule must catch at least 45 of the 50 thefts in the test month.
> 3. On each ship, all passengers share one internet address. It is registered in Piraeus, wherever the ship is.
> 4. A wallet is locked after ten wrong passwords in a row, until its owner calls.

**1.** Between 20:00 and 21:00, four groups of sign-ins stand out:

```text
group  sign-ins  addresses  wallets   known device  right password
P          640          1   610 (K)            3 %             5 %
Q          640        640   640 (T)            0 %             5 %
R          640          3     1 (K)            0 %             0 %
S          640         70    64 (K)          100 %            99 %
```

For which group should the Worker open a case first? *Choose one.*

- **A.** P
- **B.** Q
- **C.** S
- **D.** R

**2.** The team tries four rules on the test month:

```text
hold a transfer when ...                      held per day   thefts caught
1  the payee is new                                  450       50 of 50
2  the device is new                                  44       49 of 50
3  the device and the payee are new                   28       47 of 50
4  as 3, and the amount is over 300 euros              9       31 of 50
```

Which rule should run all year? *Choose one.*

- **A.** Rule 3 (both new)
- **B.** Rule 1 (new payee)
- **C.** Rule 2 (new device)
- **D.** Rule 4 (both new, amount)

**3.** Another signal compares the places of two sign-ins, and warns when nobody could travel so fast. Rena and Stavros complain about too many false warnings. What should the team change? *Choose one.*

- **A.** Leave out the addresses of the ships
- **B.** Switch it off, and rely on the other signals
- **C.** Let it warn only when the device is new
- **D.** Let it warn only above the speed of a plane

#### Case 2: Three hops from the market

> Inzira Pay in Huye, Rwanda, runs phone wallets for market traders. An AI Worker follows the money after a theft. It proposes to pause a wallet, and Solange, who leads the fraud team, decides at any hour. The server runs in the cloud, and its log uses UTC. Huye is two hours ahead of UTC.
>
> Ubumwe Savings, another company, uses the same platform. Some transfers go from one company's wallets to the other's.
>
> **Constraints**
>
> 1. Money that has left for a bank or was drawn as cash can't be called back.
> 2. In its first five days, a wallet can only receive money. Until day 30, a transfer to a bank waits for one hour, and then leaves by itself.
> 3. By contract, staff and tools see only their own company's wallets. There is one exception: a fraud lead may see how much money is left in a partner's wallet that has received stolen money. Ubumwe's fraud team can be phoned from 08:00 to 17:00.

**4.** Six traders report thefts of 1,900,000 francs in all. The money went to wallet K1. The Worker finds:

```text
wallet  opened       in today                 out today                balance
K1      9 days ago   6 wallets, 1,900,000     21 wallets, 1,899,000      1,000
K2      4 days ago   K1, 640,000              nothing yet              640,000
K3      3 weeks ago  K1, 410,000              nothing yet              410,000
K4      2 years ago  48 wallets, 710,000      nothing yet              710,000
```

Which wallet should the Worker propose to pause first? *Choose one.*

- **A.** K1
- **B.** K4
- **C.** K3
- **D.** K2

**5.** It is 23:05 in Huye. The Worker sees that wallet K7, opened six days ago, has ordered a transfer of stolen money to a bank. The server's log gives the time of the order as 20:35. What should the Worker do? *Choose one.*

- **A.** Wake Solange now, as half an hour is left
- **B.** Pause K7 itself, and tell Solange afterwards
- **C.** File it for the morning, as the transfer waits
- **D.** File it for the morning, as the money is gone

**6.** At 21:00, Solange sees that K1 also sent 559,000 francs to three wallets at Ubumwe Savings. In Inzira's data, the trail ends there. How should Solange find out tonight if the money is still there? *Choose one.*

- **A.** With a phone call to Ubumwe's team, and the three transfer numbers
- **B.** With a tool that shows them only what these three wallets hold
- **C.** With one search without the company filter, which they approve
- **D.** With a search by the Worker, which serves Ubumwe as well

#### Single questions

**7.** A pawnshop chain in Solo, Indonesia, has a model that scores sign-ins. A device counts as known seven days after its first sign-in, and then adds nothing to the score. In four thefts, the thief signed in once a week for two months from their own phone. They only looked at the balance, and then took everything. Which change closes this gap? *Choose one.*

- **A.** Count a device as known after thirty days, instead of seven
- **B.** Open a case at a lower score than the team uses today
- **C.** Train the model again each week on the newest sign-ins
- **D.** Count a device as known once the owner's older one confirms it

**8.** A theatre group in Patras sells tickets online, and customers keep money in their accounts. About 100,000 sign-ins come in each day, and 20 of them are thieves. A model finds 95 percent of the thieves. It also warns about 1 percent of the honest sign-ins. An analyst is new to these warnings. What should the page tell them about one warning? *Choose one.*

- **A.** About 1 in 100 such warnings is a mistake
- **B.** About 95 in 100 such warnings are about a thief
- **C.** About 1 in 5,000 such warnings is about a thief
- **D.** About 2 in 100 such warnings are about a thief

**9.** A hotel club in Lombok lets guests turn points into gift cards. The AI Worker wants to ask a guest if an order is really theirs:

```text
09:08  password reset through a link sent to the guest's e-mail
09:10  sign-in, new device
09:11  "sign out all other devices"
09:15  phone number changed
09:20  order: gift cards for 90,000 points, on hold
```

Which way should the Worker use? *Choose one.*

- **A.** A call to the phone number on the account now
- **B.** A call to the phone number from before 09:15
- **C.** A message inside the app, on every device
- **D.** A mail to the address used for the reset link

**10.** A money transfer shop in Kigali holds each transfer over 500,000 francs. In a test, a "thief" sends 12 transfers of 480,000 from one account in nine minutes, to 12 old wallets. On Fridays, builders pay up to 40 workers in a few minutes, with about 20,000 each. The two reviewers are busy already. Which extra rule fits best? *Choose one.*

- **A.** Hold each transfer over 400,000, not over 500,000
- **B.** Hold when one account sends over ten times in an hour
- **C.** Hold when an account sends over a million in an hour
- **D.** Hold each transfer to a wallet opened this month

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** In P, somebody tries 610 customers' wallets from unknown devices, and 32 passwords were right. Passengers on a ship would come from their own phones, with the right passwords. (B) looks like the more careful thief, with one try from each address. But these are test wallets, and the firm's test runs every evening. (C) is a lot for 64 wallets, but it comes from their own devices with the right passwords. (D) is a loud attack on one wallet, but that wallet has been locked since the tenth try (constraint 4). *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**2. A.** In summer the number of holds doubles. Rule 3 then holds 56 a day, which two people can review, and it catches 47 thefts (constraints 1 and 2). (B) catches everything, but nobody can review 450 transfers, or 900 in summer. (C) is better in March. In July it holds 88 a day, and 28 of them would get no answer. (D) is the easiest to review, but it misses 19 of 50 thefts. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**3. C.** All 14 thefts came from new devices. With this change, 40 warnings are left of 1,480, and no theft is lost. (A) also removes most of the false warnings. But 9 of the 14 thefts came through a ship's address, and they would be missed. (B) stops the noise, and gives up a signal that is right in 14 of 40 cases when the device is new. (D) is a good limit for real distances. But a ship's address says Piraeus while the ship is in Crete, and that jump takes no time at all. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**4. C.** The 410,000 francs in K3 came from K1, and they can leave at any moment as cash (constraint 1). K2 holds more, but it can't send anything yet (constraint 2). (A) shows the clearest pattern of a mule, but only 1,000 francs are left in it. (B) holds the most money, from many people. That looks like a trader on a market day, and nothing came from K1. (D) holds more of the stolen money. But it is four days old, and can only receive until its fifth day is over. It can be second. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**5. A.** 20:35 UTC is 22:35 in Huye. The wallet is six days old, so the transfer waits until 23:35 (constraint 2), and only Solange can stop it. (B) would save the money, but the Worker may only propose. Solange can be reached at any hour. (C) forgets that the wait ends by itself after an hour, and nobody has to say yes. (D) reads the log's time as Huye time. Then the money would have left at 21:35. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Instructions](#instructions)

**6. B.** The contract lets a fraud lead see this one fact in a partner's data (constraint 3). A tool that returns nothing else keeps to it. (A) is a good way that shows no data at all. But nobody at Ubumwe answers before 08:00. (C) has a person's yes, but it opens all of Ubumwe's rows. The exception covers three balances. (D) would use its access for one company to help the other. The Worker is not a fraud lead, and sees far more than a balance. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Step 11, Key concepts](../step-11-companies-people-and-records/README.md#key-concepts)

**7. D.** Time alone taught the system to trust the thief's phone. A yes from a device that the owner had before is something that the thief can't collect by waiting. (A) only makes the thief wait longer. These four waited for two months. (B) brings more cases about other people. The thief's phone added nothing to the score by then. (C) feeds the model still more of the thief's own quiet sign-ins as normal ones. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Step 25, Key concepts](../step-25-poisoned-memory-tools-and-models/README.md#key-concepts)

**8. D.** The model warns about 19 thieves and about 1,000 honest customers a day. 19 of 1,019 is a little under 2 percent. (A) mixes up two shares. One percent of the honest sign-ins get a warning, and these are nearly all of the warnings. (B) turns the number around. 95 percent of the thieves get a warning, but most warnings are not about thieves. (C) is the share of thieves among all sign-ins, before the model has looked at them. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Step 22, Key concepts](../step-22-detection-engineering/README.md#key-concepts)

**9. B.** The thief may be able to read the guest's mail, since the reset link worked. The old phone number is the one contact that nothing in this log puts in doubt. (A) may reach the thief. The number was changed only five minutes before the order. (C) reaches only devices that are signed in. After 09:11, that is the new one. (D) is the usual way. But the person who reset the password had opened that mailbox. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

**10. C.** The thief sends 5,760,000 francs in all. A builder's Friday comes to about 800,000, so only the thief passes a million. (A) catches this test, and more work comes to busy reviewers. The next thief simply sends 390,000 at a time. (B) catches the thief too, but it also stops every builder with more than ten workers. (D) is a good rule against new mule accounts. These 12 wallets are old. *PCCD-F Paper S, Domain 3 (SecAI+ 3: AI-assisted security).* *Read:* [Key concepts](#key-concepts)

</details>

## Submission checklist

- [ ] **Signals:** velocity, new device, impossible travel, scored with reasons.
- [ ] **Money:** new-payee limits and a hold-and-review queue.
- [ ] **Mules:** the fan-out query.
- [ ] **Replay:** a synthetic takeover caught, money held, honest customers counted.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-29-done` and pushed to your fork.

## References

- [Times of Islamabad: Bank of Khyber](https://timesofislamabad.com/18-12-2026/bank-of-khyber-hit-by-ai-driven-cyberattack-over-160-million-rupees-stolen/)
- [OWASP Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)

---

[← Step 28](../step-28-otp-done-right/README.md) · [Roadmap](../README.md#roadmap) · [Step 30 →](../step-30-the-inside-job/README.md)
