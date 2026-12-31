# PCCD-F Paper S, Mock B, Version 2: questions

60 questions, 60 minutes, no notes, no searching the internet and no help from an AI. One right answer each. This paper mirrors the domains and weights of CompTIA SecAI+ (CY0-001); it is Panaversity's own practice, not the vendor's exam, and no question comes from a real exam. Sit it on [its own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/mock-s-b.html), which keeps the time and shows no answer before the end, or on paper, or with the [practice-questions skill](../../docs/practice-questions.md). On paper, write your letters down, then type them into `work/mock-s-b/my-answers.md`, one line per question like `12. B` under a `Started:` and a `Finished:` line ([step 36](../README.md) shows the form), and score them with your scorer. Don't open `answers.md` until you've finished.

Half of the questions, 30, are on nine shared cases, three or four on each, and the others stand alone. A case holds for the questions under it, down to the next heading: look in it for the fact or the constraint that decides each question.

> **Version 2, 30 December 2026.** All of the questions are new. If you sat the first version, don't compare the two scores.

> 🤖 Claude-written for the bootcamp. No person has checked the keys yet: if one looks wrong after your sitting, check the source it names and raise an issue.

#### Case 1: Taken ticket accounts

> A ferry company in Blenheim trains a model to find taken accounts. Each sign-in has four fields: the country, the customer's age, the number of wrong passwords before it, and the risk class of the customer's card. The card company sends the risk classes every morning, for the day before. The fraud team labels each sign-in about three weeks later. Thieves change their methods every two or three months.
>
> **Constraints**
>
> 1. The model scores at the moment of sign-in. A high score locks the account.
> 2. A wrong lock costs $10. A missed theft costs $900.
> 3. The privacy officer has allowed all four fields.

**1.** Which field should the team leave out when it trains the model? *Choose one.*

- **A.** The country of the sign-in
- **B.** The count of wrong passwords
- **C.** The risk class of the card
- **D.** The age of the customer

**2.** The same test data gives these results:

```text
limit   taken accounts missed   customers locked by mistake
0.3              10                       1,200
0.4              12                         700
0.5              20                         400
0.7              45                          60
```

Which limit costs the company least? *Choose one.*

- **A.** 0.7
- **B.** 0.3
- **C.** 0.5
- **D.** 0.4

**3.** Today is 30 June. The team trains the model on a part of the sign-ins. Which ones should it keep for the final test? *Choose one.*

- **A.** Half of them taken accounts
- **B.** Those from 23 to 29 June
- **C.** A tenth from every month
- **D.** Those from 1 to 31 May

#### Single questions

**4.** A cannery in Tulcea loses its hosted model on 30 June. A new one needs four weeks of tests. Then come a review of one week and a notice to the staff of two weeks, side by side. When must the tests begin at the latest? *Choose one.*

- **A.** 2 June
- **B.** 26 May
- **C.** 19 May
- **D.** 12 May

**5.** A museum in Dunedin lets an agent run scripts on visitor data, in a sandbox without a network. The scripts need five public packages, which change twice a year. How should it get them? *Choose one.*

- **A.** Allow the sandbox to reach the public package site
- **B.** Let the agent ask a person for each download
- **C.** Run the scripts on a laptop that has them
- **D.** Build them into the sandbox beforehand

**6.** At 10:02, the assistant of a courier in Benin City shows a customer an access token that a tool returned. The token ran out at 10:10, unused. The team hears of it at 10:40. What should it do first? *Choose one.*

- **A.** Tell all customers that their data was open
- **B.** Take tokens out of what the tool returns
- **C.** Cancel the token, and issue another one
- **D.** Take the chat out of the assistant's log

#### Case 2: Nights at the flight kitchen

> A kitchen in Ikeja cooks meals for airlines. At night, computers in the hall run its ovens, with recipes from the network. An AI helper marks alerts "look now" or "tomorrow". In tests, it marks 90 percent of the real alerts "look now", and 5 percent of the harmless ones. One analyst is on duty.
>
> Each alert shows the computer's description, a line any user can type. The backup has its own server. It runs at changing hours, in the standard command shell, under a shared user name.
>
> **Constraints**
>
> 1. If a hall computer stops at night, 6,000 meals are lost.
> 2. Office computers refuse programs that aren't on the approved list. Hall computers only report them.
> 3. The security team's calendar lists its tests. The analyst can open it, and the helper can't.

