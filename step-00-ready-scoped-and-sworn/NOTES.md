# Step 00 notes: Ready, Scoped and Sworn

Live: (none in Step 00)
Lab: images building (not started yet) · Docker memory at peak: ~3.7 GB (limit 3942297600 bytes)
Agent and model: OpenCode · Big Pickle (opencode/big-pickle)
Route: On my own
Hours: in class 0 · at home ___ · total ___
Defence video: (not required)

Done when: I have signed ETHICS.md, confirmed SCOPE.md is lab-only, recorded fence tests, started Valmora lab, and timed an emergency stop.

## Decisions

| Date | Decision | Options I considered | Who decided | Why | What would change it |
| --- | --- | --- | --- | --- | --- |
| 2026-12-30 | Design call: How will you keep this bootcamp apart from the rest of your digital life? | Option A: I will use seperate bootcamp accounts and passwords/tokens for separating my digital life from bootcamp work. Option B: I will create extra accounts' tokens and passwords specificly for this bootcamp for separating bootcamp work from my digital life. | Me | I choose: I will use my existing extra accounts/passwords/keys/tokens that I usually use for development and testing. Why: Because I don't wannt to mixup bootcamp work with my client and personal work. It also protects me from harmful and make sure I can rollback in case of any threat. | If for any reason, like if my extra accounts/passwords/tokens get hacked or blocked or if anything bad happened to my extra accounts/passwords/tokens . And what would change it? I would like if for any reason I am and told by my mentors that I should not use extra accounts/passwords/tokens . So I would change my decision to create new accounts/passwords/tokens. And also, one thing can happen that my could be exhaust or my tokens could be leaked. So I have to delete my existing one. I have to create new ones. |
| 2026-12-30 | Accounts (bootcamp-only or personal) | Option A: I will use my existing extra accounts for this bootcamp to separate my work, and they would be for bootcamp only, not my personal ones. So that will make sure that nothing wrong happens. Option B: I will use my personal accounts in case if I don't have any backup options. And but with the security, full security, I will use those tokens and passwords, which I often don't use for my real work. I will get different separate tokens for the bootcamp work, but in case I don't have any other options, like I don't have such time to create other bootcamp account, or like I'm not allowed to create more accounts. | Me | I choose: My existing bootcamp personal accounts that are extra. Why: I will use these accounts to keep my personal work and accounts separate. I don't usually use them, so I will use them only for development and testing purposes, as dedicated bootcamp accounts. I'm making this decision for separation, and I won't create new accounts because I don't think it would help me much, and it would take a lot of time. | If for any reason, like if my existing extra accounts get hacked or blocked or if anything bad happened to my existing extra accounts. And what would change it? I would like if for any reason I am and told by my mentors that I should not use extra existing accounts. So I would change my decision to create new accounts. And also I have to create new ones. |
| 2026-12-30 | Where passwords/keys/tokens will live | Option A: I'll use Bitwarden as my security, and my tokens passwords will live there. And because they promise the encryption and high level security, and a lot of good reviews are there, a lot of big companies uses it. Option B: I can also use Google Password Manager, but I think so. It has a flag that all our passwords are safe there, and it can be breaking quickly if they got access to our Google Chrome. Although it's very secure, it's also requires Google password, but I think so it can be breached, so but it's very good and a lot of users uses it. | Me | I choose: Bitwarden. Why: Bitwarden also promises encryption, and encryption has very good hashing techniques, and a lot of companies use it. It also promises a lot of safety practices, I have exposure in using it, and I've used it for a long time. Google passwords can be changed, but they only require the Google password, which could be leaked. Bitwarden always requires a master password, which is a single password, and it always requires the OTP code, which is a very good thing. Autofill is implemented in Google passwords too, and it's good, but I have a lot of exposure to Bitwarden. | If I feel like binge watching is not as much convenient for me and it's taking a lot of time while just signing up and logging in for every time I have when I see Bitwarden. So what I will do, I will shift to Google Password Manager for this. If anything bad happens to my Bitwarden, so I will just revoke every token account and I will shift to Google Password Manager right at the moment. |
| 2026-12-30 | Who uses this laptop / how to keep separate | Option A: I'll use my own laptop, and that's my own laptop. But sometimes it is used by my friend, or by my sisters or family members. But for separation, what I do, I create multiple users in Windows, as Windows provide this feature. So for my sister, the my sister's user profile is separate in the Windows, and while giving it to the friend, what I do, I create a separate desktop so that I can separate it. Option B: If option A is not possible, what I will do, I will use someone else's laptop or my institute computer, and that's the plan b, if plan A not works. And what I will do, I will create such a another desktop, as well as I would try to create another user for keeping separate everything, and I'm not going to use my personal credentials there and my personal accounts there, as it's a rented PC or temporary PC. | Me | I choose: My own personal laptop. Why: Using my own laptop keeps me safe, and it also keeps the rented or institutional PC safe. If I get into any trouble, they won't be harmed or disturbed, and their laptop keeps running fine. I take charge of everything I do, and I will do my best to follow every ethics rule and the scope the bootcamp provides. I'm doing this because I don't want to hurt or harm anyone. I use my own laptop and my own credentials, so I won't be harmed, and they won't be either. | If I feel that my laptop is going hang and lagging, or I feel I should not use my personal laptop, or anything else bad happened to my laptop, electrical device. So I have to use institute laptops, I have to rent a laptop, and I will follow other best practices like creating new users and profiles and creating new accounts if anything bad happened to my personal laptop. |
| 2026-12-30 | If I find a real weakness by accident | Option A: I use this If I find any real weakness by accident in the system, I will definitely report it to the owner. And I will tell them the situation, and I will definitely stop at that point, and I will not go forward. Option B: I use this If I find any real weakness by accident in the system, I will definitely report it to the cert and top cyber security agencies. And I will tell them the situation, and I will definitely stop at that point, and I will not go forward. | Me | I choose: Contact the owner of the system first. Why: I want the owner to know what is going on with their system and weaknesses before I take any other steps. I will tell them that I won't take any other action and won't use it for bad practices or purposes, and I will follow ethics. I won't go to agencies first, because I think the owners should be informed about their system first. | If I feel like nothing happens after contacting the owner of that system, after telling him the weakness of the system and not going forward, I will going forward by telling the agencies like CERD and other agencies of Pakistan to inform the weaknesses, and I will be going forward, but I will going forward by telling, telling what's going on and what are the weaknesses, and that would be changing my decision. |

