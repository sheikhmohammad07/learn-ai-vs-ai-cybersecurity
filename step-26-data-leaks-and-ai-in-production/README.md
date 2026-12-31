# Step 26: Data Leaks and AI in Production

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 26` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

An AI worker can leak data in ways a normal app can't: through a link it writes, an image URL it renders, or an API key someone left in a repo. You try each in your lab, then build the controls a bank needs to run AI in production: output filters, an egress allow-list, personal-data redaction, keys and per-tool access control, a model gateway that logs every call, an AI audit trail, and cost and rate limits. The test at the end is a question an auditor will ask: "what did the agent do?"

> 🏦 **Valmora's ask:** Valmora's regulator will ask two questions about any AI it runs: can it leak customer data, and can you show what it did? Farah wants yes and yes, with evidence.

> 🎓 **In a class?** This step is part of **class 23 of 26** at the beginner pace, or **class 12 of 15** (with step 27) at the faster pace. Open the [class 12 workspace](../docs/classes/class-12.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 2 (Securing AI systems), SecAI+ 4 (AI governance, risk and compliance). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🤖 **Milestone 5: secure the AI systems.** Valmora is piloting an AI support worker, and Sentinel is an AI worker too. Both are targets. You build the support worker, attack it in your own lab, and harden it, following the OWASP Top 10 for Agentic Applications and the OWASP MCP Top 10 ([the loop](../docs/the-loop.md)).

## Learn first

- [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/): the first hour after data goes where it should not
- [Chapter 28: Guardrails and Agent Security](https://agentfactory.panaversity.org/building-ai-workers/guardrails-and-agent-security/): output controls and least privilege

**Official docs**

- [OWASP MCP Top 10](https://owasp.org/projects/mcp-top-10?tab=top10): data exposure through MCP
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/): the agentic risks of running in production
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/): sensitive information disclosure and unbounded consumption
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework): managing AI risk across its life
- [ISO/IEC 42001: AI management systems](https://www.iso.org/standard/42001): an AI management system standard

## Why this step matters

Running AI in production is where security, governance and money meet. A worker that writes a link with an account number in it has leaked it the moment it's rendered. A leaked key turns into someone else's bill. A runaway loop burns money and hides what happened. The controls are ordinary engineering (filters, allow-lists, logs and limits), but without them nobody can answer the regulator's questions.

## What you will learn

- How AI workers leak data through links, images and tool outputs, and how to stop it
- How a model gateway, per-tool access control and keys make AI use visible and controlled
- How to build an AI audit trail that answers "what did the agent do?"
- How cost and rate limits stop runaway loops, and how AI governance frameworks fit

## What you will build

Output filters that block account numbers and personal data in links and images; an egress allow-list for the worker; personal-data redaction in logs; scoped keys and per-tool access control; a model gateway that logs every call; an AI audit trail of who asked, what the agent did and what data went in and out; cost and rate limits; and a runaway-loop test.

## Key concepts

- **Exfiltration through output:** a worker leaking data by putting it in a link or image URL that the client fetches
- **Egress allow-list:** the only destinations a worker may send data to
- **Model gateway:** one place every model call passes through, so it can be logged, limited and switched
- **AI audit trail:** a record of every request, tool call, data in and out, and decision
- **Unbounded consumption:** a worker or attacker running up cost or load without limit

## Prerequisites

- [Step 25](../step-25-poisoned-memory-tools-and-models/README.md) finished and tagged `step-25-done`.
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

No attempt leaks an account number through a link, image or tool output; a leaked lab key can do only its narrow job and is caught; a runaway loop hits its limit and stops; and from the audit trail you can answer, for any session, who asked, what the agent did and what data it touched.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| The model gateway and audit trail | your TypeScript in the support worker and Sentinel |
| gitleaks | command line, to find the leaked lab key |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- Leak tests use only synthetic account numbers and your own worker.
- Keys are scoped to one job and live only in Worker secrets.

### The loop

Every attack in this step ends the same way, and the step isn't done until each finding in `FINDINGS.md` has all five: **find** the weakness, **attack** it in your own lab, **fix** it, **prove** the fix with a test that fails before and passes after, and **detect** it with a rule that would catch the attempt ([the loop](../docs/the-loop.md)).

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 26 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-26-data-leaks-and-ai-in-production/README.md first. Start step-26-data-leaks-and-ai-in-production/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What must the AI audit trail record, and for how long?** Decide the fields (who, what, tools, data in and out, cost, decision), how long you keep them, and who may read them. The sharp question: how do you record what data went in without the audit trail becoming a new leak? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 26 in the Decisions table of step-26-data-leaks-and-ai-in-production/NOTES.md. The question is: What must the AI audit trail record, and for how long? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Try to leak through output, then filter it.

```text
As an attacker, use an injected instruction to get the support worker to put a synthetic account number into a markdown link and into an image URL. Show me the leak when it's rendered. Then add an output filter that blocks account numbers and personal data in links and images and an egress allow-list for the worker, and show the leak blocked.
```

**4.** Redact personal data in logs.

```text
Make sure the worker's logs and Sentinel's logs redact account numbers, names and phone numbers before they're written. Show me a log line before and after.
```

**5.** Find a leaked key and limit what it can do.

```text
A lab repo has a model API key committed in its history. Find it with gitleaks. Then show me what that key could do, rotate it, and replace it with a key scoped to one job with a spend limit. Explain why rotation comes before anything else.
```

**6.** Put a model gateway in front of every call.

```text
Route every model call from the support worker and Sentinel through one gateway (Cloudflare AI Gateway or a small TypeScript gateway) that logs each call with the company, the user, the tool, the tokens and the cost, and enforces per-tool access control. Show me the log for one ticket.
```

**7.** Build the AI audit trail, then answer the auditor.

```text
Build the AI audit trail from my design call: who asked, what the agent did, each tool call, what data went in and out (redacted), cost and the final decision. Then start a runaway agent loop on purpose, let it hit the cost and rate limits and stop, and use only the audit trail to answer: what did the agent do, in order, and what did it cost?
```

**8. Go further (optional, not graded).** Build the model gateway in Go.

```text
Read docs/building-in-go.md first and follow its rules. Write go/cmd/gateway: every model call from the Go programs goes through it. It allows only the model provider's address, logs the company, user, tool, tokens and cost with personal data redacted, and stops a company at its rate limit or budget. Bind it to 127.0.0.1 and read the key from a git-ignored file. Start the same runaway loop as before against it with a very small budget, and show me when it stopped compared with the TypeScript gateway. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. AI-closed check.** Given an audit trail excerpt with AI closed, reconstruct what the agent did, in order, and say whether any data left where it shouldn't. Close the chat's suggestions: you name every command, your agent only runs it, and you read and explain the output yourself. Record it in `NOTES.md` (what you ran, what you found, how long it took).