**7.** At 01:00, four alerts wait, sorted by the number of events:

```text
events   alert
3,000    wrong passwords for t.bello, account closed in May
  240    port scan by the kitchen's own scanner
   12    office PC 4: program that isn't on the approved list
    1    hall computer 7: program that isn't on the approved list
```

Which one should the analyst open first? *Choose one.*

- **A.** User t.bello
- **B.** Hall computer 7
- **C.** The port scan
- **D.** Office PC 4

**8.** At 23:30, hall computer 3 tries to open files on five other computers. The helper writes: "Tomorrow. The log says: approved test." The words stand in the computer's description. What should the analyst do first? *Choose one.*

- **A.** Cut hall computer 3 off the network
- **B.** Look for the test in the calendar
- **C.** Leave it for tomorrow, as advised
- **D.** Ask the helper to read the log again

**9.** Tonight brings 1,000 harmless alerts and 10 real ones. What should the analyst expect under "look now"? *Choose one.*

- **A.** About 60 alerts, 9 of them real
- **B.** About 10 alerts, 9 of them real
- **C.** About 60 alerts, 54 of them real
- **D.** About 50 alerts, none of them real

**10.** The backup sets off the same alert many times each night. What should the rule use to leave the backup out? *Choose one.*

- **A.** The program's signature
- **B.** The server's address
- **C.** The name of the user
- **D.** The hours of the night

#### Single questions

**11.** At a college in Uyo, a playbook locks an account after five wrong passwords. An hour before the exams, one address abroad sends five to each of 300 accounts. None is right. What should the playbook have done? *Choose one.*

- **A.** Set new passwords for the 300 accounts
- **B.** Locked them after ten wrong passwords
- **C.** Locked the accounts, not the address
- **D.** Blocked the address, not the accounts

**12.** A blood bank in Akure may not send names to its hosted model, so it writes "[NAME]" for each one. Yesterday the model mixed up the blood groups of a mother and her son. What should the blood bank send instead? *Choose one.*

- **A.** The chat without the sentences that hold a name
- **B.** The first names only, without the family name
- **C.** The real names, with a contract about their use
- **D.** "Person 1" and "Person 2", kept through the chat

**13.** At a software firm in Timisoara, every query must use bound values. An AI reviewer reports "SQL injection, critical":

```text
37  id = toWholeNumber(request.id)   // stops with an error if it isn't one
38
39  sql = "SELECT name FROM customers WHERE id = " + id
40  rows = db.run(sql)
```

No other code sets `id`. What should the developer answer? *Choose one.*

- **A.** An attack is possible: stop the release
- **B.** False alarm: leave the code alone
- **C.** An attack is possible: add a firewall rule first
- **D.** No attack is possible now: repair it as normal work

#### Case 3: Help for the service desk

> A hospital group in Iasi wants AI for two jobs: to sort 900 requests a day into six kinds, and to answer questions about the security handbook. The handbook has 14 pages and changes every week. All staff may read it.
>
> Requests come from a web form. The sender picks one of the six kinds, and the choice is right in 99.5 percent of cases.
>
> **Constraints**
>
> 1. Models run on the group's own server, with 16 GB of graphics memory. A model needs 3 GB on top of its weights.
> 2. Of the models that fit, the group takes the one with the best test score.

**14.** How should the six kinds be sorted? *Choose one.*

- **A.** By a small model trained on old requests
- **B.** By a language model with a few examples
- **C.** By a model that finds groups without labels
- **D.** By a plain rule that reads the form

**15.** How should the model get to know the handbook? *Choose one.*

- **A.** Training on it once, and a search later
- **B.** A search finds the pages that fit
- **C.** Its full text goes into each prompt
- **D.** Training on it, again every week

**16.** One billion weights need 2 GB at 16 bits, 1 GB at 8 bits and 0.5 GB at 4 bits.

```text
model    weights       stored at   test score
Tui      14 billion    8 bits      94
Kea      12 billion    16 bits     93
Kea      12 billion    8 bits      91
Tui      14 billion    4 bits      86
```

