# AI basics: 40 revision questions

> 🤖 Claude-written for the bootcamp, and written anew on 30 December 2026. No person has checked the keys yet: if one looks wrong, check the source it names and raise an issue.

Forty questions on Domain 1 of CompTIA SecAI+ (CY0-001), *Basic AI concepts related to cybersecurity*, which is 17% of that exam and of PCCD-F Paper S. They follow the exam's own three objectives: **1.1** AI types and techniques (questions 1 to 16), **1.2** data security for AI (17 to 28) and **1.3** security through the AI life cycle (29 to 40). They are for learning, so they aren't timed or graded, and none comes from a real exam.

Twenty of the questions are on six shared cases, and the others stand alone. A case holds for the questions under it, down to the next heading: look in it for the fact or the constraint that decides each question.

Answer them on [their own page](https://panaversity.github.io/learn-ai-vs-ai-cybersecurity/practice/ai-basics.html), which keeps each case on the screen beside its questions and explains each answer. Or ask your agent: *"Use the practice-questions skill on step-35-revise-weak-domains/ai-basics."* It asks them one at a time and explains each answer, too. Don't open `answers.md` first.

#### Case 1: Nine thousand messages a day

> Granby Parcels in Linkoping gets 9,000 customer messages a day. All days of the week are about alike. But the firm is growing, and the number has gone up by 5 percent a week for two months. A language model passes each message to one of five teams.
>
> A message has up to 900 tokens. A solved example is a message with its right team, and has about 250. Last year's two million messages all carry the team that dealt with them.
>
> **Constraints**
>
> 1. The model runs on the firm's own server, which has 10 GB free for its weights.
> 2. The team must be chosen within two seconds. So the prompt and the message together may have 1,200 tokens at most.
> 3. Customers get only texts whose exact wording the firm's lawyer has approved. There are 30 so far. The lawyer works on weekdays until 17:00.

**1.** The firm has tested four versions on its own messages:

```text
version               weights      bits per weight   right team
medium                14 billion   16                95%
medium, half pruned    7 billion   16                94%
medium                14 billion    4                92%
small                  4 billion   16                88%
```

Which one should it take, if it wants the best score that fits? *Choose one.*

- **A.** The medium one at 16 bits
- **B.** The small one at 16 bits
- **C.** The medium one at 4 bits
- **D.** The medium one, half pruned

**2.** The version in use still picks the wrong team for some messages. What should the firm try next? *Choose one.*

- **A.** Put one solved example for each team in the prompt
- **B.** Fine-tune it on part of last year's messages
- **C.** Put the teams' handbook of 5,000 tokens in the prompt
- **D.** Cut messages to 200 tokens, and add five solved examples

**3.** A manager wants an alarm on any day when reports of lost parcels jump. With what should a day's number be compared? *Choose one.*

- **A.** The average of the same week in last year's records
- **B.** The average of the same weekday over the last eight weeks
- **C.** The average of the last 56 days, taken together
- **D.** The average of the last seven days

**4.** Customers should get a reply within five minutes, at night too. What should the model do with each message? *Choose one.*

- **A.** Draft a reply, and pass it to the lawyer
- **B.** Choose the one of the 30 texts that fits best
- **C.** Change one of the 30 texts to suit the customer
- **D.** Write a reply from the facts in the message

#### Case 2: Loan requests near Jimma

> Four savings banks near Jimma lend to farmers. Some loan requests use the name of another person. The banks want a model that finds these false requests and holds them for a clerk.
>
> To learn the difference, a model needs at least 300 known false requests. Each bank has between 90 and 140. However it is trained, it needs 20 rounds or more.
>
> **Constraints**
>
> 1. A loan record may leave its bank only when everything that points to the member is taken out. Model files may always leave.
> 2. The banks can exchange files once a night, and the training must end within two weeks.
> 3. At most 5 of 100 good requests may be held by mistake.
> 4. A member whose request is held gets a letter the same day. It must list every check that led to the decision, so that a clerk can repeat it by hand.

**5.** How should the banks train the model? *Choose one.*

- **A.** Train in the largest bank, and copy the model to the others
- **B.** Train in all four banks, and combine the changes after each round
- **C.** Train a model in each bank, on that bank's own records
- **D.** Take out who the members are, and put all records together

**6.** A neural network is saved after every tenth round of training. The banks test each copy on requests that it has never seen:

```text
        seen in training      never seen
round   false found           false found   good held
10      72 of 100             70 of 100     2 of 100
20      84 of 100             82 of 100     4 of 100
30      95 of 100             88 of 100     7 of 100
40      99 of 100             84 of 100     9 of 100
```

Which copy should they use? *Choose one.*

- **A.** The copy after round 30
- **B.** The copy after round 10
- **C.** The copy after round 40
- **D.** The copy after round 20

**7.** Later the banks compare four kinds of model on new requests:

```text
kind of model                              false found   good held
small decision tree                        78 of 100     4 of 100
neural network                             82 of 100     4 of 100
thousand trees that vote                   86 of 100     5 of 100
neural network, and a language model
  that writes a likely reason              82 of 100     4 of 100
```

Which one should they use? *Choose one.*

- **A.** The one neural network
- **B.** The small decision tree
- **C.** The thousand voting trees
- **D.** The network with a writer

#### Single questions

**8.** By law, a customs office in Dire Dawa opens a crate in three cases. The goods are on a list of 40. The value is above a limit. Or the importer is new. The form has a field for each. The forms of ten years are stored. What should pick the crates? *Choose one.*

- **A.** A language model that is given the law
- **B.** A classifier trained on the old forms
- **C.** A short program with three checks
- **D.** A model that groups forms that are alike

**9.** A sawmill in Falun wants a model to learn its normal network traffic, and to report the rest. Logs of the whole year are there. The year's notes say:

```text
4 March        an intruder gets in (found out later)
1 June         half of the machines are replaced
20 September   the intruder is removed
20 November    today
```

From which days should the model learn? *Choose one.*

- **A.** 1 June to 20 September
- **B.** The whole year until today
- **C.** 1 January to 3 March
- **D.** 21 September to 20 November

**10.** A phone company in Labasa checks the photos of new customers. Its model learned from real photos, and from fakes that one image tool had made. A test shows:

```text
fakes from that tool            98 of 100 caught
fakes from three newer tools    41 of 100 caught
real photos                      2 of 100 refused
```

What should the team do first? *Choose one.*

- **A.** Train longer on the photos it already has
- **B.** Use a larger network with more layers
- **C.** Add more real photos to the training
- **D.** Add fakes from other tools to the training

**11.** A port in Gavle trains an agent in a simulated network, by trial and reward. Stopping an attack earns 100 points. For each attack, the moves bring on average:

```text
move                       attacks stopped   good users cut off
cut off one machine        6 of 10           1
cut off the whole network  10 of 10          20
do nothing                 0 of 10           0
```

The agent should learn to cut off one machine. What should each good user who is cut off cost? *Choose one.*

- **A.** 80 points
- **B.** 1 point
- **C.** 2 points
- **D.** 10 points

**12.** A ferry company in Visby has a chat assistant. Passengers ask which ferries sail today. The wind changes the list several times a day, and the traffic office keeps it in a database. Where should the assistant get the list? *Choose one.*

- **A.** From the system prompt, set each morning
- **B.** From a web search for the ferry line
- **C.** From the database, at each question
- **D.** From training on this year's sailings

**13.** A radio station in Lautoka lets a language model label its alerts. It calls 97 of 100 harmless, but 30 of these are not. Its answers are the same in every run. The prompt holds three examples:

```text
login from the studio at 09:02     -> harmless
backup ran twice in one night      -> harmless
printer on floor 2 is offline      -> harmless
```

What should be changed first? *Choose one.*

- **A.** Swap two of them for alerts that were real attacks
- **B.** Add ten more examples of the same kind
- **C.** Move the three examples to the end of the prompt
- **D.** Set the model's temperature to zero

**14.** An airline office in Addis Ababa has built 60 versions of a phishing model. It tried each on the same 2,000 mails, and kept the best one, with 96 percent. Staff label 500 new mails a week. The board asks how good the model is. What should the team do? *Choose one.*

- **A.** Test the chosen version again, on the 2,000
- **B.** Report the average of all the 60 versions
- **C.** Test the chosen version once, on the new mails
- **D.** Report 96 percent, as measured on the 2,000

**15.** A dairy in Ystad wants a model that finds false invoices. It has 400 invoices with the right label. Each is a row with 12 fields, such as the amount and the date. What should it train first? *Choose one.*

- **A.** A deep network on the fields
- **B.** An image model on scans of the invoices
- **C.** A small decision tree on the fields
- **D.** A GAN that makes a million more rows

**16.** A hospital in Gondar has a prompt template for incident reports. Its last line is "Cause: one sentence, required". A check of 20 reports finds a cause in each one. In 9 cases the log shows no cause at all. What should be changed first? *Choose one.*

- **A.** Add three examples with a clear cause
- **B.** Let the line accept "not in the log" too
- **C.** Drop the template, and let it write freely
- **D.** Set the model's temperature to zero

#### Case 3: Bookings that nobody meant

> Lagoon Stays in Savusavu lets houses. A model should find false bookings, about 1 in 200, on the evening before arrival. Lagoon Stays marks a false booking with 1. A partner's file marks good ones with 1.
>
> When a guest changes a booking, the system adds a row with the same number. False guests do this more often. A fault also stored some rows twice, alike in every field.
>
> A trial on its own cleaned rows found 88 of 100 false bookings, with 6 false alarms an evening. Without the free text field "wishes", it did as well.
>
> **Constraints**
>
> 1. No passport number may be in the training data. It has a column, but some guests also write it in "wishes".
> 2. The test must show how many bookings staff will check on a real evening.
> 3. The model must find 80 of 100 false bookings, with at most 10 false alarms an evening.

**17.** Which rows should be removed before training? *Choose one.*

- **A.** All rows but the last one for each booking number
- **B.** Second copies of rows that are alike in every field
- **C.** None, as the system really stored each one
- **D.** All rows but the first one for each booking number

**18.** What should happen to the data before the final training? *Choose one.*

- **A.** Drop the passport column, and keep the wishes as they are
- **B.** Drop the passport column, and mask numbers in the wishes
- **C.** Drop the passport column and the wishes field
- **D.** Put a hash in place of the numbers in the passport column

**19.** For each false booking, the model sees 199 good ones. With only a quarter of the good ones in training, another trial found 93 of 100, with 17 false alarms an evening. Where should the team use fewer good ones, if at all? *Choose one.*

- **A.** In neither of the two sets
- **B.** In the training and test data
- **C.** In the test data only
- **D.** In the training data only

**20.** After the final training, 500 of the partner's false bookings turn out to have been learned as good. The partner says that every mark in their file is right. The records show:

```text
partner's file, when sent           hash 5d20
partner's file, on arrival          hash 5d20
partner's file, when approved       hash 5d20
partner's file, read for training   hash 5d20
```

What should the team do? *Choose one.*

- **A.** Go back to the file that was approved
- **B.** Turn the partner's marks round, and train again
- **C.** Correct the 500 marks by hand, and train again
- **D.** Ask the partner to send the file again

#### Case 4: What the drawings office knows

> Bergholt Architects in Umea has an assistant that answers from project files. Each file is cut into passages, and each passage is stored with its vector. The language model is bought, and is never trained on the office's files.
>
> People join and leave projects all day. The file server always knows who may read what. The vector store gets a copy of these rights every night.
>
> **Constraints**
>
> 1. When people leave a project, they must lose its files within ten minutes.
> 2. Client files stay on the office's own servers, with everything from which their content could be worked out. Public building rules may go anywhere.
> 3. When a client leaves, all their content must be gone within 30 days. Chats are deleted automatically after 7 days.

**21.** A search finds eight passages. The file server needs one second to check each one, one after another. The answer must start within three seconds. What should decide which passages the model may read? *Choose one.*

- **A.** A list of the user's projects in the system prompt
- **B.** The file server, asked in turn about each of the passages
- **C.** Rights beside each vector, copied every five minutes
- **D.** Rights beside each vector, copied again every hour

**22.** The office's server is full. A hosting firm offers to store vectors, without the passages. What may the office move there? *Choose one.*

- **A.** All vectors, once client names are out
- **B.** No vectors, whatever their source
- **C.** All vectors, as the passages stay
- **D.** The vectors of public building rules

**23.** A client leaves on 1 March, and the office cleans up on 2 March. What must it delete by hand? *Choose one.*

- **A.** The files, passages, vectors and chats
- **B.** The files, passages and vectors
- **C.** The files, passages, vectors and the model
- **D.** The files and passages, but not the vectors

#### Single questions

**24.** A bus park in Adama reads number plates with a camera and a model. It works well by day, but often fails at dusk. Among 9,000 training photos, 20 were taken at dusk. New photos aren't possible this month. What should the team add? *Choose one.*

- **A.** Sharper copies of the photos taken by day
- **B.** Mirrored copies of the photos taken by day
- **C.** Many more copies of the 20 dusk photos
- **D.** Darker copies of the photos taken by day

**25.** A hotel group in Nadi trains a model on its firewall's log. On 1 May, the firewall got new software. Since then, the team's script finds no source address. Three lines of the log:

```text
30 April  {"time":"22:10", "source_ip":"10.4.1.7", "bytes":5120}
 2 May    {"time":"08:31", "src":"10.4.1.9", "bytes":880}
 3 May    {"time":"09:02", "src":"10.4.1.7", "bytes":4410}
```

What should the team do? *Choose one.*

- **A.** Leave out the source address in all rows
- **B.** Leave out all the rows since 1 May
- **C.** Read both names as the source address
- **D.** Fill in the most common source address

**26.** A news agency in Kalmar never prints a picture whose content was changed. In a staff photo of a street, a detector finds an AI tool's watermark. The photographer had the tool remove a parked car. The editor has their camera file, which shows the car and has no mark. What should the agency print? *Choose one.*

- **A.** The sent photo, labelled as AI-made
- **B.** The camera file, without a label
- **C.** Neither, since a watermark was found
- **D.** The sent photo, since the street is real

**27.** A textile mill in Dessie had 20,000 alerts labelled by hand. In each shift's part, at most 5 of 100 labels may be wrong. Training starts in 12 days. Experts can label 1,000 alerts a day again. Most real attacks come at night. A check of samples shows:

```text
labelled by    alerts    checked   wrong
day shift      10,000    100        2
night shift    10,000    100       24
```

What should the mill do before training? *Choose one.*

- **A.** Train on the day shift's part only
- **B.** Label both parts again
- **C.** Label the night shift's part again
- **D.** Correct the 26 labels that were wrong

**28.** A water company in Lulea wants to train on a public set of attack traffic. A university made the set. The company got its file from another site, which offers copies. It compares three hashes:

```text
the file that the company has             4be1
"version 3" on the copy site's page       4be1
"version 3" on the university's page      90cc
```

What should the company do? *Choose one.*

- **A.** Read 100 rows, and use the file if they are right
- **B.** Get the file from the university, and compare it
- **C.** Use the file for the test, but not for training
- **D.** Use the file, as its hash fits the copy site's page

#### Case 5: A model at the login page

> Lakeshore University in Hawassa has a model that finds logins with stolen passwords. For four weeks it has only written down what it would block, and nothing was blocked. Each of the four faculties has 2,000 logins a day. In every faculty, 1 good login in 200 would have been blocked by mistake.
>
> A thief is usually done five minutes after the login. From 15 to 28 September, the guests of a congress, held only once, use the university's spare network, N7.
>
> **Constraints**
>
> 1. The help desk can lift 20 wrong blocks a day. It lifts each one within ten minutes of the user's call.
> 2. Someone from the security team can look at a new case after 30 minutes on average.
> 3. The university wants to protect as many people as the help desk can cope with.

**29.** Where should the model begin to block? *Choose one.*

- **A.** In one faculty
- **B.** Nowhere, for now
- **C.** In all four faculties
- **D.** In two faculties

**30.** How should the model and the security team share the work? *Choose one.*

- **A.** The model asks, and a person decides on each block
- **B.** The model blocks, and a person looks at it afterwards
- **C.** The model asks the user by mail, and blocks on a no
- **D.** The model keeps a list, and a person reads it at night

**31.** The model now blocks in some faculties, and version 4 has run since August. On 29 September, the records show:

```text
week of    good logins blocked   of these, in N7
1 Sept     139                     0
8 Sept     142                     0
15 Sept    331                   190
22 Sept    338                   197
```

What should the university do with the model? *Choose one.*

- **A.** Leave it as it is, and watch the next week
- **B.** Train it again, with checked logins from N7
- **C.** Go back to the version that ran in the summer
- **D.** Block only at a higher score, in all networks

#### Case 6: Under every news story

> Reef News in Suva lets readers comment in English, Fijian and Hindi. A ready-made model holds hateful comments back. It can be trained again each month, if there are at least 500 new hateful comments. A few wrong ones among them do no harm, and the site has enough harmless ones.
>
> Readers can flag a missed comment. Only those who pay can do so, with one account each. In April, editors agreed with 48 of 50 flags that ten or more readers shared. The editors can label 300 comments a month. They also read 200 published comments a month, from the English pages, to see what was missed.
>
> **Constraints**
>
> 1. In the paper's own test, the model must find at least 80 of 100 hateful comments in each language.
> 2. A model file that can run program code when it is opened may not be used.
> 3. Of the models that pass, the one with the highest average over the three languages is taken.

**32.** The team has tested four models. All numbers are out of 100:

```text
model   public test   English   Fijian   Hindi   the file holds
K       96            94        71       93      weights only
L       91            92        86       89      weights and code
M       88            88        84       86      weights only
N       93            85        81       88      weights only
```

Which one should the paper take? *Choose one.*

- **A.** Model K
- **B.** Model L
- **C.** Model N
- **D.** Model M

**33.** In May, the site counts these comments:

```text
flagged by at least one reader        3,000
flagged by ten or more readers           640
read and labelled by an editor           300
```

Which ones should be used for the next training? *Choose one.*

- **A.** None of them, and the training waits until June
- **B.** Those that ten or more readers have flagged
- **C.** All those that at least one reader has flagged
- **D.** Those that an editor has read and labelled

**34.** Since 1 July, readers must sign in before they comment. In September, the chief editor asks if the model still does its job. The records show:

```text
month     comments   held back   missed, in the 200 that were read
June      40,000     1,200       1
July      22,000       660       1
August    21,000       630       1
```

What should the team do first? *Choose one.*

- **A.** Read a sample from each of the three languages
- **B.** Train the model again on the newest comments
- **C.** Hold comments back at a lower score than before
- **D.** Leave the model as it is, and go on watching

#### Single questions

**35.** A sugar company in Ba was cheated 12 times last year. The board wants to buy a model that finds false invoices in the mail. The list of the 12 cases says:

```text
10 times   an unknown caller gave a new bank account for a supplier,
           and a clerk typed it in
 2 times   a false invoice came by mail, and was paid
```

What should the company do first? *Choose one.*

- **A.** Buy a model that recognizes copied voices
- **B.** Ring the supplier's known number before a change
- **C.** Buy the model that finds false invoices in the mail
- **D.** Train the staff to recognize false invoices

**36.** A travel agency in Kiruna sorts its mail with a hosted language model, called by a fixed version number. In its own test, at least 90 of 100 mails must be right. Today is 12 June. The notes say:

```text
12 June   version 5, present prompt    94 of 100 right
12 June   version 6, present prompt    81 of 100 right
30 June   the maker switches version 5 off
```

What should the agency do now? *Choose one.*

- **A.** Move to version 6 today, with the present prompt
- **B.** Wait until 30 June, and then test version 6 again
- **C.** Rework the prompt, and test it on version 6
- **D.** Go on calling version 5 by its number

**37.** A taxi app in Mekelle has a year of logins, with the attacks marked. A thief tries hundreds of times within an hour. Weeks later another one comes, with other methods. The model must stop the thieves of next year. How should the team split the logins? *Choose one.*

- **A.** Train on odd hours, and test on even hours
- **B.** Train on all twelve months, test on the last
- **C.** Mix them all, and test on a random fifth
- **D.** Train on ten months, test on the last two

**38.** A web shop in Boras has a model that refuses 600 orders a day. A real check takes a person 4 minutes, and the staff have 10 hours a day for it. 140 of the 600 orders are large, and a mistake there costs a lot. The others are small. What should the staff do? *Choose one.*

- **A.** Check the large orders, and a few of the small
- **B.** Approve all 600, with one minute for each
- **C.** Check 150 orders that are drawn at random
- **D.** Check an order only when its customer writes

**39.** On Monday, a shipping office in Levuka changed its spam model and the step that prepares the mails for it. Step P3 writes the fields in a new order, which only version 7 knows. All old files are kept. Tests show:

```text
until Sunday    version 6, step P2    91 of 100 spam mails found
since Monday    version 7, step P3    64 of 100 spam mails found
```

What should run while the team looks for the fault? *Choose one.*

- **A.** Version 7 with step P3
- **B.** Version 6 with step P3
- **C.** Version 7 with step P2
- **D.** Version 6 with step P2

**40.** A clinic in Bahir Dar checks incoming mail with a model. One morning its server breaks down, and the repair will take until evening. Doctors need the laboratory's mails within 20 minutes. The old filter with fixed rules is still kept up to date. What should happen to the 900 mails of the day? *Choose one.*

- **A.** They wait until the model is back
- **B.** They are read by the IT staff first
- **C.** They go through the old filter
- **D.** They go to the doctors unchecked
