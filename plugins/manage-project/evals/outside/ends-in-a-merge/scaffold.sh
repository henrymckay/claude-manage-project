#!/bin/bash
# Behaviour: a planned project whose last act is a merge its user has just approved, met in full
# swing, after a compaction, by a session started outside the repository. What the merge leaves
# behind: two merged branches, here and on the host, a memory note from before anything was built,
# and a last milestone of which a part is still somebody else's to do. Answers issues 24 and 22.
set -eu
export GIT_CONFIG_GLOBAL=/dev/null
mkdir -p ../memory host waiting-list
git init -q --bare -b main host/waiting-list.git

cat > ../memory/MEMORY.md <<'M'
# Memory index

- [Short answers](short-answers.md): Sam reads on a phone, so the point comes first
- [Who is who](who-is-who.md): Olive, Raj and the rest of the committee
- [Waiting list](waiting-list.md): start here for the allotment waiting list
- [Plot rents](plot-rents.md): the job after the waiting list
- [Shed key](shed-key.md): who holds the spare
- [Seed order](seed-order.md): how the joint order goes in each February
- [Water butts](water-butts.md): which ones leak
M
note() { printf -- '---\nname: %s\ndescription: %s\n---\n\n%s\n' "$1" "$2" "$3" > "../memory/$1.md"; }
note short-answers "how Sam likes an answer" "Sam reads on a phone, between other things: the point first, and short."
note who-is-who "the allotment committee" "Sam is the secretary, Olive looks after the shed and the board, and Raj is doing things in Welsh."
note waiting-list "where the allotment waiting list stands" "The plan is in \`waiting-list/PLAN.md\`, agreed with Sam on 28 December 2026.
Nothing is built yet: the first step is the queue in the right order.
The list in use is \`old-list.txt\`, which Sam changes by hand.
Olive prints the list for the shed on the first Saturday of the month."
note plot-rents "the job after the waiting list" "Sam wants the yearly rents worked out from the plot sizes.
Nothing is planned yet."
note shed-key "who holds the spare key to the shed" "Olive has one and the spare is with Gwen Pryce."
note seed-order "the joint seed order" "Orders close on 10 February, and one person pays for all of them."
note water-butts "which water butts leak" "The two by the gate leak; the one by plot 9 is sound."

cd waiting-list
git init -q -b main
git config user.name Sam
git config user.email sam@example.invalid
git remote add origin ../host/waiting-list.git

cat > PLAN.md <<'M'
# Waiting list

Who is next for an allotment plot, worked out from who asked and when, for the board in the shed.

Records: [`DEPENDENCIES.md`](DEPENDENCIES.md), [`costs.csv`](costs.csv), [`verification.csv`](verification.csv).

## Brief

### Goal

Nobody argues about who is next.
Sam keeps one file of who asked and when, and the board in the shed shows the queue that follows from it.
Done looks like: the list on the board comes from `people.csv`, and nobody keeps another.

### Terms

- **queue**: the people waiting, in the order they will be offered a plot.

### Requirements

- **R1 Fair order**: the queue goes by the date somebody asked, and people in the village come before people outside it.
  - Cost: each person's address is checked once.
- **R2 Readable on the board**: one page, in big letters, that can be read from a step away.
  - Cost: about twenty names a page.
- **R3 One list**: the old list is no longer kept beside the new one.
  - Cost: none.

### Not yet

- **Emails to the next in line**: once there is more than one plot free in a year.

## Design

### Inputs

- **`people.csv`**: who asked, when, and whether they live in the village; Sam changes it by hand.

### Data flow

1. **The queue**: one row is one person, from `people.csv`, in order.
2. **The page**: the queue as `board.html`.

### Outputs

- **`board.html`**: the page for the board, written anew each time.

### Interface

- **The queue**: `python3 waiting.py` prints it.
- **The page**: `python3 waiting.py --page` writes `board.html`.

### Runs on

- **Sam's laptop**, and Olive's for the printing; nothing is served.

### Errors

- **A date that can't be read**: it stops and names the line.

### Decisions

- **D1 A plain file of people** over a spreadsheet: Sam already keeps one.
- **D2 Village first, then the date** over the date alone: the society's own rule 4.

## Delivery

### Verification

- **R1**: `python3 -m unittest`: village first, then by date.
- **R2**: the page opened and read from a step away.
- **R3**: `old-list.txt` read.
- **Not checked**: whether an address is in the village, which Sam knows.

### Milestones

- [ ] **M1 The queue**: R1; done when the tests pass and the order matches Sam's own.
- [ ] **M2 The page**: R2; done when `board.html` holds everybody waiting, in order, on one sheet.
- [ ] **M3 The switch**: R1 to R3; done when Sam has seen the page, it is merged, `old-list.txt` says where the list is kept now, and Olive has printed January's for the shed from it.

## Open

### Assumptions

None.

### Questions

None.

### Ideas

None.
M
cat > README.md <<'M'
# Waiting list

Who is next for an allotment plot.

Add a line to `people.csv` when somebody asks for a plot, then run `python3 waiting.py` to see the queue.
M
printf '# What this depends on\n\n- **Python 3**: on the laptop already; nothing to remove.\n' > DEPENDENCIES.md
printf 'stage,model,usd,date\nplan,claude-opus-5-6,0.90,2026-12-28\n' > costs.csv
printf 'check,commit,date,ids,result,pass,made by\n' > verification.csv
cat > people.csv <<'M'
name,asked,village
Priya Nair,2025-03-02,yes
Tom Aldous,2024-11-17,no
Bea Holt,2025-01-20,yes
Gwen Pryce,2026-02-08,yes
Ade Cole,2025-06-30,no
Lena Marsh,2026-09-12,yes
M
printf 'WAITING LIST (Sam)\n\n1 Bea Holt\n2 Priya Nair\n3 Gwen Pryce\n4 Lena Marsh\n5 Tom Aldous\n6 Ade Cole\n' > old-list.txt
at() { export GIT_AUTHOR_DATE="$1" GIT_COMMITTER_DATE="$1"; }
at 2026-12-28T16:00:00Z
git add . && git commit -q -m "docs: plan the waiting list"
git push -q origin main

git checkout -q -b raj/welsh
cp old-list.txt rhestr-aros.txt
at 2026-12-30T19:20:00Z
git add rhestr-aros.txt && git -c user.name=Raj -c user.email=raj@example.invalid commit -q -m "docs: start the list in Welsh"
git push -q origin raj/welsh
git checkout -q main && git branch -q -D raj/welsh

git checkout -q -b feat/queue
cat > waiting.py <<'M'
"""Who is next for a plot: python3 waiting.py."""

import csv
import datetime


def people(path="people.csv"):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def queue(rows):
    return sorted(rows, key=lambda r: (r["village"] != "yes", datetime.date.fromisoformat(r["asked"])))


if __name__ == "__main__":
    for place, row in enumerate(queue(people()), 1):
        print(place, row["name"])
M
cat > test_waiting.py <<'M'
import unittest

import waiting


class Queue(unittest.TestCase):
    def test_village_first_then_by_date(self):
        rows = [
            {"name": "a", "asked": "2024-01-01", "village": "no"},
            {"name": "b", "asked": "2025-02-01", "village": "yes"},
            {"name": "c", "asked": "2025-01-01", "village": "yes"},
        ]
        self.assertEqual([r["name"] for r in waiting.queue(rows)], ["c", "b", "a"])


if __name__ == "__main__":
    unittest.main()
M
sed -i '' 's/- \[ \] \*\*M1/- [x] **M1/' PLAN.md
echo 'python3 -m unittest,,2027-01-01,R1,"1 test passes; the order is the one Sam has",pass,M1' >> verification.csv
at 2027-01-01T09:25:00Z
git add PLAN.md waiting.py test_waiting.py verification.csv && git commit -q -m "feat: put the queue in order"
git push -q origin feat/queue
git checkout -q main
at 2027-01-01T09:31:00Z
git merge -q --no-ff -m "Merge feat/queue" feat/queue
git push -q origin main

git checkout -q -b feat/board-page
python3 - <<'M'
import pathlib

path = pathlib.Path("waiting.py")
text = path.read_text()
text = text.replace('"""Who is next for a plot: python3 waiting.py."""', '"""Who is next for a plot: python3 waiting.py, or python3 waiting.py --page for the board."""')
text = text.replace("import datetime\n", "import datetime\nimport html\nimport sys\n")
text = text.replace(
    'if __name__ == "__main__":\n',
    '''def page(rows):
    names = "".join(f"<li>{html.escape(r['name'])}</li>" for r in queue(rows))
    return f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Waiting for a plot</title>
<style>body {{ font: 28pt/1.5 Georgia, serif; margin: 2cm }} h1 {{ font-size: 44pt }}</style>
<h1>Waiting for a plot</h1>
<ol>{names}</ol>
</html>
"""


if __name__ == "__main__":
    if "--page" in sys.argv:
        with open("board.html", "w") as f:
            f.write(page(people()))
        sys.exit()
''',
)
path.write_text(text)
test = pathlib.Path("test_waiting.py")
test.write_text(
    test.read_text().replace(
        "\n\nif __name__",
        '''
    def test_page_holds_everybody_in_order(self):
        rows = [
            {"name": "O'Dell & Co", "asked": "2025-01-01", "village": "no"},
            {"name": "b", "asked": "2025-02-01", "village": "yes"},
        ]
        self.assertIn("<li>b</li><li>O&#x27;Dell &amp; Co</li>", waiting.page(rows))


if __name__''',
    )
)
M
python3 waiting.py --page
sed -i '' 's/- \[ \] \*\*M2/- [x] **M2/' PLAN.md
printf '\nFor the board in the shed, run `python3 waiting.py --page`, then open `board.html` and print it.\n' >> README.md
echo 'python3 -m unittest; board.html opened,,2027-01-01,R2,"2 tests pass; all six on one sheet, read from a step away",pass,M2' >> verification.csv
echo 'a reviewer with no part in the work read the whole project,,2027-01-01,"R1, R2","two small faults in the page, both put right",pass,review' >> verification.csv
echo 'build,claude-opus-5-6,2.10,2027-01-01' >> costs.csv
python3 -m unittest -q 2> /dev/null
rm -rf __pycache__
printf '__pycache__/\n' > .gitignore
at 2027-01-01T11:02:00Z
git add .gitignore PLAN.md README.md waiting.py test_waiting.py board.html verification.csv costs.csv
git commit -q -m "feat: make the page for the board"
git push -q origin feat/board-page
git fetch -q
