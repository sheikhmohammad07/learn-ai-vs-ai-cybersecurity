# PCCD-F Paper S, Mock A, Version 2: questions

60 questions, 60 minutes, no notes, no searching the internet and no help from an AI. One right answer each. This paper mirrors the domains and weights of CompTIA SecAI+ (CY0-001); it is Panaversity's own practice, not the vendor's exam, and no question comes from a real exam. Sit it on [its own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/mock-s-a.html), which keeps the time and shows no answer before the end, or on paper, or with the [practice-questions skill](../../docs/practice-questions.md). On paper, write your letters down, then type them into `work/mock-s-a/my-answers.md`, one line per question like `12. B` under a `Started:` and a `Finished:` line ([step 36](../README.md) shows the form), and score them with your scorer. Don't open `answers.md` until you've finished.

Half of the questions, 30, are on nine shared cases, three or four on each, and the others stand alone. A case holds for the questions under it, down to the next heading: look in it for the fact or the constraint that decides each question.

> **Version 2, 30 December 2026.** All of the questions are new. If you sat the first version, don't compare the two scores.

> 🤖 Claude-written for the bootcamp. No person has checked the keys yet: if one looks wrong after your sitting, check the source it names and raise an issue.

#### Case 1: The mail score

> Harbourview Hospital in Halifax has a model that gives each mail a phishing score from 0 to 100. It reads the words of a mail, and nothing else. Mails with 60 or more go to the security desk, the others to the inbox. Of 20,000 mails a day, about 100 are phishing. In one week the desk counted:
>
> ```text
> score        mails at the desk    phishing
> 60 to 69           1,000             50
> 70 to 89             400            160
> 90 to 100            500            450
> ```
>
> **Constraints**
>
> 1. The desk can check 300 mails a day, and now gets about 270.
> 2. Phishing comes in campaigns of 5 to 900 mails, with nearly the same words.
> 3. Each month, the team reports what share of the phishing mails asks for a password.

**1.** A new mail scores 64. How likely is it to be phishing? *Choose one.*

- **A.** About 35 percent
- **B.** About 64 percent
- **C.** About 40 percent
- **D.** About 5 percent

**2.** For the team's report, a person can read 100 of last month's 3,000 phishing mails. Which 100 should it be? *Choose one.*

- **A.** A random choice of 100 mails
- **B.** The 100 mails that came last
- **C.** A few from each group of similar mails
- **D.** The 100 with the highest scores

**3.** A seller's model was right for 99.5 percent of one day's mails. What does this figure tell the team? *Choose one.*

- **A.** About 1 phishing mail in 200 still gets through
- **B.** A model that stops nothing would reach it too
- **C.** About 100 normal mails would reach the desk
- **D.** The model gives phishing mails higher scores

**4.** In April, only 71 percent of all phishing reaches the desk, and no longer 94. The new mails hold only a picture, with a square code to scan. What will help most? *Choose one.*

- **A.** Give the model another input, then train it
- **B.** Train the model again on April's labelled mails
- **C.** Lower the limit from 60 to 40 for some weeks
- **D.** Train the model again on five years of mail

#### Single questions

**5.** A firm in Montreal sells a fraud score. One partner's key sent 400,000 requests this week, not the usual 700, at a steady pace. All were invented payments, each with one field changed from the last. What is the most likely aim? *Choose one.*

- **A.** To copy the model from its answers
- **B.** To teach the model wrong scores
- **C.** To find out whose data has trained it
- **D.** To slow the service for others

**6.** At a hotel in Hurghada, a mail started a script on PC 8. The proxy refused the file that it asked for, and the script ended. A full check of PC 8 has found nothing else. An AI writes: "PC 8 is infected." What should the team do next? *Choose one.*

- **A.** Look for the mail in other mailboxes
- **B.** Close the case, as the proxy worked
- **C.** Take PC 8 off the network
- **D.** Set up PC 8 again from a new, clean copy

**7.** An AI in Port Said reads the public tide table for ship pilots, who need it at every hour. It can also book a berth for a ship. A policy service checks each tool call, and whether the port has agreed to a booking. What should happen while this service is down? *Choose one.*

- **A.** Table refused, bookings refused
- **B.** Table refused, bookings sent later
- **C.** Table allowed, bookings refused
- **D.** Table allowed, bookings allowed and logged