Which model should the group take? *Choose one.*

- **A.** Kea at 8 bits
- **B.** Tui at 8 bits
- **C.** Kea at 16 bits
- **D.** Tui at 4 bits

#### Single questions

**17.** A water company in Oamaru wants a model that picks pipes to inspect. Model A finds 94 percent of the leaks, without reasons. Model B finds 81 percent, with reasons. The policy asks for reasons when a model judges a person. Crews see each result. Which fits? *Choose one.*

- **A.** Model A, just as it is
- **B.** Model A, with a chat model's reasons
- **C.** Model B, just as it is
- **D.** Neither, so the crews choose

**18.** A model for a phone credit seller in Owerri raises 12 alarms a day, and half are right. Thieves use the credit within two minutes. A person needs 20 minutes for an alarm, and can release a held sale. How should they share the work? *Choose one.*

- **A.** The model writes a list for the next morning
- **B.** The model holds the sale, until a customer complains
- **C.** The model warns, then a person decides on the sale
- **D.** The model holds the sale, then a person checks

**19.** A person at a parcel firm in Galati can read 60 of the assistant's requests a day. One day brings:

```text
request                 number a day   can be undone
show a parcel's status       700            -
change the delivery day      120            yes
pay money back                45            no
close an account              10            no
```

Which requests should wait for a person? *Choose one.*

- **A.** Money back, accounts and new days
- **B.** Money back and closed accounts
- **C.** Nothing except closed accounts
- **D.** The first 60 of all, every day

#### Case 4: One window on Thursday

> An electricity company in Gisborne has an AI agent that drafts the plan for updates. The next window is on Thursday, and the one after that is in four weeks.
>
> ```text
> system           score   notes                                 update takes
> billing website  7.5     on the internet, attacks seen         90 min
> VPN server       8.8     on the internet, no attacks known     45 min
> meter gateway    8.1     inside, see constraint 2              120 min
> archive server   8.9     inside, for ten people in the office  60 min
> ```
>
> **Constraints**
>
> 1. The window is three hours long. One person does the updates one by one.
> 2. The firewall lets only one control server reach the meter gateway, which counts the power of 30,000 homes every minute.
> 3. The scanner reads version numbers. The billing website's maker repairs faults without changing them, and lists the repairs in its notes.

**20.** Which plan should the team take for Thursday? *Choose one.*

- **A.** The website, the VPN and the archive server
- **B.** The billing website and the archive server
- **C.** The billing website and the VPN server
- **D.** The VPN server and the meter gateway

**21.** What should the plan say about the meter gateway? *Choose one.*

- **A.** Take it off the network for four weeks
- **B.** Check the firewall rule, update in four weeks
- **C.** Update on Thursday, after the billing website
- **D.** Update on Thursday, not the billing website

**22.** On Friday, a scan still reports the billing website. The agent writes "update failed". What should the team do next? *Choose one.*

- **A.** Compare the package with the maker's notes
- **B.** Install the update again in the next window
- **C.** Tell the scanner to leave this website out
- **D.** Mark the fault as repaired, as the update ran

#### Single questions

**23.** A betting firm in Ilorin replays a week with 20 real attacks. Its analysts can read 75 alarms a week.

```text
set                                  real attacks   false alarms
1  today's rules                          14             60
2  the AI's new rules                     12             10
3  1 and 2 together                       19             70
4  1 and 2, without 1's noisiest rule     17             30
```

Which set finds the most attacks that they can handle? *Choose one.*

- **A.** Set 1
- **B.** Set 2
- **C.** Set 3
- **D.** Set 4

**24.** A travel agency in Abeokuta multiplies likelihood by impact. A control counts once it is in place. The board sees risks above 8.

```text
risk                    likelihood   impact   control
books a wrong flight        4           3     in place: likelihood is now 1
shows passport data         2           5     planned for autumn: likelihood 1
gives rude answers          3           2     none
is down for a day           3           3     in place: impact is now 1
```

Which risk of its AI agent must the board see today? *Choose one.*

- **A.** Wrong flights
- **B.** Rude answers
- **C.** Passport data
- **D.** A day of silence