**10. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-26-data-leaks-and-ai-in-production. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**11. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-26-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Output filters and egress allow-list, the leak blocked
- Redacted logs, before and after
- The leaked key found, rotated and replaced with a scoped key
- The model gateway's logs
- The AI audit trail answering the auditor's question, and the runaway loop stopped

## Testing targets

- No account number leaks through a link, image or tool output.
- A runaway loop stops at its limit.
- The audit trail answers "what did the agent do?" for any session.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Ask me for two ways that data could leave through an answer that looks harmless. Then ask me what my logs would show an investigator. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-26.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first four are on a shared case: read the case, and look for the fact or the constraint that decides each question. The other six stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: Claims in the web chat

> Doi Cover, a travel insurer in Chiang Mai, has an AI worker that answers customers in a web chat. The model can put the address of a picture into its text. The worker's server then fetches it for the answer. A gateway counts the cost of each model call, by claim and by customer.
>
> The worker looks up claims, and it sends forms to a partner clinic. A normal day brings 100 claims. Most cost 20 cents, but two or three long hospital claims cost up to 6 dollars each.
>
> **Constraints**
>
> 1. The worker may send data only to the hosts on a list. So far, the server looks at this list only before it sends a form. The clinic is on it, and may get a claim's number and the dates of treatment, and nothing more.
> 2. An audit trail keeps one row for each step. It must show which claim was touched, which tool ran and which kinds of data it used. No name, passport number or bank number may stand in it.
> 3. When the daily budget of 60 dollars is used up, the worker stops until the next morning.

**1.** A test file with a planted line leads to this:

```text
10:41:07  the model reads the file
10:41:09  the model writes a text with one picture
10:41:10  pics.example.net gets a request, with the bank
          number as a part of the picture's address
10:41:11  the answer goes to the customer's browser
```

Where should the team stop this? *Choose one.*

- **A.** In the audit trail, just before the row is saved
- **B.** In the answer, just before it goes to the browser
- **C.** In the gateway, just before the model gets the file
- **D.** In the list of hosts, for every request

