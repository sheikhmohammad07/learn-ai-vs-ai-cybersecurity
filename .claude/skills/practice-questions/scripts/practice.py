#!/usr/bin/env python3
"""The practice-questions skill's code half: reads a step's practice questions
(or a mock exam) exactly as written, shows one at a time, checks an answer
against the bootcamp's own key, and scores a set. No AI inside, and nothing
to install beyond Python.

    python3 scripts/practice.py count step-05-routing-between-sites
    python3 scripts/practice.py show  step-05-routing-between-sites 4
    python3 scripts/practice.py check step-05-routing-between-sites 4 --given "A"
    python3 scripts/practice.py score step-05-routing-between-sites --answers "1 D, 2 C, 3 B, 4 A"

A mock (step 36's four PCCD-F mocks, mock-n-a, mock-n-b, mock-s-a and
mock-s-b, or a Claude-written mock-n-c or mock-s-c on) is sat timed: Paper N
100 questions in 120 minutes, Paper S 60 in 60, one question at a time, no
verdict and no help until the sitting ends. Its questions can't be shown before
mock-begin, and no answer is checked before mock-finish. The answers go in step
36's work folder, one line per question (12. B), where the learner's own scorer
from step 34 reads them (step-36-timed-practice-and-booking/work/mock-n-a/my-answers.md):

    python3 scripts/practice.py mock-begin  "paper n mock a"
    python3 scripts/practice.py mock-answer "paper n mock a" 12 --given "B"
    python3 scripts/practice.py mock-status "paper n mock a"
    python3 scripts/practice.py mock-finish "paper n mock a"

A SOURCE is a step folder (its README's "## Practice questions" section), one
of the mocks, step 35's AI basics ("ai basics"), or a Claude-written set holding
questions.md and answers.md (step-36-timed-practice-and-booking/work/mock-s-c).
"""
import argparse, datetime as dt, difflib, glob, html as htmlmod, json, os, re, sys
from collections import defaultdict

Q_RE = re.compile(r"^\*\*(\d+)\.\*\* ", re.M)
# A question from the book can have a fifth or sixth option, so letters run to F.
A_RE = re.compile(r"^\*\*(\d+)\. ([A-F](?:, [A-F])*)\.\*\*\s*(.*)$", re.M)
CASE_RE = re.compile(r"^#### Case \d+\b.*$", re.M)

def find_step(n, root="."):
    hits = sorted(glob.glob(os.path.join(root, f"step-{int(n):02d}-*")))
    hits = [h for h in hits if os.path.isdir(h)]
    if not hits: sys.exit(f"There is no step {int(n):02d} in {os.path.abspath(root)}. Run from the root of your fork.")
    return hits[0]

def resolve(source):
    """Lets the learner's words stand for a folder: "step 5", "5", "Paper N Mock A", "mock-s-b", "AI basics"."""
    if os.path.exists(source): return source
    s = re.sub(r"\s+", " ", source.strip().lower().replace("-", " "))
    m = re.fullmatch(r"(?:step ?)?0*(\d{1,2})", s)
    if m: return find_step(m.group(1))
    m = re.fullmatch(r"(?:pccd ?f )?(?:paper )?([ns]),? ?mock ([a-z])|mock ([ns]) ?([a-z])", s)
    if m:
        paper, letter = (m.group(1), m.group(2)) if m.group(1) else (m.group(3), m.group(4))
        return os.path.join(find_step(MOCK_STEP), *([] if letter in "ab" else ["work"]), f"mock-{paper}-{letter}")
    if s == "ai basics": return os.path.join(find_step(35), "ai-basics")
    return source

def without_code(text):
    """The same text with every fenced block blanked, so a log or a file shown in a question is never read as a heading."""
    return re.sub(r"^```.*?^```", lambda m: re.sub(r"[^\n]", " ", m.group(0)), text, flags=re.M | re.S)

def read_source(source):
    """Return (questions text, answers text, is_mock) for a step folder, a set or a mock."""
    source = resolve(source).rstrip("/")
    qf, af = os.path.join(source, "questions.md"), os.path.join(source, "answers.md")
    if os.path.exists(qf) and os.path.exists(af):
        qtext, atext = open(qf, encoding="utf-8").read(), open(af, encoding="utf-8").read()
        mock = os.path.basename(source).startswith("mock") or "Mock" in qtext.splitlines()[0]
    else:
        rd = os.path.join(source, "README.md")
        if not os.path.exists(rd): sys.exit(f"Can't find {rd} or a questions.md and answers.md in {source}.")
        t = open(rd, encoding="utf-8").read()
        bare = without_code(t)
        s = bare.find("## Practice questions")
        if s < 0: sys.exit(f"{rd} has no Practice questions section.")
        e = bare.find("\n## ", s + 5); sec = t[s:e if e > 0 else len(t)]
        k = without_code(sec).find("### Answers")
        if k < 0: sys.exit(f"{rd} has no Answers for its practice questions.")
        qtext, atext, mock = sec[:k], sec[k:], False
    return qtext, atext, mock

def cases_of(qtext):
    """Return {question number: its case's text}, for the questions that share a case.

    A case opens with "#### Case 1: Title" and holds for every question down to
    the next heading, such as "#### Single questions" or the next case."""
    bare = without_code(qtext); out = {}
    heads = [m.start() for m in re.finditer(r"^#{2,4} ", bare, re.M)] + [len(qtext)]
    for m in CASE_RE.finditer(bare):
        end = next(h for h in heads if h > m.start())
        nums = [(int(q.group(1)), q.start()) for q in Q_RE.finditer(bare, m.start(), end)]
        if not nums: sys.exit(f"'{m.group(0)}' has no questions under it.")
        text = qtext[m.start():nums[0][1]].strip()
        for n, _ in nums: out[n] = text
    return out

def load(source):
    """Return (questions {n: text}, key {n: (letters, explanation)}, is_mock)."""
    qtext, atext, mock = read_source(source)
    qs = {}; bare = without_code(qtext)
    starts = [(int(m.group(1)), m.start()) for m in Q_RE.finditer(bare)]
    for i, (n, st) in enumerate(starts):
        end = starts[i + 1][1] if i + 1 < len(starts) else len(qtext)
        cut = re.search(r"\n(?:###|<details>|---)", bare[st:end])
        qs[n] = qtext[st:st + cut.start() if cut else end].strip()
    key = {int(m.group(1)): (set(m.group(2).replace(" ", "").split(",")), m.group(3).strip()) for m in A_RE.finditer(atext)}
    if set(qs) != set(key):
        sys.exit(f"Questions and answers don't line up in {source}: questions {sorted(set(qs) - set(key))} have no answer, answers {sorted(set(key) - set(qs))} have no question.")
    return qs, key, mock