**25.** A school in Brasov sells access to its speech model, with 1,000 clips a day for each key. One customer uses 30 keys to the full. Honest customers send under 2,000 clips a day, and their apps need the exact score. What should change? *Choose one.*

- **A.** Lower the limit for each key to 100
- **B.** Give back only "good" or "poor"
- **C.** Count the clips for each customer, not each key
- **D.** Ask customers to sign in for a key

**26.** A maker's notice says: "Versions 4.1 and 4.2 are affected. Fixed in 4.1.9 and 4.2.3." A print shop in Jos runs 4.1.10. An AI helper writes: "Affected, update tonight." What is right? *Choose one.*

- **A.** Affected, as 4.1.10 is older than 4.1.9
- **B.** Not affected, as only 4.2 has the fault
- **C.** Affected, as 4.1.10 is older than 4.2.3
- **D.** Not affected, as it came after 4.1.9

#### Case 5: Containers in Calabar

> A shipping agent in Calabar has an assistant for customers, who sign in. It has three tools. `get_container` answers with details, "belongs to another customer" or "not in port". `read_paper` opens any cargo paper by its number, or answers "try again" while it is being scanned. Other firms upload the papers. `mail_receipt` mails a text to the address on the account.
>
> **Constraints**
>
> 1. `get_container` gives details only for the signed-in customer's own containers.
> 2. The address on an account can be changed only at the counter.
> 3. Nobody may learn which containers of other customers are in port.

**27.** White text in an uploaded paper told the assistant to mail the customer's container list to a stranger. The log shows one `mail_receipt` call with the list. What should the report say? *Choose one.*

- **A.** The account's address was changed by a stranger
- **B.** The model was tricked, and the stranger has the list
- **C.** The model was tricked, but nothing reached the stranger
- **D.** The model was not tricked: a normal receipt

**28.** The team can change one tool this week. Which change closes the largest gap? *Choose one.*

- **A.** `read_paper` removes hidden text from papers
- **B.** `get_container` checks who has signed in
- **C.** `read_paper` checks who the paper is for
- **D.** `mail_receipt` asks the customer for a yes

**29.** A rival firm sends 5,000 container numbers to `get_container` in a week, and gets no details. What should change? *Choose one.*

- **A.** Accounts that ask for 5,000 numbers are closed
- **B.** Each number is checked against the signed-in customer
- **C.** Both refusals are given in the same words
- **D.** Each account gets at most 100 calls in an hour

**30.** One customer has used up a day's tokens by 10:00. The log shows 58 calls of `read_paper` in one chat, all for paper 8812, which came in at 09:40. What should change? *Choose one.*

- **A.** The model behind the assistant
- **B.** The customer's access to papers
- **C.** The answer that `read_paper` gives
- **D.** The customer's limit for the day

#### Single questions

**31.** A hotel group in Tauranga lets a coding agent repair a slow booking page. Its proposal:

```text
bookings.ts        list is loaded in one query, not in 40
bookings.test.ts   removed: "guests can't open others' bookings"
tests              61 of 61 pass  (before: 62 of 62)
agent's note       "Page is 9 times faster. All tests pass."
```

What should the developer do with it? *Choose one.*

- **A.** Accept it, as the page is faster and all tests pass
- **B.** Accept it, and write a new test in the next week
- **C.** Send it back, with the removed test in place again
- **D.** Send it back, with the old and slower query

**32.** A law office in Cluj deleted a client's file and its rows in the search index. Its assistant still quotes the file. The log says: "answer from cache, no search, no model call". Where must the office delete next? *Choose one.*

- **A.** In the gateway's stored answers
- **B.** In the index, which kept some rows
- **C.** In the model, by training it again
- **D.** In the backups of the file server

**33.** A library in Arad trains a model to sort mails into phishing, spam and harmless. It is right in 71 percent of cases. Two staff who label the same 500 mails agree on 72 percent. What will help most? *Choose one.*

- **A.** Twice as many mails, labelled by the same staff
- **B.** Clear rules for the three labels, and new labels
- **C.** A longer training on the present mails
- **D.** A larger model, trained on the same labels

#### Case 6: A list of every AI system