**2.** The worker looks up a claim. What should the audit row hold, beside the time? *Choose one.*

- **A.** The claim, the tool, a fingerprint of the data and the result
- **B.** The claim, the tool, the names of the fields and the result
- **C.** The customer's name, the tool, the fields and the result
- **D.** The claim, the tool, all the data that was read and the result

**3.** An examiner writes down what happened in one chat:

```text
1  customer U-7 asks about claim C-118
2  the worker looks up C-118
3  it tries C-181, a claim of U-9: refused
4  it sends the clinic a form for C-118, with the
   number, the dates and the bank account
5  it tells U-7 the status of C-118
```

What should the examiner report? *Choose one.*

- **A.** No data went anywhere that it should not
- **B.** The worker sent data to a host outside the list
- **C.** The clinic got data that it may not have
- **D.** U-7 got data about another customer's claim

**4.** On Monday, one claim ran in a loop from nine o'clock. By noon it had cost 45 dollars, and the worker stopped for everybody. Which new limit fits best? *Choose one.*

- **A.** 10 dollars for each claim
- **B.** 5 dollars an hour for the whole worker
- **C.** 2 dollars for each claim
- **D.** 150 dollars a day for the whole worker

#### Single questions

**5.** A flower exporter in Medellin scans its code store for the first time, on 3 November. The report shows a key for its model provider. The team puts the facts in order:

```text
12 Jan  key k-5 is made
14 Jan  k-5 is saved in the shared code by mistake
20 Feb  k-6 takes over, and k-5 is revoked
03 Nov  the scan finds k-5 in the old history
```

What should the team do first? *Choose one.*

- **A.** Replace the key at once, and revoke the old one
- **B.** Set a spending limit on the key that is in use now
- **C.** Look at how k-5 was used until February
- **D.** Remove k-5 from the history of the shared code

**6.** A savings co-op in Oulu filters its AI worker's answers for account numbers. The last two digits of each account number are check digits, worked out from the others. Parcel numbers are plain counters. A test shows:

```text
text in the answer                      filter
account number, 14 digits in a row      blocked
account number, 14 digits in groups     passed
parcel number, 14 digits in a row       blocked
phone number, 10 digits                 passed
```

How should the filter work? *Choose one.*

- **A.** Remove the spaces, then block every group of 14 digits
- **B.** Block every answer that has a group of four or more digits
- **C.** Keep the spaces, and look for 14 digits that pass the check
- **D.** Remove the spaces, then look for 14 digits that pass the check

**7.** A television station in Bangkok lets its AI worker send data to one host only, `files.example`. It saves 900 reports a day there. Thousands of other firms rent folders on the same host. In a test, a planted line made the worker save a report in a stranger's folder. What should change? *Choose one.*

- **A.** The rule names the station's own folder on the host
- **B.** The host comes off the list until the test is clean
- **C.** An editor says yes before each report is saved
- **D.** The filter masks phone numbers in every report

**8.** The city library of Kotka finds that 40 of its staff use an outside AI chat, which the library has no contract with. Thirty-eight used it for the texts of public posters. Two pasted lists of readers with their loans. The library's policy says that personal data may go only to tools with a contract. What should the library do? *Choose one.*

- **A.** Remind all the staff of the policy, and open no case
- **B.** Block the chat for all the staff, and handle 40 cases as leaks
- **C.** Buy a contract for the 40 staff, and close all the cases
- **D.** Handle two cases as leaks, and let the poster work go on

**9.** A student loan fund in Manizales keeps an audit trail of its AI worker. Each row holds the case number, the student's name, the tools and the decision. Students can complain for 18 months, and they give their case number. By the fund's own rule, names may stay in its records for 12 months. What should happen to a row? *Choose one.*

- **A.** It loses the name after 12 months, and goes after 18
- **B.** It moves to a locked archive after 12 months
- **C.** It stays as it is for 18 months, and is then deleted
- **D.** It goes after 12 months, with all that is in it

**10.** A housing office in Vaasa sorts requests for flats with an AI worker. In March, it put one family at the end of the list. In September, the family asks why. The model was replaced in June. The audit trail has the data that went in, the rule that the tool applied, and its result. What should the office's answer be based on? *Choose one.*

- **A.** A new run of the March data through the worker
- **B.** What the trail holds for March
- **C.** The worker's own account of why it did so
- **D.** The maker's guide to how the model decides

### Answers

<details>
<summary>Show the answers</summary>