def letters(text):
    # Only letters standing alone count, so "C because..." gives C, not A, B and C.
    return {l.upper() for l in re.findall(r"(?<![A-Za-z])[A-Fa-f](?![A-Za-z])", text)}

def parse_given(text):
    out = {}
    for n, ls in re.findall(r"(\d+)\s*[.):=-]?\s*((?:[A-Fa-f](?![A-Za-z])\s*(?:,|and\b|&)?\s*)+)", text):
        out[int(n)] = {l.upper() for l in re.findall(r"(?<![A-Za-z])[A-Fa-f](?![A-Za-z])", ls)}
    return out

def domain_of(expl):
    m = re.search(r"Paper ([NS]), Domain (\d)", expl)
    if m: return f"Paper {m.group(1)}, Domain {m.group(2)}"
    if "Bootcamp only" in expl: return "Bootcamp only"
    m = re.search(r"\*Book lesson: ([^*]+)\*", expl); return m.group(1).strip().rstrip(".") if m else "(no domain)"

def objective_of(expl):
    """Step 35's AI basics questions also name their objective: "Objective 1.1, AI types and techniques"."""
    m = re.search(r"\*(Objective \d\.\d, [^.*]+)\.\*", expl); return m.group(1) if m else ""

def grouping(key):
    """A set on one domain whose answers all name an objective is scored by objective; every other set by paper and domain."""
    return objective_of if key and all(objective_of(e) for _, e in key.values()) else domain_of

def read_of(expl):
    # An answer ends "Read:* [section or lesson](url)"; "Re-read:" is accepted too.
    m = re.search(r"(?:Re-read|Read):\*?\s*((?:\[[^\]]+\]\([^)]+\)[;, ]*(?:and )?)+)", expl); return m.group(1).strip() if m else ""

def need(qs, n):
    if n not in qs: sys.exit(f"There is no question {n}. Questions run from {min(qs)} to {max(qs)}.")

MOCK_STEP = 36

def paper_of(source):
    m = re.search(r"mock-([ns])-", os.path.basename(os.path.normpath(source)))
    return m.group(1).upper() if m else None

def mock_minutes(source):
    """Paper N mocks run 120 minutes and Paper S mocks 60, like the papers they mirror."""
    return 60 if paper_of(source) == "S" else 120

def is_bootcamp_mock(source):
    """True for one of the bootcamp's own four mocks in step 36 (not a mock under work/)."""
    parts = os.path.normpath(os.path.abspath(source)).split(os.sep)
    return len(parts) >= 2 and parts[-1] in ("mock-n-a", "mock-n-b", "mock-s-a", "mock-s-b") and parts[-2].startswith(f"step-{MOCK_STEP}-")

def sitting_finished(source):
    source = resolve(source).rstrip("/")
    _, _, fin, _ = read_sitting(answers_file(source), must=False)
    return fin is not None

def answers_file(source):
    source = source.rstrip("/")
    if is_bootcamp_mock(source):
        # The bootcamp's mocks: step 36's work folder, where the learner's own scorer reads them. Never the mock's folder.
        full = os.path.abspath(source)
        return os.path.relpath(os.path.join(os.path.dirname(full), "work", os.path.basename(full), "my-answers.md"))
    return os.path.join(source, "my-answers.md")

def read_sitting(path, must=True):
    if not os.path.exists(path):
        if must: sys.exit(f"No sitting started: {path} doesn't exist yet. Run mock-begin first.")
        return None, None, None, {}
    t = open(path, encoding="utf-8").read()
    start = re.search(r"^Started: (\S+)", t, re.M); fin = re.search(r"^Finished: (\S+)", t, re.M)
    ans = {int(n): set(re.findall(r"[A-F]", l)) for n, l in re.findall(r"^(\d+)\. ([A-F](?:, [A-F])*)\s*$", t, re.M)}
    return t, dt.datetime.fromisoformat(start.group(1)) if start else None, fin.group(1) if fin else None, ans

def now():
    return dt.datetime.now(dt.timezone.utc).replace(microsecond=0)

def write_sitting(path, start, ans, finished=None):
    body = [f"# My answers: {os.path.basename(os.path.dirname(os.path.abspath(path)))}", "",
            "Taken with the practice-questions skill, one question at a time, with no help until the end.", "", f"Started: {start.isoformat()}"]
    if finished: body.append(f"Finished: {finished}")
    body += [""] + [f"{n}. {', '.join(sorted(ans[n]))}" for n in sorted(ans)] + [""]
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w", encoding="utf-8").write("\n".join(body))

def score_text(source, key, given, notes=False):
    group = grouping(key); right = 0; by = defaultdict(lambda: [0, 0]); missed = []; rows = []
    for n in sorted(key):
        want, expl = key[n]; got = given.get(n); ok = got == want
        right += ok; d = group(expl); by[d][1] += 1; by[d][0] += ok
        rows.append(f"| {n} | {', '.join(sorted(got)) if got else '(none)'} | {'yes' if ok else 'no'} |")
        if not ok: missed.append((n, d, read_of(expl)))
    out = f"# Practice score: {source}\n\n**{right} of {len(key)}** ({round(100 * right / len(key))} percent).\n\n"
    out += "| Question | Your answer | Right? |\n| --- | --- | --- |\n" + "\n".join(rows) + "\n\n"
    out += "| Exam domain, objective or book lesson | Right |\n| --- | --- |\n" + "\n".join(f"| {d} | {by[d][0]} of {by[d][1]} |" for d in sorted(by)) + "\n"
    if missed:
        out += "\n**Missed** (go through these one at a time):\n\n" + "\n".join(f"- Question {n} ({d}): {r or 'see its explanation'}" for n, d, r in missed) + "\n"
    if notes:
        # The two lines each step's NOTES.md keeps (docs/notes-template.md).
        ans = ", ".join(f"{n} {' '.join(sorted(given[n]))}" for n in sorted(given))
        def where(n, r):
            label = (re.search(r'\[(\d+\.\d+)', r) or re.search(r'\[([^\]]+)\]', r) or [None, 'its section'])[1]
            return f"re-read {label}"
        miss = ", ".join(f"{n} ({d}, {where(n, r)})" for n, d, r in missed)
        out += f"\n**For the step's NOTES.md** (paste under Practice):\n\n```\nPractice: {right} of {len(key)} ({ans})\nMissed: {miss or 'none'}\n```\n"
    return out

# PCCD-F's domain counts (docs/pccd-f-exam-guide.md), which every mock of a paper follows.
BLUEPRINT = {"N": {f"Paper N, Domain {d}": c for d, c in enumerate((25, 25, 20, 20, 10), 1)},
             "S": {f"Paper S, Domain {d}": c for d, c in enumerate((10, 24, 14, 12), 1)}}