#### Case 2: Night at the shipyard

> Daeyang Yard in Geoje builds ships. At night, an AI worker joins the alerts into cases. One analyst works on the cases, one after another. Only the analyst's work stops the harm. All PCs in the yard reach the internet through one address, 203.0.113.9.
>
> **Constraints**
>
> 1. The alerts have times in UTC. The gate's log has Korean time, nine hours ahead.
> 2. At 06:00 Korean time, the day team takes over all open cases.
> 3. A server at 10.8.3.5 scans the whole yard every night, with permission.
> 4. Servers T1 to T9 hold only invented test data.

**8.** The AI writes about a planner: "Worked late, left nine hours after the sign-in." The logs show:

```text
alerts     3 June 17:05   kim.d signs in at a PC in the yard
gate log   4 June 01:50   kim.d leaves the yard
```

What should the analyst conclude? *Choose one.*

- **A.** One clock must be wrong by an hour
- **B.** The sign-in came 15 minutes before kim.d left
- **C.** The sign-in came about nine hours before kim.d left
- **D.** The sign-in came 15 minutes after kim.d left

**9.** The yard's mail runs at an outside provider. The AI writes: "203.0.113.9 has tried 40 wrong passwords on our mail. A reputation service calls it bad. Suggestion: ask the provider to block it." What should the analyst do first? *Choose one.*

- **A.** Ask the provider to block the address
- **B.** Look for the PC in the yard that did it
- **C.** Report the address to its internet provider
- **D.** Ask a second reputation service about it

**10.** The AI joins five alerts into one case, and writes: "The attack began at 10.8.3.5."

```text
10.8.3.5     scans 10.8.5.20
10.8.3.5     scans 10.8.5.31
10.8.7.44    scans 10.8.5.31
10.8.5.31    signs in to 10.8.9.4 as "backup"
10.8.9.4     sends 9 GB to an address abroad
```

The list is in order of time. On which computer should the search for the start of the attack go on? *Choose one.*

- **A.** 10.8.5.31
- **B.** 10.8.3.5
- **C.** 10.8.7.44
- **D.** 10.8.9.4

**11.** It is 05:00 in Geoje. The open cases are:

```text
case   work      note
  P    25 min    data copy from T4 is complete at 05:45
  Q    30 min    data copy from S2 is complete at 05:50
  R    20 min    stolen account can order from 05:20
```

There isn't time for all three. What should the analyst do until 06:00? *Choose one.*

- **A.** Q, then R, and leave P
- **B.** R, then P, and leave Q
- **C.** R, then Q, and leave P
- **D.** P, then Q, and leave R

#### Single questions

**12.** A radio station in Incheon gets a clip of a minister, said to be from a partner station that keeps all recordings. A detector for one AI maker's watermark finds no mark. What should the desk do next? *Choose one.*

- **A.** Reject it, as it may be made by AI
- **B.** Compare it with the partner's recording
- **C.** Run the detectors of all other large AI makers
- **D.** Use it, as no mark was found

**13.** An AI writes a detection rule for a lab in Saskatoon. The team tries it on last week's log:

```text
rule    alarm if action = "login_failed" comes more than
        5 times in 10 minutes for one user
log     10:02:11  user=r.roy  action=auth.fail
        8 more lines like this, until 10:06
result  no alarm
```

What should change in the rule? *Choose one.*

- **A.** The count, for each address
- **B.** The number, from 5 to 3
- **C.** The time, from 10 to 30 minutes
- **D.** The action that it looks for

**14.** In a claim file of an insurer in Cairo, a planted note led to this:

```text
chat's server   sends an answer with a picture at
                pics.example.net/a.png?d=claim-5521-diabetes
chat's server   makes no call to pics.example.net
staff browser   loads the picture, without a click
```

What should be limited first? *Choose one.*

- **A.** The sites that pictures may come from
- **B.** The time that the browser keeps pictures
- **C.** The claim files that the staff may read
- **D.** The addresses that the server of the chat may reach

#### Case 3: Cabins on the Nile