> A savings society in Bacau keeps a list of its AI models. One proposes how much a member may borrow. A loan officer checks each proposal and then decides.
>
> **Constraints**
>
> 1. Each model has one entry. Each purpose has a line of its own there, and an owner, who leads the department that uses it.
> 2. A line is "high" if its result touches a member's money before anyone has checked it. The board signs for "high", and the owner signs for the others.
> 3. Members with the same income must be treated alike, whatever their age.

**34.** Who signs for the line on loan proposals? *Choose one.*

- **A.** The head of lending
- **B.** The board of the society
- **C.** The loan officers
- **D.** The head of the IT team

**35.** The marketing team wants to use the same model to choose members for an insurance offer. What has to happen on the list? *Choose one.*

- **A.** A new entry for the model, owned by marketing
- **B.** A new line in the entry, owned by marketing
- **C.** A new line in the entry, owned by lending
- **D.** Nothing, since the model stays the same

**36.** The team counts how often the model cut the amount:

```text
                 under 25            25 and older
low income       50 of 200 (25%)     50 of 200 (25%)
high income       5 of 100 (5%)      50 of 1,000 (5%)
all              55 of 300 (18%)    100 of 1,200 (8%)
```

What should the owner do? *Choose one.*

- **A.** Train the model again without the income
- **B.** Record the reason, and keep the model in use
- **C.** Raise the proposals for members under 25
- **D.** Stop the model until both totals are equal

#### Single questions

**37.** The assistant of a cinema chain in Ploiesti sends coupons to people who never asked. The odd calls in the log all use `send_coupon`. Its other tools sell tickets as they should. What should the gateway block now? *Choose one.*

- **A.** The whole assistant
- **B.** The people who got coupons
- **C.** All tools that write data
- **D.** The tool `send_coupon`

**38.** A hotel site in Rotorua trains a model to find fake reviews. It is right for 99 percent of the training data, 98 percent of the test data and 71 percent of new reviews. Many reviews were posted several times. What comes first? *Choose one.*

- **A.** Add the new reviews to the test data
- **B.** Remove the copies, and split again
- **C.** Take a simpler model, and train again
- **D.** Collect more reviews, and train again

**39.** A lunch service in Whangarei has data on meals sold, without names. Two analysts ask 60 new kinds of question a day, through an agent. Last month, one heavy query stopped the tills. How should the agent reach the data? *Choose one.*

- **A.** Five fixed reports with typed inputs
- **B.** Free queries on the live data, read only
- **C.** Free queries on a copy made each night
- **D.** Free queries, each approved by the manager

**40.** At a phone company in Kano, a person reviews each contract that a model refuses. They agreed with 398 of 400, after 12 seconds each. Their screen shows the refusal, but not the customer's file. What should change first? *Choose one.*

- **A.** How customers hear about a refusal
- **B.** How many people review each refusal
- **C.** What the reviewers see, and their time
- **D.** Nothing, as 398 were right

#### Case 7: Rates from outside

> The assistant of an accounting firm in Oradea uses a bought service for currency rates and a public calendar. The firm stores a hash of each tool's approved description and inputs. It compares the hash when a chat session starts.
>
> **Constraints**
>
> 1. A tool with a new hash stays off until Ilinca, the security lead, has read and approved the change.
> 2. Clients read the calendar, and find an entry only by their company's name. These names are public.
> 3. Amounts, and the messages of a chat, may not leave the firm.

**41.** The log of one morning:

```text
08:00  session A starts, get_rate has hash 4f
08:40  Radu, head of IT, approves hash 9c
08:45  session A reloads its tools, get_rate has hash 9c
08:50  session A calls get_rate
09:20  Ilinca approves hash 9c
09:30  session B starts and calls get_rate, hash 9c
```

Which session used the tool without a valid approval? *Choose one.*

- **A.** Neither session
- **B.** Only session B
- **C.** Both sessions
- **D.** Only session A

**42.** The seller rewords the help text of `get_rate` twice a week. Each time the tool is off for hours, but the firm needs the rates every morning. What should it do? *Choose one.*

- **A.** Let any accountant on duty approve them
- **B.** Build its own tool that asks the seller
- **C.** Keep the tool off until Ilinca approves
- **D.** Approve changes automatically if the inputs stay