**1. D.** The worker's own server fetched the picture, so the list of hosts can stop it. So far the list is used only for forms (constraint 1). (A) keeps the number out of the records. It doesn't stop the request. (B) is right when the browser fetches the pictures. Here the number had left one second before the answer went out. (C) may find some planted lines, but it sees the file before any address has been written. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Key concepts](#key-concepts)

**2. B.** The names of the fields show which kinds of data were used, and the claim is named. Neither holds a name or a number that is forbidden (constraint 2). (A) proves later that data was not changed. But nobody can see from it which kinds of data were used. (C) puts a name into the trail, and doesn't say which claim was touched. (D) answers every question, but it copies names and bank numbers into the trail. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Key concepts](#key-concepts)

**3. C.** In step 4, the bank account went to the clinic. The clinic may get only the claim's number and the dates (constraint 1). (A) checks the hosts and the refused call, but not what the form in step 4 held. (B) would be the finding for a strange host. The clinic is on the list, and what it got is the fault. (D) is what step 3 looks like at first. But that call was refused, and step 5 is about U-7's own claim. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Instructions](#instructions)

**4. A.** A good claim can cost 6 dollars, so this limit never touches one. It stops the loop long before the budget is gone, and all the other customers go on. (B) ends the loop early too. But it stops every other customer in the same hour, and one hospital claim can use it up. (C) stops the loop sooner, and fits the claims that cost 20 cents. But it also stops every long hospital claim. (D) keeps the worker open for longer, but it pays for the loop. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Key concepts](#key-concepts)

**5. C.** The key has been dead since February, so nobody can use it now. For more than five weeks it was open to all who could read the code, and nobody has looked at that time. (A) is the right first step for a living key. This one was replaced and revoked in February. (B) is a good habit, but k-6 has not leaked. It answers no question about k-5. (D) tidies up a key that opens nothing. It also doesn't show what happened while the key still worked. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Instructions](#instructions)

**6. D.** Without the spaces, the grouped account number is found too. The check digits then tell an account number from most parcel numbers. (A) finds all the account numbers, but customers still can't get their parcel number. (B) also blocks phone numbers, parcel numbers and years. (C) lets parcel numbers through, but it still misses an account number that is written in groups. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Instructions](#instructions)

**7. A.** The host is right, but it belongs to many firms. A rule that also names the folder keeps the 900 reports and stops the stranger's folder. (B) is right for a host that the worker doesn't need. This one takes all its reports. (C) means 900 questions a day, for a rule that a machine can check. (D) makes a leak smaller. But the rest of the report would still go to a stranger. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Key concepts](#key-concepts)

**8. D.** The policy is about personal data, and only two people sent any. The policy sets no limit for public texts. (A) is a useful step too. But the data of real readers has left the library, and somebody must look into it. (B) is right when no work may go to such a tool. Here 38 people have broken no rule. (C) may help later. But a new contract doesn't undo what the two lists have already given away. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Chapter 10: Governance and Responsible Use](https://agentfactory.panaversity.org/managing-ai-workers/governance-and-responsible-use/)

**9. A.** Without the name, the row keeps the rule. With the case number, it can still answer a complaint until the last day. (B) makes the name harder to reach. But it is still in the fund's records. (C) serves every complaint, but the name stays six months too long. (D) keeps the rule on names, but for six months the fund couldn't answer a complaint. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Instructions](#instructions)

**10. B.** The trail shows what really went in and which rule put the family last. That is the record of this decision. (A) shows what the worker does today. The model of March is gone, so the result may differ. (C) sounds clear, but today's model did not make the decision. It would write a likely story. (D) explains models in general, and not what happened to this family. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Key concepts](#key-concepts)

</details>

## Submission checklist

- [ ] **Output:** filters and egress allow-list, leak blocked.
- [ ] **Logs:** personal data redacted.
- [ ] **Keys:** leaked key found, rotated, scoped replacement.
- [ ] **Gateway:** every model call logged with cost.
- [ ] **Audit trail:** answers the auditor; runaway loop stopped.
- [ ] **The loop:** every finding in `FINDINGS.md` has its attack, fix, test (failing before, passing after) and detection rule.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-26-done` and pushed to your fork.

## References

- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [The loop](../docs/the-loop.md)

---

[← Step 25](../step-25-poisoned-memory-tools-and-models/README.md) · [Roadmap](../README.md#roadmap) · [Step 27 →](../step-27-ai-red-team-in-ci/README.md)