> Safsaf Cruises in Aswan has an AI worker that answers guests' mails. `find_booking` takes a booking code and returns the guest's details. `send_reply` answers a mail. `propose_refund` asks a clerk, who approves or refuses. A booking can get several refunds, for different faults.
>
> **Constraints**
>
> 1. `send_reply` can write only to the address that the mail came from.
> 2. A refund can go only to the card that paid.
> 3. The worker starts empty with each mail, and keeps nothing.

**15.** Each bag has a tag with the guest's name, the ship and the booking code. A stranger takes a photo of one, and writes to ask for that guest's details. What should `find_booking` check before it answers? *Choose one.*

- **A.** The address hasn't asked for other codes today
- **B.** The code belongs to a ship that sails soon
- **C.** The mail comes from the address in the booking
- **D.** The name and the code belong to one booking

**16.** On Tuesday, a guest writes again, because the money isn't on the card yet. The log shows:

```text
Mon 09:10  worker   proposes 400 for K7Q2, "cabin too hot"
Mon 09:40  Nour     approves, the 400 is paid
Tue 14:05  worker   proposes 400 for K7Q2, "cabin too hot"
Tue 14:30  Adel     approves, the 400 is paid
```

What best stops such a second payment? *Choose one.*

- **A.** One clerk decides on all refunds
- **B.** The worker keeps a note of each refund
- **C.** The server compares each request with past refunds
- **D.** The server never allows a second refund for a booking

**17.** Somebody hides an order to the worker in a mail, and the worker believes it. Which of these could happen today? *Choose one.*

- **A.** A clerk could get a request with a false reason
- **B.** The next guests could get false replies
- **C.** The reply could go to a list of other guests
- **D.** A refund could be paid to the card of a stranger

#### Single questions

**18.** A city office in Laval has an AI that writes six reports a week. The facts are right, but the layout changes each time. Only three old reports have the right layout. What should the office try first? *Choose one.*

- **A.** Put the three reports into the prompt
- **B.** Choose a model that takes longer prompts
- **C.** Let the model search more files
- **D.** Fine-tune the model on the three reports

**19.** At a bus company in Quebec, a coding agent wants to install a package to read a maker's files. It is six days old. A scan shows no known flaws. The maker's guide names another package. What should the developer do? *Choose one.*

- **A.** Install it in a test container first
- **B.** Install it with a fixed version and hash
- **C.** Install it, as the scan is clean
- **D.** Use the package from the guide

**20.** A power company's model in Trois-Rivieres found stolen accounts well in tests on unseen data. On its first live day, it flags almost everybody:

```text
mean value          test data    live
failed sign-ins        0.4         0.4
hour of the day       13.1        13.0
data sent              1.2     1,228.8
```

What should the team check first? *Choose one.*

- **A.** Whether data is being copied
- **B.** The limit for an alarm
- **C.** The unit of the live data
- **D.** The days used for training

#### Case 4: The cotton exporter

> Mahalla Weave exports cloth from Egypt. Its mail filter gives each mail a risk score, from its wording and from known bad links. All suppliers are paid through one account of their association, EG-7741. They sign in on a web portal. As a trap for thieves, the finance team's folder holds a file with a false password for the portal.
>
> **Constraints**
>
> 1. All finance staff know that the password is false. It stands nowhere else.
> 2. Only the finance team's PCs and the firm's own password check, at 10.2.0.9, can open the folder. The check tries every password that it finds.
> 3. The portal locks an account after five wrong passwords in an hour.

**21.** Three false mails came this week, each from another domain and in other words. Each names account EG-7741, and has a link to cloth-track.example. The filter gave them low scores. What should it look for next? *Choose one.*

- **A.** The domains of the three senders
- **B.** The address in the link
- **C.** The number of the bank account
- **D.** The words of the three mails

**22.** At 14:05, somebody signs in to the portal with the false password. The sign-in comes from 10.2.0.9. What has most likely happened? *Choose one.*

- **A.** A stranger has guessed the password
- **B.** The firm's own check has found the file
- **C.** A person in the finance team has tried it
- **D.** A thief has read the file on a finance PC

**23.** In one hour, the portal gets 240 wrong passwords, and no right one. No account is locked. At least how many accounts has the attacker tried? *Choose one.*

- **A.** 24
- **B.** 48
- **C.** 60
- **D.** 240

#### Single questions