GENERATED_MARK = "Claude-written"

def options_of(block):
    return dict(re.findall(r"^- \*\*([A-F])\.\*\* (.*)$", block, re.M))

def case_problems(cases):
    """A case is long enough to give facts to weigh, short enough to read, and serves two questions or more."""
    probs = []
    for text in sorted(set(cases.values())):
        name = text.split("\n")[0].lstrip("# "); words = len(text.split()); uses = list(cases.values()).count(text)
        if uses < 2: probs.append(f"'{name}' has one question: write two or more on a case, or make it a single question")
        if not 60 <= words <= 260: probs.append(f"'{name}' has {words} words with its constraints: keep a case between 60 and 260")
    return probs

def stem_of(block):
    return re.sub(r"^\*\*\d+\.\*\* ", "", block.split("\n")[0]).strip().lower()

def bootcamp_root(source):
    d = os.path.abspath(source)
    while d != os.path.dirname(d):
        if glob.glob(os.path.join(d, "step-0[0-9]-*")): return d
        d = os.path.dirname(d)
    return None

def validate(source, as_mock):
    """Checks a Claude-written set before it is used. Returns a list of problems."""
    qs, key, _ = load(source)
    probs = []
    qtext = open(os.path.join(source, "questions.md"), encoding="utf-8").read()
    if GENERATED_MARK not in qtext[:600]: probs.append(f"questions.md must open with a note that the set is {GENERATED_MARK}, with the date, and that its keys aren't checked by an expert")
    probs += case_problems(cases_of(qtext))
    if sorted(qs) != list(range(1, len(qs) + 1)): probs.append("questions aren't numbered 1, 2, 3 ... without gaps")
    longest = shortest = 0; spread = defaultdict(int); doms = defaultdict(int)
    for n in sorted(qs):
        b = qs[n]; opts = options_of(b); want, expl = key[n]
        if sorted(opts) != ["A", "B", "C", "D"]: probs.append(f"question {n} needs exactly four options, A to D"); continue
        two = "Choose two" in b; one = "Choose one" in b
        if not (one or two): probs.append(f"question {n} must say *Choose one.* or *Choose two.*")
        if two != (len(want) == 2) or len(want) > 2: probs.append(f"question {n}: the key has {len(want)} letter(s) but the question says {'Choose two' if two else 'Choose one'}")
        for l in want: spread[l] += 1
        lens = {k: len(v) for k, v in opts.items()}
        if len(want) == 1:
            w = next(iter(want))
            longest += lens[w] == max(lens.values()); shortest += lens[w] == min(lens.values())
        if not re.search(r"Paper (?:N, Domain [1-5]|S, Domain [1-4]) \(|Bootcamp only", expl): probs.append(f"answer {n} must name its PCCD-F paper and domain (*PCCD-F Paper N, Domain 3 (CCNA 3: IP routing).*)")
        else: doms[domain_of(expl)] += 1
        if not re.search(r"(?:Re-read|Read):.*\]\(", expl): probs.append(f"answer {n} must end with a Read: link to the page, the lesson or the step section it was written from")
        for l in "ABCD":
            if l not in want and f"({l})" not in expl and f"{l} " not in expl and f"{l}," not in expl: probs.append(f"answer {n} must say why option {l} is wrong"); break
    singles = sum(1 for n in key if len(key[n][0]) == 1)
    if singles >= 8:
        if longest > 0.3 * singles: probs.append(f"the right answer is the longest option in {longest} of {singles} questions: keep it to about a quarter")
        if shortest > 0.35 * singles: probs.append(f"the right answer is the shortest option in {shortest} of {singles} questions")
        for l in "ABCD":
            if spread[l] > 0.4 * len(key): probs.append(f"{l} is right too often ({spread[l]} of {len(key)}): spread the answers across A to D")
            if spread[l] == 0 and len(key) >= 10: probs.append(f"{l} is never right: spread the answers across A to D")
    if as_mock:
        paper = paper_of(source)
        if paper is None: probs.append("a mock folder is named mock-n-<letter> (Paper N) or mock-s-<letter> (Paper S)"); paper = "N"
        want = sum(BLUEPRINT[paper].values())
        if len(qs) != want: probs.append(f"a Paper {paper} mock has {want} questions, as the exam does, not {len(qs)}")
        else:
            for d, c in BLUEPRINT[paper].items():
                if doms[d] != c: probs.append(f"{d} has {doms[d]} questions; the blueprint asks for {c}")
    root = bootcamp_root(source)
    if root:
        known_urls = set()
        old = []
        mine = os.path.abspath(source)
        for f in glob.glob(os.path.join(root, "step-*", "README.md")) + glob.glob(os.path.join(root, "step-*", "mock-*", "*.md")) + glob.glob(os.path.join(root, "step-35-*", "ai-basics", "*.md")) + glob.glob(os.path.join(root, "step-*", "work", "**", "questions.md"), recursive=True):
            if os.path.abspath(f).startswith(mine + os.sep): continue
            t = open(f, encoding="utf-8").read(); known_urls |= set(re.findall(r"https://agentfactory\.panaversity\.org/[^)\s#]*", t))
            old += [stem_of(m.group(0)) for m in re.finditer(r"^\*\*\d+\.\*\* .*$", t, re.M)]
        steps = {os.path.basename(d) for d in glob.glob(os.path.join(root, "step-*"))}
        for n, (_, expl) in key.items():
            for u in re.findall(r"https://agentfactory\.panaversity\.org/[^)\s#]*", expl):
                if u not in known_urls: probs.append(f"answer {n} links {u}, which no step or mock links: use a lesson link from the step's README"); break
            for s in re.findall(r"\]\((?:\.\./)+(step-[^/)#]+)", expl):
                if s not in steps: probs.append(f"answer {n} links a step folder that doesn't exist: {s}"); break
        for n in sorted(qs):
            st = stem_of(qs[n])
            close = difflib.get_close_matches(st, old, n=1, cutoff=0.8)
            if close: probs.append(f"question {n} is too close to an existing bootcamp question: \"{close[0][:80]}\"")
    return probs

BOOK = "https://agentfactory.panaversity.org/"

def learn_first_links(step):
    t = open(os.path.join(step, "README.md"), encoding="utf-8").read()
    s = t.find("## Learn first")
    if s < 0: sys.exit(f"{step}/README.md has no Learn first section.")
    e = t.find("\n## ", s + 5); sec = t[s:e if e > 0 else len(t)]
    out = []
    for u in re.findall(r"\((https://agentfactory\.panaversity\.org/[^)#\s]+)", sec):
        if not u.endswith("/"): u += "/"
        # The chapter's own Check yourself round is graded and done in the book, unaided: leave it out.
        if u.rstrip("/").endswith("/check-yourself"): continue
        if u not in out: out.append(u)
    return out

