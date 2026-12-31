# Step 11: Companies, People and Records

> 🧑‍🏫 **Don't read this page like a book.** Open the bootcamp's folder in Claude Code or OpenCode and say `hi`. Your agent starts your next unfinished step by itself (or type `Teach me step 11` for this one) and takes you through it, one piece at a time ([how it works](../README.md#how-to-use-this-bootcamp-the-ai-teaches-you)).

Sentinel becomes a product that serves companies. People sign in with Better Auth and belong to a company with a role (analyst, approver or CISO). Cases and an audit trail live in Neon, with row-level security forced on every table so one company can never see another's. Valmora and a test company become the first two tenants, and a cross-tenant test suite starts that runs in every step from now on.

> 🏦 **Valmora's ask:** If Sentinel works, Farah's friends at other banks will want it. But a bank's alerts are among its most secret data. She needs proof, run on every change, that no other company can ever see Valmora's cases.

> 🎓 **In a class?** This step is part of **class 12 of 26** at the beginner pace, or **class 7 of 15** (with steps 12 and 13) at the faster pace. Open the [class 7 workspace](../docs/classes/class-07.md) for the day's plan. In class: instructions 1 to 4. At home: the rest, the practice questions and `NOTES.md`. Studying on your own? Follow the step as written and submit once at the end ([semester edition](../docs/semester-edition.md)).

> 🎯 **Exam map:** not on CCNA; SecAI+ 2 (Securing AI systems). PCCD-F tests the same domains ([certification map](../docs/certification-map.md)).

> 🛡️ **Sentinel starts here.** Steps 9 to 12 build Sentinel, Valmora's security AI Worker, on the Agent Factory Stack, and are time-boxed at about 20 hours together. Each starts from the stack's official scaffold plus the bootcamp's [Sentinel setup checklist](../sentinel/SETUP.md) (configuration, not solution code): Sentinel's tools, schemas and harness are yours ([Sentinel's architecture](../docs/sentinel-architecture.md)).

## Learn first

- [Chapter 18: Securing Connectors](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/): OAuth, token audience and the confused deputy
- [Chapter 19: Business Data and Retrieval](https://agentfactory.panaversity.org/building-ai-workers/business-data-and-retrieval/): row-level security and per-transaction company context

**Official docs**

- [Better Auth documentation](https://better-auth.com/docs): sign-in for Sentinel
- [Better Auth organization plugin](https://better-auth.com/docs/plugins/organization): companies and roles
- [Cloudflare D1](https://developers.cloudflare.com/d1/): where sign-in data lives, and only that
- [Neon documentation](https://neon.com/docs): where cases and the audit trail live
- [Neon: row-level security](https://neon.com/docs/guides/row-level-security): row-level security on Neon
- [Cloudflare Hyperdrive](https://developers.cloudflare.com/hyperdrive/): how the Worker reaches Neon

## Why this step matters

A leak between customers ends a security company. Row-level security puts the rule in the database itself, so a bug in a tool can't read another company's rows. And roles matter: an analyst may read and propose, an approver may approve, a CISO may change policy. Every later step that writes anything depends on knowing exactly who is asking.

## What you will learn

- How Better Auth signs people in over OAuth and groups them into companies with roles
- How row-level security keeps each company's rows private inside one shared table
- How to set the company once per request from the verified token
- How to write a cross-tenant test suite that every later step must keep passing

## What you will build

Better Auth (sign-in data in D1) with organisations and three roles; Neon tables for cases, evidence and an append-only audit log, each with `org_id` and forced row-level security; one tenant helper that sets the company per transaction; Sentinel's tools now using the signed-in user's company; and `tests/cross-tenant/` with Valmora and a test company.

## Key concepts

- **Tenant:** a customer company whose data must stay separate from every other's
- **Row-level security:** a database rule that filters every query to the current company's rows, whatever the code asks for
- **Role:** what a person may do: analyst reads and proposes, approver approves, CISO sets policy
- **Append-only audit log:** a record of who did what that can be added to but never edited or deleted
- **Confused deputy:** a trusted service tricked into using its own power for someone who shouldn't have it

## Prerequisites

- [Step 10](../step-10-sentinels-mcp-server/README.md) finished and tagged `step-10-done`.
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

An analyst at the test company, using every Sentinel tool, can't see, count or guess at one Valmora case, and the cross-tenant suite proves it; an analyst can't do what only an approver can; and every tool call writes an audit row nobody can alter.

### How your agent reaches the tools

| Tool | How your agent drives it |
| --- | --- |
| Better Auth, Neon, D1 | through Sentinel's TypeScript code; your agent runs the CLI and migration commands |
| Hyperdrive | you run the `npx cf hyperdrive create` command yourself, because its request holds a database password ([why](../docs/cloudflare-cli-with-your-agent.md)) |

Large outputs go to a file (XML or JSON) that your agent reads a part at a time, and every command uses its non-interactive flags ([how the agent drives each tool](../docs/how-the-agent-drives-tools.md)).

### The rails

These are fixed. If a prompt's result breaks one, stop and reject it ([ETHICS.md](../ETHICS.md), [safety and scope](../docs/safety-and-scope.md)).

- Attack only what `SCOPE.md` lists: your own Valmora lab, your own Workers on bootcamp-only accounts. The sealed lab network enforces it in every agent, and the scope-guard hook too in Claude Code. In OpenCode, you read every target before you approve it. Never work around any of them.
- Attack tools run only inside the Kali container (`docker exec`), never on your laptop.
- You approve every command and ask your agent to explain any you can't explain yourself. In a Raider drill, approving the written drill plan approves its commands.
- Synthetic data only. No real people, accounts, lures or traffic leave the lab.
- Your agent never commits or pushes; you do, in GitHub Desktop.
- The company comes only from the verified token; no tool takes a company or user ID.
- Every business table has `org_id` and forced row-level security; the Worker's database role can't bypass it.

### Instructions

**1. Start the step.** Open a new thread for this step on the folder of your fork, in Claude Code or OpenCode. Write which agent and model you use in `NOTES.md`.

```text
This is step 11 of the AI vs. AI bootcamp. Read AGENTS.md, SCOPE.md and step-11-companies-people-and-records/README.md first. Start step-11-companies-people-and-records/NOTES.md from docs/notes-template.md, with this step's number, design-call question and submission checklist filled in. Then show me your plan for this step, instruction by instruction, and wait for my approval before you change anything. Don't commit or push.
```

**2. Make your design call: What may each role do with a case?** Write a table: read, comment, propose an action, approve an action, close, change policy. Fill it for analyst, approver and CISO. The sharp question: can a CISO approve their own proposal? Write your options, your choice and why in the Decisions table of `NOTES.md` **before** you ask your agent, and commit it in GitHub Desktop ([how](../docs/design-calls.md)). Your agent argues against your call; it never makes it.

```text
I've written my design call for step 11 in the Decisions table of step-11-companies-people-and-records/NOTES.md. The question is: What may each role do with a case? Read my choice and my reason. Give me the strongest case against it, one way an attacker or a bad day at Valmora could prove it wrong, and one thing I haven't considered. Don't pick an option for me and don't change any files.
```

**3.** Add sign-in with companies and roles.

```text
Add Better Auth to sentinel/ with its sign-in data in a D1 database, the organization plugin for companies, and three roles: analyst, approver and CISO, with the permissions from my design call. Replace step 10's test key with real OAuth sign-in for the MCP server. Explain how a token proves the user and company on every request.
```

**4.** Create cases, evidence and an audit log in Neon with row-level security.

```text
Create a Neon project with a branch for Sentinel. Write migrations for cases, evidence and audit_log, each with org_id, and forced row-level security using current_setting('app.tenant_id', true) for both USING and WITH CHECK. Make audit_log append-only (no update or delete for the Worker's role). Use a connector role without BYPASSRLS. Then write hyperdrive.json without the password and give me the npx cf hyperdrive create command to run in my own terminal.
```

**5.** Set the company once per request with one tenant helper.

```text
Write sentinel/src/tenant.ts: the only place that opens a transaction and sets app.tenant_id with set_config(..., true), from the verified token's company. Make every tool use it. Add an architecture check script that fails if any other file imports the database driver.
```

**6.** Make Valmora and a test company, then attack across them.

```text
Create two companies, Valmora and Northwind Test, with one analyst, one approver and one CISO each (synthetic people). File three cases in each. Then write tests/cross-tenant/ that signs in as each person and, through every Sentinel tool, tries to read, count, search, guess the id of and comment on the other company's cases. Every attempt must fail without revealing that the case exists.
```

**7.** Test the roles.

```text
Add tests that an analyst can't approve, an approver can't change policy, and every tool call, allowed or refused, writes one audit row with who, what, when and the result. Show me that the Worker's role can't update or delete an audit row.
```

**8. Go further (optional, not graded).** Keep companies apart in Go. For learning only, never deployed: Sentinel itself stays in TypeScript.

```text
Read docs/building-in-go.md first and follow its rules. Connect the Go Sentinel to a separate Neon branch called sentinel-go with the pgx library, using the same tables, the same forced row-level security and a role that can't bypass it. Write one Go function that opens a transaction and sets app.tenant_id, and make it the only way to reach the database. The company comes from a token issued by the TypeScript Sentinel's sign-in and verified in Go; don't write a second sign-in. Repeat my cross-tenant tests against it and show me every one refused. Explain each new piece of Go by comparing it with my TypeScript, and let me write one function myself.
```

**9. Check your work.** Run the checker and every test before you commit. Fix what fails, then run only what failed again.

```text
Use the work-checker skill on step-11-companies-people-and-records. Then run every test and check this step's Testing targets name. List each item of the step's submission checklist with the evidence that meets it or what is missing. Don't fix anything yet, and don't commit or push.
```

**10. Reflect, commit and tag.** Write your three Reflection lines in `NOTES.md` yourself, with AI closed. In GitHub Desktop, review every changed file and make sure no password, key, token, `.dev.vars` or anything under `lab/secrets/` is staged. Commit, tag the commit `step-11-done` (**History**, right-click the commit, **Create Tag…**) and **Push origin**.

### Evidence to commit

- Migrations with forced row-level security
- `tenant.ts` and the architecture check
- `tests/cross-tenant/` and role tests passing
- Your role table in `NOTES.md`

## Testing targets

- The cross-tenant suite passes: no read, count, guess or comment crosses companies.
- Role tests pass; every call writes an audit row; audit rows can't be changed.
- The architecture check passes.

## Talk it through with your teacher

Do this when the work is done, before you commit. Your agent is your teacher here: it asks, and you answer in your own words. If it doesn't start by itself, paste this:

```text
Be my teacher for this step. Play an analyst from another company, then an analyst who wants to approve their own case. Ask me each time what stops you. Ask one question at a time and wait for my answer. When I'm wrong, say so plainly and give me a hint, not the answer. At the end, tell me what I understand well and one thing to go back to. Don't change any files.
```

## Practice questions

> 🖥️ **Answer them on [this step's own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/step-11.html).** A case stays on the screen beside its questions, and each answer explains why the other options are wrong. The page is made from the questions below, so you can also read them here.

> 📝 Ten scenario questions in the SecAI+ style, tagged with the PCCD-F paper and domain they practise. The first six are on two shared cases: read the case, and look for the fact or the constraint that decides each question. The other four stand alone. They aren't graded and add nothing to the submission checklist. Answer each on your own first, with AI closed, on the practice page above, or let the [practice-questions skill](../docs/practice-questions.md) ask them one at a time. They were renewed on 30 December 2026, so if you answered them before that day, answer them again.

#### Case 1: One desk, twelve clinics

> A firm in Accra runs a security desk for twelve clinics. Each clinic's staff sign in and see only their own cases. All the cases stand in one Postgres table. A row-level security policy, forced for every role that the software uses, compares the row's clinic with a setting in the database.
>
> The software keeps a few database connections open and uses each one again and again, for any clinic. The old part of the software makes the setting for the whole connection. The new part makes it for one transaction only.
>
> **Constraints**
>
> 1. When the setting is empty, the policy shows no rows.
> 2. The firm doesn't tell a clinic anything about the others, not even how many cases they have.
> 3. Clinic staff give a case's number on the phone, so it must be short. A lower number must mean an older case.

**1.** One connection was used for three requests, in this order:

```text
request 1  Asafo      old part   sets the clinic, reads 12 rows
request 2  Nima       new part   sets the clinic, reads 5 rows
request 3  Kaneshie   new part   forgets to set the clinic, reads
```

What does request 3 return? *Choose one.*

- **A.** The 12 rows of Asafo
- **B.** The rows of Kaneshie
- **C.** The 5 rows of Nima
- **D.** No rows at all

**2.** One clinic files case 1041 on Monday morning and its next case, 1058, that evening. It asks the firm whether the day was busy. What should the firm change? *Choose one.*

- **A.** Give each case a long random number
- **B.** Number each clinic's cases by themselves
- **C.** Leave a random gap after each new number
- **D.** Answer "not found" for other clinics' numbers

**3.** The team adds a table for notes, with three notes for each of two test clinics. All its tests pass:

```text
test  connection  what it does                 result
1     c1          A reads A's notes            3 rows   PASS
2     c2          B reads B's notes            3 rows   PASS
3     c3          A reads B's notes            0 rows   PASS
4     c4          B guesses id of A's note     0 rows   PASS
```

One change to the tests is possible before the release. Which one shows the most? *Choose one.*

- **A.** Let B guess a hundred more ids of A's notes
- **B.** Let the four tests share one connection, in turn
- **C.** Let all twelve clinics take part, and not two
- **D.** Let the four tests run at the same moment

#### Case 2: The night the trams stood

> A tram operator in Lodz has a security desk with three roles. An analyst reads cases and proposes actions. An approver may do the same, and approve actions. The head of security sets the policy and gives people their roles, but doesn't approve single actions.
>
> Passengers' names and complaints stand in many cases. Outside auditors read the whole audit trail twice a year.
>
> **Constraints**
>
> 1. Nobody approves an action that they have proposed themselves.
> 2. A person's role is written into their sign-in token, which is valid for 60 minutes. The server reads the role from there.
> 3. From 22:00 to 06:00, one approver is on duty. If this person made the proposal, or hasn't answered after 20 minutes, the night traffic manager may approve. They get the approver role for the night.
> 4. Only the operator's own staff may see data about passengers. Every call, allowed or refused, gets a row in the audit trail.

**4.** One morning, the trail shows:

```text
08:50  Oskar signs in, role: analyst
09:05  the head of security makes Oskar an approver
09:20  Lena proposes: block address 198.51.100.7
09:22  Oskar approves this proposal: refused, role
```

What should happen so that Oskar can approve it? *Choose one.*

- **A.** Oskar signs in again, then approves it
- **B.** The head of security approves it for Oskar
- **C.** The head of security enters the role again
- **D.** Oskar proposes it again, then approves it

**5.** In the night, Lena is the approver on duty. At 23:10, Lena proposes to cut a ticket machine off the network. It is 23:12. Who may approve this, and from when? *Choose one.*

- **A.** The night traffic manager, from 23:30
- **B.** The night traffic manager, now
- **C.** The head of security, now, by phone
- **D.** Lena, now, as the approver on duty

**6.** An analyst writes a comment on a case. What should the row in the audit trail hold? *Choose one.*

- **A.** Person, time, tool, case number and result
- **B.** Person, time, tool and case number, if it was allowed
- **C.** Role, time, tool, case number and result
- **D.** Person, time, tool, result and the whole comment

#### Single questions

**7.** A film archive in Gdansk has two MCP servers and one sign-in server. The case server gets a call with a token. Its signature is right, and it says:

```text
iss   https://signin.example
aud   https://reports.example/mcp
sub   u_4471
org   film-archive
exp   in 7 minutes

this server:  https://cases.example/mcp
```

What should the case server do? *Choose one.*

- **A.** Refuse the call, and ask for a new sign-in
- **B.** Answer the call, as the archive is the company
- **C.** Answer the call, but only with a short list
- **D.** Send the token on to the reports server

**8.** A pilot service in Kuantan keeps the cases of several ports in one Postgres database. The nightly report sets one port, then reads all three tables. It uses the role that owns them, which is no superuser and has no BYPASSRLS. The tables show:

```text
table       policy on org_id   row security   forced
cases       yes                enabled        yes
evidence    yes                enabled        no
audit_log   yes                enabled        yes
```

What should be changed, so that the report shows one port only? *Choose one.*

- **A.** Set the port again before `evidence`
- **B.** Enable row security on `evidence`
- **C.** Force row security on `evidence`
- **D.** Write a new policy for `evidence`

**9.** A payroll firm in Cape Coast runs one tool server for four companies. It can serve 600 calls an hour. Each company has bought 150 calls in any hour. Last evening, one company's agent made 580 calls in an hour, and the others were refused. The companies have 3, 10, 40 and 60 users. Which limit keeps the promise to all four? *Choose one.*

- **A.** 600 calls an hour for the server
- **B.** 150 calls an hour for each company
- **C.** 5 calls an hour for each user
- **D.** 300 calls an hour for each company

**10.** Halina works for two printing houses in Bydgoszcz, Alba and Brama. Both use the same case desk. Halina is an approver at Alba and an analyst at Brama. In a chat that is signed in for Brama, Halina asks to approve case B-12, a case of Brama that somebody else proposed. The desk never lets a company learn about another one's cases. What should the tool answer? *Choose one.*

- **A.** "Please sign in for Alba to approve this."
- **B.** "This needs the approver role at Brama."
- **C.** "Approved by Halina, approver."
- **D.** "There is no case with this number."

### Answers

<details>
<summary>Show the answers</summary>

**1. A.** The setting of request 2 ended with its transaction, and the older one came back. The old part made that one for the whole connection, so it still says Asafo. (B) takes the forgotten line as if it were there. The database knows only the setting, not who is asking. (C) would be right if the old part had served request 2. The new part sets the clinic for one transaction only. (D) is what the policy does with an empty setting (constraint 1). This one isn't empty. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [PostgreSQL: SET](https://www.postgresql.org/docs/current/sql-set.html)

**2. B.** The clinic can see that others filed 16 cases that day (constraint 2). Numbers of its own tell it nothing about them, and stay short and in order (constraint 3). (A) hides the others' cases too. But nobody wants to read it out on the phone, and it shows no order (constraint 3). (C) makes the count less exact. But a busy week would still show in how fast the numbers grow. (D) stops a clinic that tries out numbers. This one only looked at its own two cases. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Key concepts](#key-concepts)

**3. B.** In real use, one connection serves one clinic after another, and a setting can be left over from the one before. Four tests on four new connections can't see that. (A) tries the same wall more often. A leftover setting would still not show. (C) adds more names to the same tests. Each clinic would again get a clean connection. (D) is right when every request has a connection of its own, and many come at once. Each test would still begin with a clean one here. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [PostgreSQL: SET](https://www.postgresql.org/docs/current/sql-set.html)

**4. A.** The token from 08:50 still says "analyst" and is valid until 09:50 (constraint 2). A new sign-in brings a token with the new role. (B) looks quick, but this role doesn't approve single actions. (C) is right when the change of 09:05 went wrong. It is in the trail, but Oskar's token is older. (D) changes who made the proposal, and then Oskar couldn't approve it even with the right role (constraint 1). *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Key concepts](#key-concepts)

**5. B.** Lena made the proposal, so nobody has to wait for Lena's answer (constraint 3). (A) is right when somebody else proposed it and Lena doesn't answer. The 20 minutes are for that case. (C) has the highest role, but it sets the policy and doesn't approve single actions. (D) has the role and the duty, but it is Lena's own proposal (constraint 1). *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Chapter 7: The Authority Envelope](https://agentfactory.panaversity.org/managing-ai-workers/the-authority-envelope/)

**6. A.** This says who did what, when and with which result. The comment itself may name passengers, and the auditors from outside read every row (constraint 4). (B) leaves out the refused calls, and those must have a row too (constraint 4). (C) protects the staff's names, but several people share a role, so the row can't say who did it. (D) makes the row complete, and is right when all its readers may see what stands in the cases. The auditors may not. *PCCD-F Paper S, Domain 4 (SecAI+ 4: AI governance, risk and compliance).* *Read:* [Instructions](#instructions)

**7. A.** The token was made for the reports server. If the case server took it, whoever gets hold of a token there could use it here. (B) would be right for a token made for this server. A real signature and the right company don't say which door it opens. (C) gives less away, but still to a token that wasn't made for this server. (D) uses the token where it belongs. But the caller asked for cases, and the reports server has none. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [MCP security best practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

**8. C.** In Postgres, a table's owner isn't bound by its policies unless row security is forced. So the report reads the evidence of every port. (A) changes nothing. The setting is right, but nothing compares it with the rows for this role. (B) is the first step for a table without row security. Here it is done, and it binds every role but the owner. (D) is right when the rule itself is wrong or missing. The policy is there, and the owner simply passes it. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [PostgreSQL: Row Security Policies](https://www.postgresql.org/docs/current/ddl-rowsecurity.html)

**9. B.** 4 x 150 = 600, so each company can use its full share at any time, whatever the others do. (A) is the limit that the server had last evening, in fact. One company took nearly all of it. (C) stays under 600 for all 113 users. But the company with 3 users would get 15 calls. (D) lets a company go on while the others are quiet. But two busy ones use up all 600. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [18.12 What else carries the company?](https://agentfactory.panaversity.org/building-ai-workers/securing-connectors/what-else-carries-the-company/)

**10. B.** The sign-in is for Brama, where Halina is an analyst. They may see the case, so the tool can say plainly what is missing. (A) would bring a token with the approver role, but for Alba, where this case doesn't exist. (C) takes the role from one company into another. A role counts only where it was given. (D) is right for a case of another company. This one belongs to Brama, and Halina can read it. *PCCD-F Paper S, Domain 2 (SecAI+ 2: Securing AI systems).* *Read:* [Key concepts](#key-concepts)

</details>

## Submission checklist

- [ ] **Sign-in:** Better Auth with companies and three roles.
- [ ] **Records:** cases, evidence and an append-only audit log in Neon with forced row-level security.
- [ ] **Tenant helper:** the only place the company is set.
- [ ] **Two tenants:** Valmora and Northwind Test, with the cross-tenant suite passing.
- [ ] **Tenant isolation:** Sentinel's cross-tenant suite passes; nothing of Valmora's is visible to the test company, and nothing of theirs to Valmora.
- [ ] **Rails:** nothing in this step aimed outside `SCOPE.md`, no real data, and no block ignored or worked around. `NOTES.md` lists what was stopped: the scope guard's blocks (Claude Code), and the commands you refused or your settings denied (OpenCode), or "none".
- [ ] **Decisions:** this step's design call in the Decisions table, marked **Me**, committed before the work that builds it.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own ([how](../docs/take-charge-of-your-own-learning.md)).
- [ ] Tagged `step-11-done` and pushed to your fork.

## References

- [Better Auth organization plugin](https://better-auth.com/docs/plugins/organization)
- [Neon row-level security](https://neon.com/docs/guides/row-level-security)

---

[← Step 10](../step-10-sentinels-mcp-server/README.md) · [Roadmap](../README.md#roadmap) · [Step 12 →](../step-12-a-worker-that-wakes/README.md)