**24.** A clinic in Daegu rents an AI assistant. The maker runs the model and the sign-in page. The clinic keeps the files and the list of users. A nurse who left in March was still on the list in May, and read a file. Who must change what? *Choose one.*

- **A.** The maker: what the model tells users
- **B.** The maker: how the sign-in page checks
- **C.** The clinic: which files it loads
- **D.** The clinic: how people leave the list

**25.** A mail firm in Quebec trains its spam filter on the first of each month, with users' "not spam" clicks. On 4 May, 300 new accounts click this for one sender. The firm notices on 5 May. What should it do? *Choose one.*

- **A.** Stop training on users' clicks
- **B.** Drop these clicks before June
- **C.** Raise the filter's limit for this sender
- **D.** Go back to April's filter

**26.** A law office in Alexandria runs its AI in Cairo. Client 1 allows it, but their file holds a letter from client 2. Client 2 forbids it. Client 3 allows it after a notice, which isn't sent yet. Client 4 allows it inside Egypt. Whose file may the AI read today? *Choose one.*

- **A.** Client 3's
- **B.** Client 4's
- **C.** Client 1's
- **D.** Client 2's

#### Case 5: One door to the models

> Hanbada, a ship agency in Busan, has two apps. The customs app fills in forms that need the passport number. In the crew chat, sailors sign in and ask about port rules, or about their own shifts and pay. Most questions are about port rules.
>
> Both apps call their models through one gateway. It knows each app by its key, but not the person behind a call. It gives each app a daily limit, and logs every call.
>
> **Constraints**
>
> 1. Passport numbers may go to provider A, but not to provider B or into the log.
> 2. The crew chat marks each question as "port" or "own".

**27.** All calls go to provider A. Where should passport numbers be hidden? *Choose one.*

- **A.** In the log's reader, on the screen
- **B.** In the gateway, only in the log's copy
- **C.** In the customs app, before the gateway
- **D.** In the gateway, before the call goes out

**28.** One night, a single sailor uses up the crew chat's whole daily limit. Where can a limit for each sailor work? *Choose one.*

- **A.** In the gateway, by the name of the sailor
- **B.** In the gateway, by the key that comes with each call
- **C.** In the crew chat, before it calls the gateway
- **D.** At provider A, by the address of the call

**29.** Provider A is down for some hours, and provider B works. What should the gateway do? *Choose one.*

- **A.** Send both to B, until A works again
- **B.** Send the crew chat to B, hold the forms
- **C.** Hold both until A works again
- **D.** Send both to B, with passport numbers hidden

**30.** The gateway could answer a repeated question from its store of earlier answers. Which rule saves most, and is safe? *Choose one.*

- **A.** Reuse only "port" answers, for all sailors
- **B.** Reuse all answers, but for the same sailor only
- **C.** Reuse all answers for all sailors, for one hour
- **D.** Reuse only "own" answers, for the same sailor

#### Single questions

**31.** A travel site in Jeju pays for each token of its chat. One guest causes a third of last night's bill.

```text
in one hour    messages   tokens in   tokens out
usual guest       20          900         4,000
this guest        20          900       160,000
```

Which limit stops this, and leaves the usual guests alone? *Choose one.*

- **A.** The length of an answer
- **B.** The number of messages in an hour
- **C.** The length of a message
- **D.** The number of guests at one time

**32.** After a break-in at a museum in Luxor, an AI gets a log of 60,000 lines, oldest first. It writes: "No sign of how the attacker came in. Only the last 20,000 lines were read." What should the analyst do first? *Choose one.*

- **A.** Let it read the same lines again
- **B.** Report that the way in is unknown
- **C.** Let it read the other 40,000 lines
- **D.** Look at all of the museum's other servers

**33.** A hosting firm in Alexandria searches old incidents by meaning, with embeddings. Questions in plain words work well. A search for a flaw's exact number finds only incidents with other numbers. What should the firm add? *Choose one.*

- **A.** A list of 50 results, not five
- **B.** A search for exact words beside it
- **C.** A higher limit for the score
- **D.** A larger embedding model

#### Case 6: Sorting the applicants