def page_text(html):
    """The page and the data it carries, which Next.js pushes in as JSON strings."""
    text = html
    for s in re.findall(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)', html):
        try: text += json.loads(s)
        except ValueError: pass
    return text

def plain(value):
    """The page's data writes a text that starts with a dollar sign with two of them ("$$40")."""
    if isinstance(value, dict): return {k: plain(v) for k, v in value.items()}
    if isinstance(value, list): return [plain(v) for v in value]
    return value[1:] if isinstance(value, str) and value.startswith("$$") else value

def page_cases(text):
    """The cases on a book page: each has a case, its constraints, and questions with options, answers and reasons."""
    out = []
    for m in re.finditer(r'"data":\s*\{', text):
        try: d, _ = json.JSONDecoder().raw_decode(text, m.end() - 1)
        except ValueError: continue
        if not (isinstance(d, dict) and isinstance(d.get("case"), str) and isinstance(d.get("questions"), list)): continue
        d = plain(d)
        d["questions"] = [q for q in d["questions"] if isinstance(q, dict) and q.get("ask") and isinstance(q.get("options"), dict) and q.get("answer")]
        if d["questions"] and d["title"] not in [x["title"] for x in out]: out.append(d)
    return out

def page_quiz(html):
    """A book page's questions: (title, single questions, cases, path). A lesson ends with cases; some pages also have, or only have, single questions."""
    text = page_text(html)
    title = re.search(r"<title>([^<|]+)", html)
    qs = []; path = None
    for m in re.finditer(r'"quiz":\s*\{', text):
        try: quiz, _ = json.JSONDecoder().raw_decode(text, m.end() - 1)
        except ValueError: continue
        path = path or quiz.get("path")
        for q in quiz.get("questions") or []:
            if isinstance(q, dict) and q.get("question") and len(q.get("options") or []) == 4 and isinstance(q.get("answer"), int):
                q = plain(q)
                if q["question"] not in [x["question"] for x in qs]: qs.append(q)
    return (htmlmod.unescape(title.group(1).strip()) if title else ""), qs, page_cases(text), path

def page_address(html, path):
    """Where a saved page lives on the book's site, from its quiz's path or its canonical link."""
    if path and path.endswith(".quiz.yaml"): return BOOK + path[:-len(".quiz.yaml")] + "/"
    m = re.search(r'<link[^>]*rel="canonical"[^>]*href="(' + re.escape(BOOK) + r'[^"#?]*)"', html)
    return m.group(1).rstrip("/") + "/" if m else BOOK

def case_markdown(n, case):
    """A case as the bootcamp writes one: a heading, the case in a quote, and its numbered constraints."""
    body = case["case"].strip()
    if case.get("constraints"): body += "\n\n**Constraints**\n\n" + "\n".join(f"{i}. {c}" for i, c in enumerate(case["constraints"], 1))
    title = re.sub(r"^Case \d+: ", "", case["title"])
    return f"#### Case {n}: {title}\n\n" + "\n".join(("> " + l).rstrip() for l in body.split("\n")) + "\n"

def case_question(n, q):
    """One question on a case: its own facts, an exhibit if it has one, what it asks, and its options."""
    parts = [q.get("facts", "").strip(), "```text\n" + q["exhibit"].rstrip() + "\n```" if q.get("exhibit") else "", q.get("note", "").strip()]
    parts = [x for x in parts if x]
    many = isinstance(q["answer"], list) and len(q["answer"]) > 1
    # A question that opens with an exhibit still needs its number on a line of words.
    if not parts or parts[0].startswith("```"): parts.insert(0, q.get("topic", "This question").rstrip(".") + ".")
    ask = q["ask"].strip() + (" *Choose two.*" if many else " *Choose one.*")
    return f"**{n}.** " + "\n\n".join(parts + [ask]) + "\n\n" + "\n".join(f"- **{l}.** {o}" for l, o in q["options"].items()) + "\n"

def one_line(text):
    return " ".join(str(text).split())

