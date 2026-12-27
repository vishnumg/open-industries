# How to write a factory's README

It answers what a reader asks before trusting a factory with work, in two minutes. Every
factory answers the same questions in the same places, so whoever knows one can read them all.

| Reader | Asks | Finds it in |
| --- | --- | --- |
| Someone choosing a factory | What do I give, what do I get, what does it cost? | First sentence and table |
| Its owner | When does it need me, and what does it do without me? | Table |
| Someone starting it | What does it need, and what do I type? | `Start` |
| Someone waiting for it | What happens now, and what comes next? | `How it works`, first diagram |
| Someone deciding whether to trust it | Who does the work, and who checks it? | `Who does it`, second diagram |
| Someone it surprised | Is that normal? | `Good to know` |
| Someone changing it, person or agent | Which file decides that? | `Look closer` |

Workers do not read it. What they must know goes in their own files.

## Rules

1. **At most 400 words**, diagrams not counted, in this order, with no other headings. `Credits` may follow at the end.
2. **Say what happens to the reader**, not how the factory is built.
3. **Write a fact once.** What the factory's files say gets a link. What is true of every
   factory goes in [Running a factory](RUNNING.md).
4. **Put the uncomfortable parts in the table:** what it does without asking, and real costs
   with their month. Without a real run, write "Not measured yet".
5. **Good to know has at most five points**, each of which would surprise a new user.
6. **Draw what branches, write what does not.** Two Mermaid diagrams, which GitHub draws: the
   way of a request, with every stage and gate, and the workers. Yellow is always the reader.
   Rare routes may stay out. The text beside a diagram does not repeat its arrows.
7. **Change it with the factory.** `python check.py` fails when a stage, a route, a gate, a worker, a secret or
   a link is wrong or missing.

## Template

````markdown
# <folder name>

<One sentence: turns what into what.>

| At a glance | |
| --- | --- |
| **You give** | <what a request holds> |
| **You get** | <what arrives, and where> |
| **It asks you** | <each time it waits for a person, or "Nothing while it works"> |
| **It does alone** | <what it changes, publishes or spends without asking> |
| **It costs** | <money for a real task, with the month> |

## Start

Needs <secrets>. [Running a factory](../RUNNING.md) shows how to add it and start a task.

<Two to four requests to copy.>

## How it works

```mermaid
flowchart TD
    start([Your request]) --> <stage>
    <stage> -->|<when>| <gate>{{You <decide what>}}
    <gate> --> handoff
    handoff --> done([Reply to you])
    class start,<gate>,done you
    classDef you fill:#fde68a,stroke:#b45309,color:#1f2937
```

1. **`<stage>`** <what it does for the request, in one line, with its `gate` if it has one>

## Who does it

```mermaid
flowchart TD
    you([You]) <-->|requests, replies| foreman["<b>foreman</b><br/>hands out work, replies"]
    foreman --> <worker>["<b><worker></b><br/><what it does>"]
    class you you
    classDef you fill:#fde68a,stroke:#b45309,color:#1f2937
```

<One line: who checks whose work.>

## Good to know

- **<The surprise.>** <What to do about it.>

## Look closer

- [<What it decides>](<file>)
````