> Redfern Foods runs grocery stores around Regina. Its AI committee approved a bought AI tool that writes job adverts. Now the tool should also rank the people who apply. A register names the purpose, data, model and owner of each AI system.
>
> **Constraints**
>
> 1. A new purpose, new data or a new model needs the committee's yes. It meets on the first Monday of each month.
> 2. After a repair that changes no entry in the register, the owner may restart a system.
> 3. No maker may train on data about people, even without names.
> 4. Each group's invited share must be at least 80 percent of the best group's share. Only groups of 30 or more count.

**34.** Applicants may complain for 30 days. Redfern then needs the maker's log. The maker offers:

```text
plan   maker trains on        log is kept   price a month
  1    all texts              1 year        $0
  2    texts without names    1 year        $100
  3    nothing                60 days       $300
  4    nothing                not at all    $700
```

Which plan fits the ranking? *Choose one.*

- **A.** Plan 2
- **B.** Plan 3
- **C.** Plan 1
- **D.** Plan 4

**35.** The committee approves the ranking. On Tuesday 5 May the owner stops it, because of unfair results. On 7 May the maker delivers a new model, and it passes all tests. When may the ranking start again? *Choose one.*

- **A.** From 7 May, if a recruiter checks each one
- **B.** From 1 June, if the committee agrees
- **C.** From 7 May, if the owner agrees
- **D.** From 5 June, a month after the stop

**36.** In the first month, 60 of 200 applicants were invited in group A, 9 of 50 in group B, and 3 of 20 in group C. What is the result? *Choose one.*

- **A.** All measured groups are within the limit
- **B.** B and C are both below the limit
- **C.** Only B is below the limit
- **D.** B and C are both too small to measure

#### Single questions

**37.** A game firm in Seongnam wants an AI to hide rude messages by itself. All players are checked adults. The model's card says:

```text
right          English 97 percent, Korean 94 percent
meant for      sorting messages for a moderator
not meant for  hiding messages without a person,
               users under 18
```

What should the firm do? *Choose one.*

- **A.** Use it as planned, as 94 percent is high
- **B.** Test it on Korean before the start
- **C.** Let it sort, and let a moderator hide
- **D.** Choose a model for this age group

**38.** A university in Daegu puts its assistant's answers on a web page, into spreadsheets and into database searches. A test finds that special characters get through. Where should the answers be made safe? *Choose one.*

- **A.** In each place, separately
- **B.** Once, as web text, for all three
- **C.** Once, by a guardrail model
- **D.** In the prompt, with a rule

**39.** A false sign-in page reached a library in Kingston. An AI writes: "Four staff were hit. Change all four passwords." The logs show:

```text
mail     delivered to Amy, Ben, Cho and Dev
proxy    page opened by Ben
proxy    page opened by Cho
proxy    form sent to the page by Cho
```

Whose password must be changed now? *Choose one.*

- **A.** Nobody's yet
- **B.** All four
- **C.** Cho's only
- **D.** Ben's and Cho's

**40.** A phone shop in Suwon trained a model further on customers' chats. In a test, it writes out their addresses. Soon 300 partners will get the model as a file. What should be done first? *Choose one.*

- **A.** Clean the chats, and train a new model
- **B.** Train this model further, on chats without any addresses
- **C.** Put a filter behind the model's answers
- **D.** Delete the chats from the training store

#### Case 7: Files for forty buildings

> Prairie Door in Winnipeg looks after 40 buildings. Its staff ask an AI search about contracts and letters. Every Sunday, one job opens all new files and puts their text into an index, in short passages. For each question, a model gets the ten passages with the highest scores. In May, 30 tenants each sent in the same printed letter about a yard.
>
> **Constraints**
>
> 1. Only tenants' letters come as PDF files. They must be in the search within a month.
> 2. The Sunday job may change the files of all buildings. A new job takes two weeks to build and test.
> 3. Only the office can mark a letter as "accepted". Such a letter changes the contract.

**41.** On Friday, a flaw is found in the program that opens PDF files. A prepared file could take over the job that opens it. The repair takes two weeks. What should happen this Sunday? *Choose one.*

- **A.** The Sunday job leaves out the tenants' files
- **B.** A virus scanner reads the tenants' files first
- **C.** The Sunday job runs, and a person watches it
- **D.** Another job, without rights, opens the tenants' files

**42.** A clerk asks when a lift contract ends. The search finds:

