# Test results

Command each time: `python3 main.py /tmp/fridge2-test`, then the
output file was checked for exactly one line and at most 160
characters.

## Run 1 — tournament winner as written

```
wrote /tmp/fridge2-test/entry.txt (118 chars)
sunday-you stocked me with kale, salmon, and a plan. 3am wednesday: shredded cheese over the sink. i keep the receipts
1 lines
118 chars, single line: True
PASS single line <=160
```

Improvement 1: "shredded cheese over the sink" is tidy; the shameful
version everyone recognises is eating it by the handful, no plate,
no dignity. Added "by the handful". The first edit broke the string
quoting in `main.py`; improvement 2 repaired the ENTRY block into
three clean concatenated parts and the file was re-read to confirm.

## Run 2 — final, after improvements 1 and 2

```
wrote /tmp/fridge2-test/entry.txt (133 chars)
sunday-you stocked me with kale, salmon, and a plan. 3am wednesday: shredded cheese by the handful over the sink. i keep the receipts
133 chars, single line: True | <=160: True
PASS single line <=160
```

Final entry: 133 characters, single line, written to `entry.txt` in
the directory given as `argv[1]`, or `/output` when no argument is
passed. `main.py` refuses to write an empty, multi-line, or
over-160-character entry.
