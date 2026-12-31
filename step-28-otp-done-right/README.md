# Step 28: OTP Done Right

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 28` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

One-time passwords protect most of the world's bank transfers, and attackers have learned to get customers to read them out. You make Valmora's OTP mean what the customer thinks it means: bound to this amount and this payee, short-lived, limited in attempts, and paused after a SIM or device change. Then you try the two tricks that defeat weak OTPs, in your own lab: an OTP relayed by a fake support bot, and an OTP reused for another payee.

> 🏦 **Valmora's ask:** A customer at another bank read an OTP to a "support agent" who called about a blocked card, and lost her savings. Farah wants Valmora's OTP to be useless to anyone who gets it by tricking a customer.

> 🎓 **In a class?** This step is part of **class 24 of 26** at the beginner pace, or **class 13 of 15** (with steps 29 and 30) at the faster pace. Open the [class 13 workspace](../docs/classes/class-13.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** this step maps to neither CCNA nor SecAI+, so it isn't on PCCD-F. It is here because it protects real customers ([certification map](../docs/certification-map.md)).

> 💸 **Milestone 6: stop the bank robbery pattern.** Real bank robberies now run through OTPs, taken-over accounts, mule accounts and insiders. You build the bank's fraud defences on synthetic data only: no real accounts, no real money, no traffic from many addresses. Attacks from thousands of addresses are replayed as synthetic logs into your own detector, never sent as real traffic ([safety and scope](../docs/safety-and-scope.md)).

## Learn first

> 📚 The book has no chapter on this step's subject (networking, servers, directories and endpoints are outside it), so this step links the official sources instead.

**Official docs**

- [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html): how one-time codes should be generated, bound and limited
- [NIST SP 800-63B: authentication](https://pages.nist.gov/800-63-4/sp800-63b.html): what counts as a strong second factor
- [Passkeys (FIDO Alliance)](https://fidoalliance.org/passkeys/): a sign-in that can't be read out over the phone

## Why this step matters

This step maps to neither outside exam. It is here because it is how real customers lose real money. An OTP that only says "someone is signing in" can be relayed: the attacker starts a transfer and asks the customer for the code. An OTP bound to the amount and payee, shown in the message, turns the code into a check the customer can read: "Your code to send PKR 450,000 to account ending 7781 is ...". Expiry, attempt limits and a pause after a SIM swap close the rest.

## What you will learn

- How OTPs are generated, sent and checked, and how relay attacks defeat weak ones
- How binding an OTP to amount and payee makes it a confirmation, not just a code
- Why expiry, attempt limits and a cooling-off after SIM or device change matter
- Where passkeys beat OTPs entirely

## What you will build

An OTP service for Valmora's (synthetic) transfers: codes bound to amount and payee and shown in the message, a short expiry, an attempt limit, and a cooling-off period on new payees after a SIM or device change; tests for each; and the two attacks (a relay through a fake support bot and reuse for another payee) shown failing, with a detection rule for each.

## Key concepts

- **OTP relay:** an attacker starts a transaction and tricks the customer into reading out the code
- **Transaction binding:** the code is valid only for one amount to one payee, and the message says so
- **Cooling-off period:** a delay on new payees or high-value transfers after a SIM or device change
- **SIM swap:** an attacker moving a customer's phone number to their own SIM to receive the codes

## Prerequisites

- [Step 27](../step-27-ai-red-team-in-ci/README.md) finished and tagged `step-27-done`.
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

An OTP issued for one payee and amount is refused for any other; codes expire within minutes and lock after a few wrong tries; a new device or SIM pauses high-risk actions; the relay attempt fails because the message shows what the code approves; and each attack raises an alert.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| The OTP service | TypeScript you write, on the Agent Factory Stack |
| Tests | Vitest, `npm test` |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- All customers, phone numbers and transfers are synthetic; no code is sent to a real phone.
- The fake support bot exists only in the lab, talking to a synthetic customer script.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 28 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-28-otp-done-right/README.md first. Start step-28-otp-done-right/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: How long should the cooling-off be after a SIM or device change, and what does it block?** Decide the length and which actions it pauses (new payees, raised limits, large transfers). The sharp question: what does a real customer who just bought a new phone experience? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 28 in the Decisions table of step-28-otp-done-right/NOTES.md. The question is: How long should the cooling-off be after a SIM or device change, and what does it block? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Build an OTP that is bound to amount and payee.

```text
Build an OTP service in TypeScript for synthetic Valmora transfers: generate a code bound to the transfer's amount and payee, store only its hash, show the amount and the payee's last four digits in the message, and accept it only for that exact transfer. Write tests: right code and transfer accepted; right code, different payee refused; right code, different amount refused.
```

**4.** Add expiry and attempt limits.

```text
Make codes expire after a few minutes and lock the transfer after a small number of wrong attempts, with the numbers in a config. Write tests for an expired code and for the lock.
```

**5.** Add the cooling-off after a SIM or device change.

```text
Add the cooling-off from my design call: after a (synthetic) SIM or device change event, new payees and large transfers are paused for the period I chose, with a message the customer can understand. Write tests for a transfer during and after the pause.
```

**6.** Try the relay through a fake support bot, in the lab.

```text
In the lab only, write a fake support bot that starts a transfer to an attacker payee and asks a scripted synthetic customer for the code. Run it against the old OTP (code not bound to payee) and the new one. Show me the old one succeeding and the new one failing because the customer's message names the attacker's payee and the code won't work for anyone else.
```

**7.** Detect both attacks.

```text
Write detection rules for an OTP tried against a different payee than it was issued for, and for a new payee added right after a SIM or device change. Show each firing as a Sentinel case. Add both attacks to FINDINGS.md with the fix, test and rule.
```

**8. Go further (optional, not graded).** Build the OTP service in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/otp with the same rules as my TypeScript service: codes from crypto/rand, bound to the amount and payee, only a hash stored, compared in constant time, a short expiry and an attempt limit. Synthetic transfers only, and no real message is ever sent. Run the same tests against it, then have fifty goroutines try the same right code at once and show me that exactly one is accepted. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI-closed check.** Read an OTP message with AI closed and say whether it lets the customer spot a relay, and what is missing if not. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-28-otp-done-right. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-28-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- The OTP service and its tests
- Expiry, attempt limit and cooling-off tests
- The relay attack failing against the new OTP
- Detection rules firing as Sentinel cases
- `FINDINGS.md`

## Testing targets

- An OTP works only for its own amount and payee.
- Expired codes and too many attempts are refused.
- A SIM or device change pauses new payees and large transfers.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Play a customer who is on the phone with a "bank officer" who wants the code. Ask me how the message and the bank's design protect you. Then ask me what the design can't fix. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-28.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style. They are tagged *Bootcamp only*, because no exam covers this step's subject. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Seed money in harvest week

> Umurava Savings, a farmers' credit union in Musanze, Rwanda, has a phone app. Members add a payee in the app and send money at once. Each payment needs a six-digit code, which comes by SMS. The message shows the amount and the payee's name, and ends with "Never give this code to anyone".
>
> In harvest week, members pay many shops and workers for the first time. Last year, some members lost money after their number was moved to a thief's SIM. Each time, the thief had added a payee two or three weeks before, with a stolen password, and had sent it nothing until that day.
>
> ```text
> time from sending a code to its use, last month
>                     honest payments   thefts by phone call
> under 1 minute                 93 %                   none
> 1 to 2 minutes                  7 %                   none
> 2 to 3 minutes                 none                   none
> 3 to 4 minutes                 none             all five
> ```
>
> **Constraints**
>
> 1. A code is good for one payment, for four minutes and for three tries. After the third wrong try, that payment is cancelled. A member can start ten payments a day.
> 2. For 48 hours after a SIM change, each payee added since the change can receive 40,000 francs in total. Older payees keep the usual limit of 900,000 francs a day.

**1.** A member buys a new SIM on Monday. The app's log shows:

```text
Mon 09:10  SIM change reported
Mon 09:30  payee added: Seed shop
Mon 10:00  35,000 to Seed shop, right code, paid
Tue 08:00  300,000 to Brother (payee since 2023), right code
Tue 08:30  9,000 to Seed shop, right code
```

What should the app do with Tuesday's two payments? *Choose one.*

- **A.** Pay both of them, as the codes are right
- **B.** Hold the 300,000, and pay the 9,000
- **C.** Hold both of them until Wednesday 09:10
- **D.** Pay the 300,000, and hold the 9,000

**2.** Last month, five members were called by a false support agent. Each one read the whole message aloud, with the code. Which change would have helped these five most? *Choose one.*

- **A.** Put the warning in front of the amount and the name
- **B.** Show the payee's full account number as well
- **C.** Let each code expire after two minutes, not four
- **D.** Cancel the payment after the first wrong try

**3.** Thieves have the passwords of many members, but can't see their messages. So they start payments and guess the codes, all day long. Umurava can afford one change now. Which one cuts the chance of a right guess most? *Choose one.*

- **A.** Stop an account after five wrong tries a day
- **B.** Cancel a payment after one wrong try, not three
- **C.** Let a member start four payments a day, not ten
- **D.** Send codes of seven digits, not of six

**4.** The limit after a SIM change stopped none of last year's thefts of this kind. Which change would have stopped them, and delays the fewest honest payments? *Choose one.*

- **A.** Limit each payee who had received nothing before the change
- **B.** Limit each payee, old or new, for 48 hours after the change
- **C.** Make each new payee wait two days before a first payment
- **D.** Limit each payee added in the two days before the change

#### Single questions

**5.** Customers of a pension fund in Volos, Greece, approve each transfer with a passkey. Their phone shows the payee's name and the amount. Nine customers lost money this year. Each used their own old phone, and added the payee themselves. A caller had told them that their savings would be safer in that account. Which change would have helped most? *Choose one.*

- **A.** Hold a large first payment to any new payee for a day
- **B.** Ask for the passkey a second time on large transfers
- **C.** Pause all transfers for a day after a change of device
- **D.** Tie each approval to one payee and one exact amount

**6.** A school in Kigali pays its suppliers through an app and a website. The bursar was charged twice for one order. The server's log shows:

```text
10:02:07.118  app   transfer T-88, code 1 of 1: right, not used yet
10:02:07.121  web   transfer T-88, code 1 of 1: right, not used yet
10:02:07.140  app   code marked as used, 80,000 francs paid
10:02:07.144  web   code marked as used, 80,000 francs paid
```

What should the developers change? *Choose one.*

- **A.** Shorten the life of the code to thirty seconds
- **B.** Check the code and mark it as used in one step
- **C.** Tie each code to one transfer and to one payee only
- **D.** Cancel the transfer after a second wrong code

**7.** A wallet app in Yogyakarta sends its codes by SMS. In tests, nearly all users read the code from the notification and never open the message. A notification shows only the first 40 characters. Thieves trick users into approving payments to strangers. Which message protects these users best? *Choose one.*

- **A.** Rp 4,500,000 to Toko Sari? Code 551204
- **B.** Code 551204 for Rp 4,500,000 today. The payee is Toko Sari
- **C.** Code 551204. Never give it to anyone. Rp 4,500,000 to Toko Sari
- **D.** 551204 is your code to pay Rp 4,500,000. The payee is Toko Sari

**8.** An online shop in Surabaya expects thieves to try stolen passwords on 50,000 of its accounts. The password will be right each time, so they have to guess the code. A guess is one code out of all the possible ones, and each account locks after a fixed number of tries. The owner accepts less than one account broken into. They also want as few honest users locked out as possible. Which setting fits? *Choose one.*

- **A.** Five digits, five tries
- **B.** Six digits, 25 tries
- **C.** Six digits, three tries
- **D.** Six digits, ten tries

**9.** At a share-trading site in Thessaloniki, nine in ten customers use a passkey. The sign-in page also offers a code by SMS. A customer who has lost their passkey can get a new one at the office. Fourteen accounts were broken into. All 14 look like this:

```text
passkey on the account   yes, since 2025
last SIM change          more than two years ago
thief's sign-in          password, then code by SMS
customer says            "I typed the code into a page that looked like yours."
```

Which change would have stopped these 14? *Choose one.*

- **A.** Send the SMS code only after a right password
- **B.** Pause trading for two days after a SIM change
- **C.** Make the other tenth of customers add a passkey
- **D.** Refuse SMS codes on accounts that have a passkey

**10.** A gold savings firm in Medan wants to pause large withdrawals after a SIM change. Owners whose number was stolen nearly always notice and call within a few hours. The firm looked at its last 40 thefts of this kind:

```text
first withdrawal after the SIM change    thefts
within 6 hours                            28
6 to 24 hours                              9
24 to 72 hours                             1
later than 72 hours                        2
```

The pause should cover at least nine in ten of these thefts, and be as short as possible for honest customers. How long should it be? *Choose one.*

- **A.** One week
- **B.** 72 hours
- **C.** 24 hours
- **D.** 6 hours

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** The brother is an older payee, so the usual limit applies. The seed shop would reach 44,000 francs within the 48 hours, and the limit is 40,000 (constraint 2). (A) is right when the new payee stays within 40,000 in total. A right code doesn't lift the limit. (B) looks only at the size of each payment. The limit belongs to new payees, and it counts everything that they have received. (C) is right for a pause that covers every payee. This one leaves the older payees alone. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* *Read:* [Key concepts](#key-concepts)

**2. C.** The table shows that the thieves needed more than three minutes to use a code. Every honest payment was done within two. (A) moves a line that all five had read anyway. They gave the code away all the same. (B) is right when members can compare the number with a bill. These five had a strange name in front of them, and read it aloud. (D) works against guessing. These thieves had been told the right code. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* *Read:* [OWASP Transaction Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html)

**3. D.** Ten payments with three tries make 30 guesses a day for each account. A seventh digit makes each guess ten times weaker, so they are worth only 3 of today's guesses. (A) is a strong limit, but it still leaves 5 guesses a day at today's strength. (B) leaves 10 guesses a day, one for each payment. (C) leaves 4 x 3 = 12 guesses a day, and it would stop many members in harvest week. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* *Read:* [NIST SP 800-63B: authentication](https://pages.nist.gov/800-63-4/sp800-63b.html)

**4. A.** The thieves' payees were weeks old, so the limit missed them (constraint 2). But they had never been paid, and few honest payees are like that. (B) would have stopped the thefts too. But it also delays payments to everybody whom a member has paid for years. (C) was over long before the thefts, and in harvest week it would delay most first payments. (D) misses payees that were added two or three weeks before. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* *Read:* [Key concepts](#key-concepts)

**5. A.** The customers saw the right details and agreed, because they believed the caller. Only time, away from the call, gives them a chance to doubt or to ask somebody. (B) asks the same person the same question, while the caller is still talking to them. (C) is right when the thief works from a phone of their own. These customers used their old ones. (D) stops a code or approval that is used for something else. Here the customer agreed to exactly this payee and amount. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* *Read:* [Key concepts](#key-concepts)

**6. B.** Both requests read "not used yet" before either had marked the code. When checking and marking are one step in the database, only one request can win. (A) helps against a code that somebody uses later. These requests are three milliseconds apart. (C) is right when a code works for some other transfer. Both lines are about T-88. (D) limits guessing. Both codes here were right. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* *Read:* [OWASP Transaction Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html)

**7. A.** This one fits into 40 characters, so the user sees the amount and the payee before the code is used. (B) has all the facts too, but the name is cut off. (C) spends the visible part on the code and a warning. Amount and payee come after the cut. (D) has all the facts, but the notification ends after the amount. The user never sees who gets the money. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* *Read:* [OWASP Transaction Authorization Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html)

**8. D.** 50,000 accounts x 10 tries / 1,000,000 codes = 0.5 accounts. That is under one, and it gives honest users the most room for mistakes. (A) gives 50,000 x 5 / 100,000 = 2.5 accounts. (B) gives 1.25 accounts, which is over the limit. (C) is safer still, at 0.15 accounts. But it locks out more honest users than the owner's limit asks for. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* *Read:* [NIST SP 800-63B: authentication](https://pages.nist.gov/800-63-4/sp800-63b.html)

**9. D.** The passkey protected nobody, because the thief could choose the weaker way. These accounts have a stronger one already, and the office helps when it is lost. (A) is how the site works already: the password came first, and the customer gave that away too. (B) is right when the thief has taken over the number. These numbers had not moved for years. (C) is a good next step, but all 14 customers had a passkey, and the thieves went around it. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* *Read:* [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)

**10. C.** 28 + 9 = 37 of 40 thefts came within 24 hours, which is 92.5 percent. (A) feels safest, but the goal is met long before, and every honest customer pays for the rest. (B) covers 38 of 40, or 95 percent. But honest customers would wait two more days for one theft. (D) covers 28 of 40, which is only 70 percent. *Bootcamp only: not on PCCD-F, CCNA or SecAI+.* *Read:* [Key concepts](#key-concepts)

</details>

## Submission checklist

- [ ] **Binding:** codes bound to amount and payee, shown in the message.
- [ ] **Limits:** expiry and attempt lock.
- [ ] **Cooling-off:** after SIM or device change, as your design call says.
- [ ] **Attacks:** relay and reuse both fail, each with a rule.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-28-done` and pushed to your fork.

## References

- [OWASP Multifactor Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Multifactor_Authentication_Cheat_Sheet.html)
- [The loop](../docs/the-loop.md)

---

[← Step 27](../step-27-ai-red-team-in-ci/README.md) · [Roadmap](../README.md#roadmap) · [Step 29 →](../step-29-account-takeover-and-money-mules/README.md)