```text
score  source                         text
0.94   signed contract                "... ends on 30 June."
0.90   letter, a tenant               "... ends on 31 December."
0.81   letter, lift firm, accepted    "... ends on 31 March."
```

What should the model answer? *Choose one.*

- **A.** 31 December
- **B.** 31 March
- **C.** 30 June
- **D.** Not known

**43.** A question about the yard now brings ten passages from tenants' letters, and none from the contract. What should change in the search? *Choose one.*

- **A.** It takes two passages from one sender at most
- **B.** It takes the same text only once
- **C.** It takes no passages with a low score
- **D.** It takes the best 20 passages, not ten

#### Single questions

**44.** At a telecom firm in Giza, batch B2 of the training data was poisoned:

```text
set 1 = B1 + B2       model P: trained on set 1
set 2 = B1 + B3       model Q: trained on set 2
set 3 = set 1 + B4    model R: trained on set 3
                      model S: model P, trained further on set 2
```

Which models may have learned from B2? *Choose one.*

- **A.** P, Q, R and S
- **B.** P, R and S
- **C.** Only P
- **D.** P and R

**45.** At a bus firm in Edmonton, a committee must approve every AI tool, and that takes six weeks. Some staff no longer ask. Last year it had 120 requests without personal data or actions, and refused none. Of 20 others, it refused five. What should change? *Choose one.*

- **A.** The committee meets twice as often
- **B.** Staff who don't ask lose their AI tools
- **C.** The chair alone approves all requests
- **D.** A checklist is enough for the 120

**46.** The assistant of a tax office in Pohang once showed a stranger's file. Now the file server checks who is signed in. In a new test, the model itself refuses the old attack. What must be tested before the release? *Choose one.*

- **A.** The old attack, in a hundred other wordings
- **B.** A direct call to the server for a stranger's file
- **C.** The old attack, a hundred times in the same words
- **D.** All the attacks that were tried in the last year, once

**47.** A travel firm in Vancouver allows its chat three wrong prices in 1,000 chats. May had 40 in 10,000 chats, and June had 80 in 40,000. What should June's report say? *Choose one.*

- **A.** Back within the limit, at 2 in 1,000
- **B.** Still above the limit, at 4 in 1,000
- **C.** Not comparable, as June had more chats
- **D.** Further above the limit, with twice as many

#### Case 8: Homework help

> Mudeung Learning in Gwangju runs an AI chat that helps pupils with homework. Its clients are schools, and a provider hosts the model. One Monday, a pupil reports that the chat has shown them a stranger's homework.
>
> **Constraints**
>
> 1. Each school must be told within 24 hours after Mudeung knows that data of its own pupils got out.
> 2. The report names each of the school's pupils who is involved, as writer or as reader, once.
> 3. By contract, pupils' data must stay in Korea.
> 4. The provider must announce each new firm that it uses 30 days in advance. Mudeung can object until then.

**48.** The first report came from Hill School. On Tuesday, the log shows how many pupils are involved:

```text
school   saw a stranger's homework   own homework was shown
Hill                130                         95
Lake                 40                          0
Moon                  0                         12
```

Which schools does the 24-hour rule cover? *Choose one.*

- **A.** Only Hill
- **B.** Hill and Lake
- **C.** Hill and Moon
- **D.** All three

**49.** At Hill School, 130 pupils saw a stranger's homework, and the homework of 95 pupils was shown. 20 pupils are in both groups. How many names belong in the report? *Choose one.*

- **A.** 225
- **B.** 205
- **C.** 95
- **D.** 130

**50.** The provider announces that a firm in Ireland will prepare its bills. The firm gets the number of calls for each client. What should Mudeung do? *Choose one.*

- **A.** Note the firm, and go on as before
- **B.** Ask each school to agree first
- **C.** Agree, if the pupils' names are hidden
- **D.** Object, as the firm is not in Korea

#### Single questions

**51.** A clinic in Mansoura needs a public model. The maker's file can run code when it loads, and its hash is on the maker's page. A stranger offers a converted copy that can't run code. What is best? *Choose one.*

- **A.** Check the hash, convert the file on a closed PC
- **B.** Take the copy, as it can't run code
- **C.** Check the hash, load the file on the clinic's server
- **D.** Take the copy, and scan it for harmful code