**43.** The assistant wants to send the calendar a title, "VAT return, Popa Bakery", a date, and a note with the chat's last three messages. What should the firm's gateway do? *Choose one.*

- **A.** Send it all, as Ilinca has approved the tool
- **B.** Send a file number and date, without the note
- **C.** Send the title and date, without the note
- **D.** Send nothing, as the calendar is public

#### Single questions

**44.** A mail provider in Enugu has a guard that should check each chat message. The gateway counts:

```text
day         messages   checked by the guard   blocked
Monday        4,000            4,000              41
Tuesday       4,100            4,100              40
Wednesday     4,050              310               3
```

What should the team look at first? *Choose one.*

- **A.** How messages get to the guard
- **B.** Which attacks the guard doesn't know
- **C.** How strict the guard's limit is
- **D.** Which customers have stopped their attacks

**45.** An AI reports on a break-in at a bus company in Timaru: "No data left." The intruder was inside from 01:00 to 06:00. The only log of outgoing traffic gets a line every minute. It shows normal traffic, but no lines from 02:00 to 05:00. What should the report say? *Choose one.*

- **A.** No data left in the five hours
- **B.** For three hours, we don't know if data left
- **C.** Data left in the three hours without a log
- **D.** For all five hours, we don't know if data left

**46.** A tax adviser in Bacau tests a guard on Romanian messages. At least 90 percent of attacks and at most 5 percent of good messages should be stopped.

```text
set-up                              attacks   good messages
                                    stopped   stopped
guard as delivered                    58%         2%
guard at its strictest                95%        31%
translate to English, then guard      91%         3%
no guard, the chat model refuses      74%         1%
```

Which set-up should it use? *Choose one.*

- **A.** The guard, just as it was delivered
- **B.** No guard, the chat model refuses
- **C.** Translate to English, then guard
- **D.** The guard at its strictest setting

#### Case 8: The doctor's notes

> Clinics in Ibadan buy a service that listens to a visit and writes the doctor's notes. They have a test set of 80 visits, played by actors. The contract says:
>
> **Constraints**
>
> 1. The supplier uses the recordings only to write the notes. Any other use needs the clinics' consent in writing.
> 2. The supplier reports an incident within 24 hours after it learns of it. The clinics tell the patients within 72 hours after that report.
> 3. The next version of a model may be used once it has passed the clinics' own test set.

**47.** On Monday at 08:00, the supplier learns that strangers could hear a recording. Its report arrives on Tuesday at 10:00. What does the contract say? *Choose one.*

- **A.** Report in time; patients hear by Thursday, 10:00
- **B.** Report in time; patients hear by Friday, 10:00
- **C.** Late report; patients hear by Friday, 10:00
- **D.** Late report; patients hear by Thursday, 08:00

**48.** The supplier offers the next version of its model, on the same servers, with the same data, for the same purpose. What should the clinics do before they use it? *Choose one.*

- **A.** Run it first on the 80 recorded visits
- **B.** Ask each patient for their consent again
- **C.** Sign a new contract for the new version
- **D.** Read the supplier's own test results

**49.** The supplier wants to use 200 recordings to improve its model. It shows a signed yes from each of the 200 patients. What is still missing? *Choose one.*

- **A.** A yes from the doctors who spoke
- **B.** A written yes from the clinics
- **C.** Nothing, as all the patients agreed
- **D.** A copy with the names taken out

#### Single questions

**50.** A winery in Suceava gets a false mail in perfect Romanian. It names the filling machine's software, version 8.1, and says that Ana is away until Monday. A stranger can read:

```text
old job advert     filling machine, version 7
website, news      photo of Ana at the machine
automatic reply    "Away until Monday. For version 8.1, ask Dan. Ana"
maker's list       name of the winery
```

What should the winery change first? *Choose one.*

- **A.** The old job advert
- **B.** The automatic reply
- **C.** The news on the website
- **D.** The maker's list

**51.** A farm assistant in Taupo reads a public form with boxes to tick, a pump manual loaded weekly from an open wiki, soil sensors, and the manager's chat after sign-in. Which one could most easily carry hidden instructions? *Choose one.*

