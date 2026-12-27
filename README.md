# Email Extractor

A small Python script that reads a text file, finds every email address in it,
and saves the unique ones to a separate file.

Useful when you have a messy notes file, a page you copied off the web, or a
list of contacts, and you only want the addresses out of it.

## Features

- Finds addresses anywhere in the text, not just on their own line
- Removes duplicates and keeps the order they first appeared in
- Cleans up the punctuation that usually sits next to an address in a sentence
- Reports how many addresses it found and how many duplicates it skipped
- Lets you pick the output filename, or uses `emails.txt` by default
- Handles Unicode text, so a file with Hindi, Chinese or accented characters
  works fine
- Gives a clear message instead of a crash when the input file is missing, the
  output path is invalid, or the arguments are wrong

## Requirements

Python 3.6 or newer. Nothing to install, it only uses the standard library.

## Usage

```
python email_extractor.py notes.txt
```

That writes the result to `emails.txt`. To choose your own name:

```
python email_extractor.py notes.txt cleaned.txt
```

Two arguments at most: the input file, then optionally the output file.
Anything more prints the usage message and exits.

## Example

Say `notes.txt` looks like this:

```
Project contacts

Riya - riya.sharma@example.com
Arjun - arjun@techmail.co.in
Support desk: help@example.org (open 10am to 6pm)
Old address, now inactive: riya.sharma@example.com
Backup: backup.team@example.net.
```

Running the script prints:

```
Found 4 address(es).
Skipped 1 duplicate(s).
Written to emails.txt
```

And `emails.txt` contains:

```
riya.sharma@example.com
arjun@techmail.co.in
help@example.org
backup.team@example.net
```

The repeated address is dropped, the brackets after the support email are
removed, and the full stop after the backup address is gone.

## What it picks up

These all come through correctly:

| Input in the file | Saved as |
| --- | --- |
| `first.last+news@sub.example.co.in` | `first.last+news@sub.example.co.in` |
| `<admin@site.org>` | `admin@site.org` |
| `hello@world.net,` | `hello@world.net` |
| `end@page.io.` | `end@page.io` |
| `"quoted@mail.com"` | `quoted@mail.com` |
| `info@my-company.com` | `info@my-company.com` |

These are ignored because they are not complete addresses:

```
notanemail@        @nodomain.com        plain.text
```

## How it works

| Function | Purpose |
| --- | --- |
| `extract()` | Finds the addresses and drops duplicates |
| `save()` | Writes one address per line |

The pattern that spots an address:

```python
re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
```

Reading it in parts: letters, digits, dots, underscores, percent, plus or
hyphen before the `@`; then the domain name; then a dot and a top level domain
of at least two letters.

Duplicates are tracked in a set, using the lowercase version of each address
for the comparison. That way `Riya@Example.com` and `riya@example.com` count as
the same address. Whichever spelling appears first is the one written out.

## Exit codes

| Code | Meaning |
| --- | --- |
| `0` | Finished, whether or not addresses were found |
| `1` | Wrong arguments, input file could not be read, or output could not be written |

## Concepts used

Regular expressions with `re`, reading and writing files, sets for spotting
duplicates, command line arguments through `sys.argv`, and handling file errors
with `try`/`except`.

## Possible extensions

- Skip addresses from domains you do not care about
- Write a CSV with the line number each address came from
- Take several input files at once and merge the results