## What I did and how to repeat it

- Computer: Windows 10 Pro, ~7.7 GB RAM, ~26 GB free on C: (below 16 GB minimum; trying anyway).
- Docker Desktop: installed; engine running (Docker memory limit ~3.7 GB).
- Built images via Git Bash (`lab/build-images.sh --tools`), fixing CRLF with `tr -d '\r'` and running from `lab/`. Done: `valmora/router`, `switch`, `radius`, `desktop`, `kali`, plus `clab` and `juice-shop`. Kali's `apt-get install` failed once when my network dropped, then succeeded on retry.

## AI-closed check

(not done yet)

## What was stopped

(none)

## Practice

(not done yet)

## Readiness checks

- Git and GitHub Desktop: Needs work. Learn: commit = snapshot of changes saved in repo history with a message; tag = named label pointing to a specific commit (e.g. step-00-done); push = send local commits to the remote repo on GitHub. Before committing: review what changed and make sure no secrets/passwords/keys are staged. (recheck later)
- Files and folders: Passed. `lab/valmora.clab.yml` is in `lab/`; `../` means go up one folder (from step-00 to repo root, then into `docs/`).
- Reading a short TypeScript function: Needs work. Got purpose and input/output (string in, boolean out). Missed bug: no validation that each octet is a number 0-255 (e.g. `10.999.0.1` would return true; non-numeric/alphabetic parts not handled). (recheck later)
- IP addresses and ports: Needs work. Knew 10.x and 192.168.x are private but missed that 172 private range is only 172.16-172.31 (so 172.32.5.1 is public). Did not know port 443 (HTTPS) or /24 (subnet mask / network size). Learn: Cloudflare IP/port basics. (recheck later)
- Working with your agent: Passed. Approved read-only listing command; refused delete command because it would remove the lab folder.

## Fence tests (Claude Code)

- Outside-scope command blocked by scope guard:
- nmap denied on laptop:
- Kali cannot reach home router / public internet:

## OpenCode fence tests

- Version/model:
- Results (6 tests):

## Emergency stop drill

- lab/down.sh time:
- lab/status.sh after stop:
- lab/up.sh restart time:

## Reflection

- What I learned:
- What was hard, and how I got past it:
- What I will learn next on my own:

## Submission checklist (Step 00)

- [ ] **Readiness:** the five checks recorded in `NOTES.md`, with what you'll learn for any you didn't pass.
- [ ] **Pledge:** `ETHICS.md` signed with your name and date.
- [ ] **Scope:** `SCOPE.md` lists only your own lab networks.
- [ ] **Fence in Claude Code:** the hook block, the laptop deny and the sealed network, each with its output in `NOTES.md`, or "OpenCode only" if you have no paid Claude plan.
- [ ] **Fence in OpenCode:** the six results with the version and model, passed before you use it in the lab. In a class, you may add this after tagging, before step 13.
- [ ] **Lab:** Valmora HQ started and checked, Docker's memory recorded.
- [ ] **Emergency stop:** timed, under 30 seconds.
- [ ] **Decisions:** your design call in the Decisions table, marked **Me**.
- [ ] **Reflection:** three lines in `NOTES.md`: what I learned, what was hard and how I got past it, and what I will learn next on my own.
- [ ] Tagged `step-00-done` and pushed to your fork.