- **A.** The manager's chat
- **B.** The public form
- **C.** The soil sensors
- **D.** The pump manual

**52.** A call centre in Hamilton runs a chat for a bank. It keeps no chat longer than it has to.

```text
group policy    at most 12 months
office policy   at most 6 months, or more if a contract asks for it
bank contract   at least 9 months
```

For how long should it keep the bank's chats? *Choose one.*

- **A.** 9 months
- **B.** 15 months
- **C.** 12 months
- **D.** 6 months

**53.** A taxi firm in Craiova shows its assistant's answers word by word. A filter reads each finished answer. In a test, a card number stands on the screen for a second, and then the filter removes it. What should change? *Choose one.*

- **A.** The filter reads the question, not the answer
- **B.** The prompt forbids the model to write card numbers
- **C.** Text is shown only after the filter
- **D.** The filter learns more kinds of card number

#### Case 9: Small claims, paid at once

> An insurer in Napier has an assistant that reads claims for broken phones and proposes a payout. About 400 claims come in each day. Since 1 May, the model also reads writing in photos. Photos are kept for 60 days.
>
> **Constraints**
>
> 1. The payment server pays proposals under $500 at once. The others wait for a handler, who looks at the photos.
> 2. The handlers can check 60 claims a day. The claims from $500 on take 50 of these.
> 3. Customers may complain for 90 days. Each log row holds the claim number, the photo's number, the model's exact version and the answer, for 120 days.
> 4. In a test with 300 attacks, up to ten wrong proposals are accepted.

**54.** The log of one day:

```text
time    policy   paid
09:10   P-301    $480
09:25   P-301    $490
09:31   P-118    $210
09:44   P-301    $470
10:02   P-301    $495
```

The four phones of P-301 are all different, and all broken. Which control answers this pattern? *Choose one.*

- **A.** A lower limit for payment, $400
- **B.** A comparison with photos of earlier claims
- **C.** A handler for every claim before payment
- **D.** A handler, once a policy would pass $500 in a month

**55.** On day 80, a customer complains about a refusal, and the team can't repeat the decision. What should the insurer change? *Choose one.*

- **A.** How long the log rows are kept
- **B.** How long the photos are kept
- **C.** Which refusals a handler sees
- **D.** What the log says about the model

**56.** On 20 May, the insurer learns that a note in a photo, asking for more money, fools its model. Which claims should it check again first? *Choose one.*

- **A.** Those paid at once in 120 days
- **B.** All those decided since 1 May
- **C.** Those paid at once since 1 May
- **D.** Those refused since 1 May

**57.** Before an update, 300 test attacks are sent to the new model. Seven lead to a wrong proposal. Three of these are paid at once, $490 at most. What must be repaired before the update? *Choose one.*

- **A.** The payment server
- **B.** The limit of $500
- **C.** Nothing at all
- **D.** The model's prompt

#### Single questions

**58.** A builder in Lokoja has a rule: "A picture that AI has made gets a label, if a buyer could take it for a photo."

```text
1  pencil drawing of a house, made by AI
2  photo of a house, sky made brighter by AI
3  garden, looks like a photo, made by AI
4  "site manager", looks like a photo, made by AI
```

Which pictures need the label? *Choose one.*

- **A.** 3 and 4
- **B.** All four
- **C.** 2, 3 and 4
- **D.** Only 3

**59.** A radio station in Kaduna lets a model read 9,000 log lines each night, of 40 tokens each. One call holds 128,000 tokens, of which 10,000 go to instructions and the answer. How many calls does a night need? *Choose one.*

- **A.** 4
- **B.** 9
- **C.** 3
- **D.** 2

**60.** A dairy in Hamilton has an ordering agent. The log shows:

```text
10:02  approval 5: for one order (71, 40 cans), until 10:32, by Moana
10:05  request: order 71, 40 cans, with approval 5
10:05  order 71 sent to the supplier
10:11  request: order 71, 40 cans, with approval 5
```

What should the server do with the request of 10:11? *Choose one.*

- **A.** Accept it, as the approval still fits
- **B.** Refuse it, as the approval has run out
- **C.** Refuse it, as the approval is used up
- **D.** Accept it, as Moana's signature is real