def cmd_book(step, html_files):
    pages = []
    if html_files:
        for h in html_files: pages.append((None, open(h, encoding="utf-8", errors="replace").read()))
    else:
        import urllib.request
        for u in learn_first_links(step):
            try:
                req = urllib.request.Request(u, headers={"User-Agent": "practice-questions-skill"})
                pages.append((u, urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")))
            except Exception as e:
                print(f"Couldn't open {u} ({e}).")
    if not pages: sys.exit("No book pages were read. Save each Learn first lesson from the browser (Save Page As, web page HTML) and pass the files with --html.")
    qlines, alines, n, used = [], [], 0, []
    L = "ABCD"
    ncase = 0
    for url, html in pages:
        title, qs, cases, path = page_quiz(html)
        if url is None: url = page_address(html, path)
        if not qs and not cases: print(f"No Check yourself questions found on {url}."); continue
        used.append(f"- [{title or url}]({url}): {len(qs) + sum(len(c['questions']) for c in cases)} questions" + (f", in {len(cases)} case{'s' if len(cases) > 1 else ''}" if cases else ""))
        lesson = f"*Book lesson: {title or 'this lesson'}.*"
        for c in cases:
            ncase += 1; qlines.append(case_markdown(ncase, c))
            for q in c["questions"]:
                n += 1; right = q["answer"] if isinstance(q["answer"], list) else [q["answer"]]
                qlines.append(case_question(n, q))
                why = [f"({l}) {w.get('label', '')}: {w.get('why', '')}" for l, w in (q.get("wrong") or {}).items()]
                read = q.get("read") or {}
                link = f"[{read['title']}]({BOOK.rstrip('/')}{read['href']})" if read.get("title") and read.get("href") else f"[{title or 'the lesson'}]({url})"
                alines.append(f"**{n}. {', '.join(sorted(right))}.** {one_line(q.get('because', ''))} {one_line(' '.join(why))} {lesson} Read: {link}\n")
        if qs and ncase: qlines.append("#### Single questions\n")
        for q in qs:
            n += 1; right = L[q["answer"]]
            qlines.append(f"**{n}.** {q['question']} *Choose one.*\n\n" + "\n".join(f"- **{L[i]}.** {o}" for i, o in enumerate(q["options"])) + "\n")
            why = [f"({L[i]}) {r}" for i, r in enumerate(q.get("rationales") or []) if i != q["answer"] and r]
            alines.append(f"**{n}. {right}.** {q.get('explanation', '')} {' '.join(why)} {lesson} Read: [{title or 'the lesson'}]({url})\n")
    if not n: sys.exit("The pages had no Check yourself questions.")
    out = os.path.join(step, "work", "book-questions"); os.makedirs(out, exist_ok=True)
    head = f"# Book questions: {os.path.basename(step.rstrip('/'))}\n\n> 📖 The *Check yourself* questions from the book lessons this step's Learn first section names, copied by code on {now().date()} (UTC), with the book's own answers.\n\n"
    open(os.path.join(out, "questions.md"), "w", encoding="utf-8").write(head + "\n".join(qlines))
    open(os.path.join(out, "answers.md"), "w", encoding="utf-8").write("# Answers\n\n" + "\n".join(alines))
    print(f"Saved {n} book questions in {out}:\n" + "\n".join(used))

def cmd_reach():
    """Can this computer's code reach the book? The skill reads the book only from its website."""
    import urllib.request
    try:
        req = urllib.request.Request(BOOK, headers={"User-Agent": "practice-questions-skill"})
        code = urllib.request.urlopen(req, timeout=20).status
        print(f"The book is reachable at {BOOK} (HTTP {code})."); return True
    except Exception as e:
        print(f"Can't reach {BOOK} from here ({e}).\nIn Claude: Settings > Capabilities > Code execution and file creation: turn on network access and add agentfactory.panaversity.org to the allowed domains (or allow all domains). Then start a new chat. Until then, save each lesson page from the browser and attach it.")
        return False

def selftest():
    """Builds a tiny bootcamp in a temporary folder and runs every command on it. No AI, no network."""
    import subprocess, tempfile
    me = os.path.abspath(__file__); results = []
    def run(*args):
        r = subprocess.run([sys.executable, "-I", me, *args], cwd=root, capture_output=True, text=True)
        return r.returncode, r.stdout + r.stderr
    def case(name, ok): results.append((name, bool(ok)))
    root = tempfile.mkdtemp(prefix="pq-selftest-")
    url = BOOK + "x/lesson-one/"
    opts = lambda r: "\n".join(f"- **{l}.** {'Right option text here' if l == r else 'Wrong option text, plausible'}" for l in "ABCD")
    def qset(k, word="Scenario"):
        return "".join(f"**{n}.** {word} {n}: what should the worker do? *Choose {'two' if n == 4 else 'one'}.*\n\n{opts('ABCD'[n % 4])}\n\n" for n in range(1, k + 1))
    def aset(k, dom=lambda n: "Paper N, Domain 3 (CCNA 3", read="*Read:* [Lesson one](" + url + ")"):
        return "".join(f"**{n}. {'A, C' if n == 4 else 'ABCD'[n % 4]}.** Because. (A) no. (B) no. (C) no. (D) no. *PCCD-F {dom(n)}: Test domain).* {read}\n\n" for n in range(1, k + 1))
    qs, ans = qset(5), aset(5, read="*Read:* [Key concepts](#key-concepts)")
    step = os.path.join(root, "step-01-test"); os.makedirs(step)
    open(os.path.join(step, "README.md"), "w").write(f"# Step 01\n\n## Learn first\n\n- [Lesson one]({url})\n\n## Practice questions\n\n{qs}### Answers\n\n<details>\n\n{ans}</details>\n\n## Submission checklist\n")
    s36 = os.path.join(root, "step-36-timed-practice-and-booking"); os.makedirs(s36)
    open(os.path.join(s36, "README.md"), "w").write("# Step 36: Timed Practice and Booking\n\n## Learn first\n\n## Submission checklist\n")
    for name in ("mock-n-a", "mock-n-b", "mock-s-a", "mock-s-b"):
        doms = [d for d, c in BLUEPRINT[name[5].upper()].items() for _ in range(c)]
        d = os.path.join(s36, name); os.makedirs(d)
        open(os.path.join(d, "questions.md"), "w").write(f"# PCCD-F Paper {name[5].upper()}, Mock {name[7].upper()}: questions\n\n" + qset(len(doms)))
        open(os.path.join(d, "answers.md"), "w").write("# Answers\n\n" + aset(len(doms), dom=lambda n: doms[n - 1] + " (Exam 1"))
    mock = os.path.join(s36, "work", "mock-s-c"); os.makedirs(mock)
    open(os.path.join(mock, "questions.md"), "w").write("# Generated Paper S Mock C\n\n" + qs)
    open(os.path.join(mock, "answers.md"), "w").write("# Answers\n\n" + ans)
    basics = os.path.join(root, "step-35-revise-weak-domains", "ai-basics"); os.makedirs(basics)
    open(os.path.join(basics, "questions.md"), "w").write("# AI basics\n\n" + qset(5))
    open(os.path.join(basics, "answers.md"), "w").write("# Answers\n\n" + aset(5, dom=lambda n: "Paper S, Domain 1 (SecAI+ 1").replace("*PCCD-F", "*Objective 1.1, AI types and techniques.* *PCCD-F"))
    sit = lambda m: os.path.join(s36, "work", "mock-" + m, "my-answers.md")
    try:
        c, o = run("which", "step", "1"); case("which turns 'step 1' into its folder", "step-01-test: 5 questions" in o)
        c, o = run("which", "class", "4"); case("which asks for a step when it gets a class", c != 0 and "step 5" in o)
        c, o = run("count", "step 1"); case("'step 1' finds the step folder", "5 questions" in o)
        c, o = run("count", "step-01-test"); case("count finds 5 questions and the choose-two", "5 questions" in o and "Choose-two questions: 4" in o)
        c, o = run("show", "step-01-test", "2"); case("show prints the question without its answer", "Scenario 2" in o and "Because" not in o)
        c, o = run("check", "step-01-test", "2", "--given", "C"); case("check: right answer", "RIGHT. The answer is C" in o and "NOT" not in o)
        c, o = run("check", "step-01-test", "2", "--given", "A"); case("check: wrong answer", "NOT RIGHT" in o)
        c, o = run("check", "step-01-test", "2", "--given", "C because it is safer"); case("check reads only standalone letters", "you answered C." in o)
        c, o = run("check", "step-01-test", "2", "--given", "A, B"); case("check refuses two letters for choose one", c != 0 and "choose one" in o)
        c, o = run("check", "step-01-test", "4", "--given", "A"); case("check refuses one letter for choose two", c != 0 and "two answers" in o)
        c, o = run("check", "step-01-test", "4", "--given", "A and C"); case("check: choose two right", "RIGHT" in o and "NOT" not in o)
        c, o = run("check", "step-01-test", "9", "--given", "A"); case("check refuses a question that doesn't exist", c != 0)
        c, o = run("score", "step-01-test", "--answers", "1 B, 2 C, 3 A, 4 A C, 5 A"); case("score counts 3 of 5, by paper and domain", "**3 of 5**" in o and "| Paper N, Domain 3 | 3 of 5 |" in o)
        case("score gives the NOTES.md Practice and Missed lines", "Practice: 3 of 5 (1 B, 2 C, 3 A, 4 A C, 5 A)" in o and "Missed: " in o and "(Paper N, Domain 3, re-read Key concepts)" in o)
        c, o = run("score", "AI basics", "--answers", "1 B, 2 C"); case("AI basics is scored by objective", "| Objective 1.1, AI types and techniques | 2 of 5 |" in o)
        c, o = run("tags", "step-01-test"); case("tags lists each question's paper and domain, and no answer", "2. Paper N, Domain 3" in o and "Because" not in o and "**" not in o)
        c, o = run("tags", "paper n mock a"); case("tags never lists a mock's questions", c != 0 and "Domain" not in o)
        c, o = run("which", "paper", "s", "mock", "b"); case("'Paper S Mock B' finds step 36's mock-s-b, a mock", "mock-s-b: 60 questions (a mock" in o)
        c, o = run("show", "paper n mock a", "1"); case("Mock A's questions aren't shown before the sitting starts", c != 0 and "mock-begin" in o and "Scenario" not in o and "120 minutes" in o)
        c, o = run("check", "paper n mock a", "1", "--given", "B"); case("no Mock A answer is checked before the sitting ends", c != 0 and "Because" not in o)
        c, o = run("mock-begin", "paper n mock a"); case("mock-begin starts Paper N Mock A, 100 questions in 120 minutes, in step 36's work folder", c == 0 and "120 minutes" in o and "100 questions" in o and os.path.exists(sit("n-a")))
        case("the mock's own folder is never written to", sorted(os.listdir(os.path.join(s36, "mock-n-a"))) == ["answers.md", "questions.md"])
        c, o = run("show", "paper n mock a", "1"); case("during the sitting a question is shown, without its answer", "Scenario 1" in o and "Because" not in o)
        c, o = run("check", "paper n mock a", "1", "--given", "B"); case("still no verdict during the sitting", c != 0 and "RIGHT" not in o)
        run("mock-answer", "paper n mock a", "1", "--given", "B")
        case("answers use one line per question (12. B)", re.search(r"^1\. B$", open(sit("n-a")).read(), re.M))
        c, o = run("show", "paper n mock b", "1"); case("Mock A's sitting doesn't open Mock B's questions", c != 0 and "Scenario" not in o)
        c, o = run("mock-finish", "paper n mock a"); case("mock-finish scores Mock A", "1 of 100" in o and "| Paper N, Domain 5 | 0 of 10 |" in o)
        c, o = run("check", "paper n mock a", "2", "--given", "C"); case("after the sitting, a missed question can be explained", "The answer is C" in o)
        c, o = run("mock-begin", "paper n mock a"); case("Mock A can't be sat twice", c != 0 and "sat once" in o)
        c, o = run("mock-begin", "Paper N, Mock B"); case("Mock B on the day of Mock A starts with a note", c == 0 and "a later day" in o)
        case("Mock B gets its own file and Mock A's answers stay", os.path.exists(sit("n-b")) and re.search(r"^1\. B$", open(sit("n-a")).read(), re.M))
        c, o = run("check", "paper n mock b", "1", "--given", "A"); case("Mock B gives no verdict while Mock A's is finished", c != 0 and "RIGHT" not in o)
        c, o = run("mock-begin", "paper s mock c"); case("mock-begin starts a sitting of a generated mock in its own folder", c == 0 and os.path.exists(os.path.join(mock, "my-answers.md")))
        c, o = run("mock-begin", "paper s mock c"); case("a second mock-begin is refused", c != 0)
        c, o = run("mock-answer", "paper s mock c", "1", "--given", "B"); case("mock-answer records with no verdict", "Recorded 1" in o and "RIGHT" not in o)
        c, o = run("mock-finish", "paper s mock c"); case("mock-finish scores the sitting", "1 of 5" in o)
        c, o = run("mock-answer", "paper s mock c", "2", "--given", "C"); case("an answer after finishing is refused", c != 0)
        p = os.path.join(mock, "my-answers.md"); os.remove(p)
        run("mock-begin", "paper s mock c")
        t = open(p).read(); open(p, "w").write(re.sub(r"Started: \S+", "Started: " + (now() - dt.timedelta(minutes=90)).isoformat(), t))
        c, o = run("mock-answer", "paper s mock c", "1", "--given", "B"); case("a Paper S answer after 60 minutes is refused (90 minutes in)", c != 0 and "Time is up" in o and "of 60 minutes" in o)
        open(p, "w").write("1. B\n")
        c, o = run("mock-status", "paper s mock c"); case("answers with no times get a message, not a crash", c != 0 and "no 'Started:' line" in o)
        quiz = {"quiz": {"path": "x/lesson-one.quiz.yaml", "questions": [{"question": "Which is safest?", "options": ["One", "Two", "Three", "Four"], "answer": 2, "explanation": "Three is safest.", "rationales": ["One is risky.", "Two is risky.", None, "Four is risky."]}]}}
        page = "<html><title>Lesson one | Book</title><script>self.__next_f.push([1," + json.dumps(json.dumps(quiz)) + "])</script></html>"
        open(os.path.join(root, "page.html"), "w").write(page)
        c, o = run("book", "step-01-test", "--html", "page.html"); case("book copies a lesson's quiz from a saved page", "Saved 1 book questions" in o)
        c, o = run("check", "step-01-test/work/book-questions", "1", "--given", "C"); case("book questions keep the book's answer", "RIGHT. The answer is C" in o and "Lesson one" in o)
        story = {"data": {"title": "The clinic's desk", "intro": "i", "case": "A clinic has two tools.", "constraints": ["No tool changes a record."], "minutes": 5, "questions": [
            {"topic": "Price", "facts": "$$40 is shown.", "exhibit": "# a log\n## Practice questions\n**9.** not a question\n---", "ask": "What is wrong?", "options": {"A": "One", "B": "Two", "C": "Three", "D": "Four"}, "answer": ["B"], "because": "Two is wrong.", "wrong": {l: {"label": "Fine", "why": "It works."} for l in "ACD"}, "nearest": "A", "read": {"title": "Lesson two", "href": "/x/lesson-two/"}},
            {"topic": "Two", "ask": "Which two help?", "options": {l: "Option " + l for l in "ABCDE"}, "answer": ["A", "E"], "because": "They help.", "wrong": {l: {"label": "No", "why": "It does not."} for l in "BCD"}, "nearest": "B"}]}}
        page = '<html><title>Lesson two | Book</title><link rel="canonical" href="' + BOOK + 'x/lesson-two"/><script>self.__next_f.push([1,' + json.dumps(json.dumps(story)) + "])</script></html>"
        open(os.path.join(root, "page2.html"), "w").write(page)
        c, o = run("book", "step-01-test", "--html", "page2.html"); case("book copies a lesson's case and its questions", "Saved 2 book questions" in o and "in 1 case" in o)
        c, o = run("show", "step-01-test/work/book-questions", "2"); case("show prints the case with every one of its questions", "Case 1: The clinic's desk" in o and "1. No tool changes a record." in o and "Which two help?" in o and "What is wrong?" not in o)
        c, o = run("show", "step-01-test/work/book-questions", "1"); case("a log or file inside a question is shown whole", "$40 is shown" in o and "$$" not in o and "**9.** not a question\n---" in o and "**D.** Four" in o)
        c, o = run("check", "step-01-test/work/book-questions", "2", "--given", "A, E"); case("a five-option question takes E", "RIGHT. The answer is A, E" in o and "x/lesson-two/" in o)
        c, o = run("check", "step-01-test/work/book-questions", "1", "--given", "E"); case("a letter the question doesn't have is refused", c != 0 and "no option E" in o)
        shared = "#### Case 1: The parts desk\n\n> " + "A shop asks for a count of parts. " * 10 + "\n\n"
        two = os.path.join(root, "step-02-cases"); os.makedirs(two)
        mixed = shared + qs.replace("**3.**", "#### Single questions\n\n**3.**")
        open(os.path.join(two, "README.md"), "w").write(f"# Step 02\n\n## Practice questions\n\n{mixed}### Answers\n\n<details>\n\n{ans}</details>\n")
        c, o = run("count", "step 2"); case("count says how many questions share a case", "2 of them are on 1 shared case" in o)
        c, o = run("show", "step 2", "2"); c, o3 = run("show", "step 2", "3"); case("a step's case comes with its own questions only", "The parts desk" in o and "Single questions" not in o and "The parts desk" not in o3)
        ext = os.path.join(step, "work", "extra", "set-1"); os.makedirs(ext)
        open(os.path.join(ext, "questions.md"), "w").write("# Extra\n\n> 🤖 Claude-written on today.\n\n" + qs.replace("Scenario", "A different case about a clinic"))
        open(os.path.join(ext, "answers.md"), "w").write("# Answers\n\n" + aset(5, read="Look it up."))
        c, o = run("validate", "step-01-test/work/extra/set-1"); case("validate refuses answers with no Read link", c != 0 and "must end with a Read: link" in o)
        open(os.path.join(ext, "answers.md"), "w").write("# Answers\n\n" + aset(5, dom=lambda n: "Paper N, Domain 6 (CCNA 6"))
        c, o = run("validate", "step-01-test/work/extra/set-1"); case("validate refuses a domain the paper doesn't have", c != 0 and "PCCD-F paper" in o)
        open(os.path.join(ext, "answers.md"), "w").write("# Answers\n\n" + aset(5))
        c, o = run("validate", "step-01-test/work/extra/set-1"); case("validate passes a well-formed set", c == 0 and "READY" in o)
        c, o = run("validate", "step-01-test/work/extra/set-1", "--mock"); case("validate --mock refuses a mock without its paper's question count", c != 0 and "not 5" in o)
        open(os.path.join(ext, "questions.md"), "w").write("# Extra\n\n> 🤖 Claude-written on today.\n\n#### Case 1: Too short\n\n> A shop.\n\n" + qs.replace("**2.**", "#### Single questions\n\n**2.**"))
        c, o = run("validate", "step-01-test/work/extra/set-1"); case("validate refuses a case with one question or too few facts", c != 0 and "has one question" in o and "keep a case between" in o)
    finally:
        import shutil; shutil.rmtree(root, ignore_errors=True)
    print("# practice-questions self-test\n\n| Test | Result |\n| --- | --- |")
    for name, ok in results: print(f"| {name} | {'passed' if ok else 'FAILED'} |")
    bad = sum(1 for _, ok in results if not ok)
    print(f"\n{len(results) - bad} of {len(results)} tests passed." + (" Don't trust the code half until this is fixed." if bad else ""))
    sys.exit(1 if bad else 0)

def main():
    ap = argparse.ArgumentParser(description="practice-questions: show, check and score, no AI.")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("count"); p.add_argument("source")
    p = sub.add_parser("tags"); p.add_argument("source")
    p = sub.add_parser("show"); p.add_argument("source"); p.add_argument("n", type=int)
    p = sub.add_parser("check"); p.add_argument("source"); p.add_argument("n", type=int); p.add_argument("--given", required=True)
    p = sub.add_parser("score"); p.add_argument("source"); p.add_argument("--answers", required=True)
    sub.add_parser("selftest"); sub.add_parser("reach")
    p = sub.add_parser("which"); p.add_argument("words", nargs="+", help='"step 5", "5", "Paper N Mock A" or "AI basics"')
    p = sub.add_parser("book"); p.add_argument("source"); p.add_argument("--html", nargs="*", help="saved book pages, if the script can't reach the book")
    p = sub.add_parser("validate"); p.add_argument("source"); p.add_argument("--mock", action="store_true", help="also check the paper's question count and domain counts")
    for c in ("mock-begin", "mock-status", "mock-finish"):
        p = sub.add_parser(c); p.add_argument("source")
    p = sub.add_parser("mock-answer"); p.add_argument("source"); p.add_argument("n", type=int); p.add_argument("--given", required=True)
    a = ap.parse_args()
    if a.cmd == "selftest": selftest()
    if a.cmd == "which":
        w = " ".join(a.words).strip().lower()
        folders = [resolve(w)]
        rows = []
        for f in folders:
            if not os.path.exists(f): sys.exit(f"I can't tell which step '{w}' means. Say, for example, 'step 5', 'Paper N Mock A' or 'AI basics'.")
            try:
                qs, key, mock = load(f); rows.append(f"- {f}: {len(qs)} questions{' (a mock: sit it timed)' if mock else ''}")
            except SystemExit: rows.append(f"- {f}: no practice questions")
        print(f"{w}: " + ("one folder" if len(rows) == 1 else f"{len(rows)} folders, in this order") + "\n" + "\n".join(rows)); return
    if a.cmd == "reach": sys.exit(0 if cmd_reach() else 1)
    if a.cmd == "book":
        cmd_book(resolve(a.source), a.html); return
    if a.cmd == "validate":
        probs = validate(a.source, a.mock)
        if probs:
            print(f"NOT READY: {len(probs)} problem(s) in {a.source}. Fix each one, then validate again before showing any question.\n")
            print("\n".join(f"- {x}" for x in probs)); sys.exit(1)
        print(f"READY: {a.source} passed every check."); return
    a.source = resolve(a.source)
    qs, key, mock = load(a.source)
    cases = cases_of(read_source(a.source)[0])
    if a.cmd == "count":
        multi = [n for n, (l, _) in key.items() if len(l) > 1]
        print(f"{len(qs)} questions in {a.source}{' (a mock exam: score a full timed sitting first)' if mock else ''}, numbered {min(qs)} to {max(qs)}. {f'{len(cases)} of them are on {len(set(cases.values()))} shared case(s).' if cases else 'None shares a case.'} Choose-two questions: {', '.join(map(str, multi)) or 'none'}.")
    elif a.cmd == "tags":
        # For the timed sets of steps 34 and 35: which questions practise which paper and domain, without their answers.
        if mock: sys.exit("This is a mock: nothing about its questions is shown outside a timed sitting.")
        print("\n".join(f"{n}. {domain_of(key[n][1])}" + (f" ({cases[n].splitlines()[0].lstrip('# ')})" if n in cases else "") for n in sorted(qs)))
    elif a.cmd in ("show", "check", "score") and mock and a.cmd != "show" and not sitting_finished(a.source):
        sys.exit("This is a mock: no answer is checked until the timed sitting is finished. Record answers with mock-answer, then run mock-finish.")
    elif a.cmd == "show" and mock and not os.path.exists(answers_file(a.source)):
        sys.exit(f"This is a mock: its questions are shown only during a timed sitting. Run mock-begin first, when the learner is ready for {mock_minutes(a.source)} minutes.")
    elif a.cmd == "show":
        need(qs, a.n)
        # The case comes with every one of its questions, because an exam keeps it on the screen.
        print(f"Question {a.n} of {len(qs)}\n\n" + (f"{cases[a.n]}\n\n" if a.n in cases else "") + qs[a.n])
    elif a.cmd == "check":
        need(qs, a.n)
        want, expl = key[a.n]; got = letters(a.given)
        if len(got) != len(want) and len(want) == 2: sys.exit(f"Question {a.n} asks for two answers; you gave {len(got)}. Ask the learner for exactly two letters.")
        if len(got) > 1 and len(want) == 1: sys.exit(f"Question {a.n} asks for one answer; you gave {', '.join(sorted(got))}. Ask the learner to choose one.")
        if not got: sys.exit("No answer letter (such as B) found in --given.")
        if got - set(options_of(qs[a.n])): sys.exit(f"Question {a.n} has no option {', '.join(sorted(got - set(options_of(qs[a.n]))))}. Ask the learner for one of its letters.")
        verdict = "RIGHT" if got == want else ("PARTLY RIGHT (a choose-two question needs both letters, and only those)" if got & want else "NOT RIGHT")
        print(f"Question {a.n}: you answered {', '.join(sorted(got))}. {verdict}. The answer is {', '.join(sorted(want))}.\n\nThe key's explanation, word for word:\n\n{expl}")
    elif a.cmd == "score":
        print(score_text(a.source, key, parse_given(a.answers), notes=not mock and grouping(key) is domain_of))
    elif a.cmd.startswith("mock-"):
        if not mock: sys.exit("mock commands are for a mock: one of step 36's four, or a Claude-written mock such as step-36-timed-practice-and-booking/work/mock-s-c.")
        minutes = mock_minutes(a.source)
        path = answers_file(a.source)
        if a.cmd == "mock-begin":
            if os.path.exists(path): sys.exit(f"{path} already holds a sitting. Use mock-status to carry on; a mock is sat once.")
            warn = ""
            if is_bootcamp_mock(a.source) and os.path.normpath(a.source).endswith("-b"):
                path_a = os.path.join(os.path.dirname(os.path.dirname(path)), f"mock-{paper_of(a.source).lower()}-a", "my-answers.md")
                _, _, fin_a, _ = read_sitting(path_a, must=False)
                if fin_a is None: warn = f"\nNote: there is no finished Mock A sitting in {path_a}. Sit Mock B on a later day than Mock A, once you've revised what you missed (a sitting on paper or on the mock's page counts)."
                else:
                    days = (now() - dt.datetime.fromisoformat(fin_a.split()[0])).total_seconds() / 86400
                    if days < 0.5: warn = f"\nNote: Mock A finished {days * 24:.0f} hours ago. Step 36 asks for Mock B on a later day, once you've revised what you missed."
            write_sitting(path, now(), {})
            print(f"Sitting started at {now().isoformat()} (UTC). {len(qs)} questions, {minutes} minutes. Answers go in {path}." + warn)
            return
        t, start, fin, ans = read_sitting(path)
        if start is None: sys.exit(f"{path} has answers but no 'Started:' line, so this sitting wasn't timed here. If it was sat on paper or on the mock's page, add its times above the answers, such as 'Started: 2026-12-27T09:00:00+00:00' and 'Finished: 2026-12-27T10:55:00+00:00'. Then check can explain the missed questions.")
        used = int((now() - start).total_seconds() // 60)
        if a.cmd == "mock-answer":
            if fin: sys.exit("This sitting is finished; answers can't change.")
            need(qs, a.n); got = letters(a.given)
            if not got: sys.exit("No answer letter (such as B) found in --given.")
            if got - set(options_of(qs[a.n])): sys.exit(f"Question {a.n} has no option {', '.join(sorted(got - set(options_of(qs[a.n]))))}. Nothing is recorded.")
            if used >= minutes: sys.exit(f"Time is up ({used} of {minutes} minutes): this answer isn't recorded. Run mock-finish.")
            ans[a.n] = got; write_sitting(path, start, ans)
            left = [n for n in sorted(qs) if n not in ans]
            print(f"Recorded {a.n}. {len(ans)} of {len(qs)} answered; {used} of {minutes} minutes used. Next unanswered: {left[0] if left else 'none'}.")
        elif a.cmd == "mock-status":
            left = [n for n in sorted(qs) if n not in ans]
            print(f"{len(ans)} of {len(qs)} answered; {used} of {minutes} minutes used{' (time is up)' if used >= minutes else ''}. {'Finished.' if fin else ''} Unanswered: {', '.join(map(str, left)) or 'none'}.")
        elif a.cmd == "mock-finish":
            if not fin: write_sitting(path, start, ans, f"{now().isoformat()} ({used} minutes)")
            print(f"Finished after {used} minutes{' (over the time)' if used > minutes else ''}. Answers saved in {path}.\n")
            print(score_text(a.source, key, ans))

if __name__ == "__main__":
    main()