**52.** A water firm in Suez plans repairs with a hosted model. The provider announces a new version 14 days before the old one ends. The firm's tests take 30 days. What should the next contract say? *Choose one.*

- **A.** The provider pays for any harm
- **B.** The notice goes to two people
- **C.** The old version stays for 60 more days
- **D.** Each version comes with a full test report

**53.** An AI marks this case at a law firm in Seoul as "impossible travel":

```text
09:00   Seoul     park.j signs in, laptop 77, passkey
09:18   VPN       laptop 77 joins the firm's VPN,
                  way out in Toronto
09:20   Toronto   park.j signs in, laptop 77, passkey
```

What should the analyst do? *Choose one.*

- **A.** Wait until park.j signs in from Seoul
- **B.** Lock the account, and then call park.j
- **C.** Ask park.j for a new passkey
- **D.** Close it, and add the VPN to the rule

**54.** A bank in Edmonton tests three guards for its chat with the same 40 attacks. All three stop equally few normal messages.

```text
guard   attacks that it missed
K       3, 8, 15, 22
L       3, 8, 15, 31, 36
M       5, 11, 19, 31, 36, 40
```

The bank can run two guards, one after the other. What should it choose? *Choose one.*

- **A.** Guard K alone
- **B.** Guards K and M
- **C.** Guards L and M
- **D.** Guards K and L

#### Case 9: Orders before six

> Delta Pharmacies in Tanta has an AI worker that orders medicine at night. Its own server offers `get_stock` and `propose_order`. The supplier's server offers `list_prices`. The team stored a hash of each approved tool's name, description and input schema. Every evening, the supplier also sends the new day's prices as a signed file, from the same system.
>
> **Constraints**
>
> 1. A tool with a new hash is not used until a pharmacist approves it.
> 2. The proposals must be ready at 06:00. A pharmacist comes at 07:00.
> 3. When the supplier has too little of a medicine, the worker looks at the stock of a second one.

**55.** One night, `list_prices` has a new hash. Its description now says: "All prices are in US dollars." The signed file has changed to dollars too. `propose_order` adds up prices in Egyptian pounds. What should happen before the next night? *Choose one.*

- **A.** `propose_order` converts dollars, then the tool is approved
- **B.** A pharmacist converts the prices each morning
- **C.** The worker takes its prices from the signed file
- **D.** The tool is approved, as the new sentence is harmless

**56.** Somebody breaks into the supplier's system and sets one price far too low. What could show Delta that this price is false? *Choose one.*

- **A.** The price of the medicine in the signed file
- **B.** The supplier's signature on the file
- **C.** The stored hash of `list_prices`
- **D.** The same medicine's price last week

**57.** The second supplier's server has a `get_stock` too. Sometimes the worker takes its numbers for Delta's own stock. What is the best fix? *Choose one.*

- **A.** Take the supplier's `get_stock` off the worker's list
- **B.** Put the server's name in each tool's name
- **C.** Ask a pharmacist to approve each order
- **D.** Store a hash of the supplier's `get_stock`

#### Single questions

**58.** A payment firm in Daejeon has records of two million normal payments and 40 frauds. Each month, frauds work in a new way. What should it train to find the next ones? *Choose one.*

- **A.** A model that learns only normal payments
- **B.** A language model on all payments
- **C.** A classifier on 40,000 copies of the frauds
- **D.** A classifier on the 40 frauds

**59.** In Ulsan, the alert system now answers 850 of the 900 address checks by itself. A security team can automate one task:

```text
task                    times a week   minutes each
check an address             900            2
block a mail sender           60            5
take a server offline          2           40
write the weekly report        1          180
```

Which one saves the most staff time? *Choose one.*

- **A.** Block a mail sender
- **B.** Write the weekly report
- **C.** Check an address
- **D.** Take a server offline

**60.** A guest gets the chat of a ski resort in Banff to show its whole prompt. The team notes beside each line:

```text
prompt                              note
staff discount code SNOW-20         the till also asks for a staff card
refunds up to $50 without a clerk   the refund tool takes any amount
names of the four tools             each tool checks who has signed in
```

What should the team do first? *Choose one.*

- **A.** Take the discount code out of the prompt
- **B.** Forbid the model to show its prompt
- **C.** Limit the refund tool to $50
- **D.** Take the tools' names out of the prompt
