# software

Turns a request into merged pull requests, in any GitHub project or a new one.

| At a glance | |
| --- | --- |
| **You give** | A repository, and a feature, a bug, an idea for an app or a question |
| **You get** | Merged pull requests, how to try them, and a list of what could not be checked |
| **It asks you** | To approve the plan of a new project or a real design choice, to try a first version, and to approve a risky change |
| **It does alone** | Merges everything else that passes its own review, and reverts a merge that breaks the project |
| **It costs** | $2 to $21 for each of the first three tasks (December 2026) |

## Start

Needs `GITHUB_TOKEN`. [Running a factory](../RUNNING.md) shows how to add it and start a task.
For a new project, create its repository on GitHub first.

```text
Add a mute button
Exports over 10 MB fail
Build a web app that shows tonight's sky where I am
How is the pitch computed?
```

## How it works

```mermaid
flowchart TD
    start([Your request]) --> triage
    triage -->|small change| implement
    triage -->|new project or design choice| plan
    triage -->|question| handoff
    plan --> plan-approval{{You approve the plan}}
    plan-approval --> implement
    plan-approval -->|several tasks| handoff
    implement --> review
    review -->|fault| implement
    review -->|passed| merge
    review -->|first version| try-it{{You try it}}
    review -->|risky| approval{{You decide}}
    try-it --> merge
    approval --> merge
    merge -->|next slice, or it broke| implement
    merge -->|all done| handoff
    handoff --> done([Reply to you])
    class start,plan-approval,try-it,approval,done you
    classDef you fill:#fde68a,stroke:#b45309,color:#1f2937
```

1. **`triage`** puts the request in precise terms and picks the route.
2. **`plan`** waits for you at `plan-approval`. The tasks of a larger plan go on the project's
   [task list](../RUNNING.md#task-lists), and start one after another.
3. **`implement`** builds one slice as a pull request, with tests.
4. **`review`** tries to break the change. You may have to try it at `try-it`, or decide at
   `approval`. Your no sends it back.
5. **`merge`** merges it and checks the main branch.
6. **`handoff`** reports to you.

**`improve`** runs apart from tasks: a weekly [improvement round](../RUNNING.md#improvement-rounds).

## Who does it

| Worker | Job | Checked by |
| --- | --- | --- |
| `foreman` | Hands out the work and replies to you | Judges |
| `triage` | Understands the request | Judges |
| `plan` | Designs | You |
| `implement` | Builds | `review` |
| `review` | Tests, decides and merges | Judges |
| `improve` | Changes the factory | `review`, and you for protected parts |

Judges only grade, for `improve` to learn from.

## Good to know

- **Its limits are its own rules.** Only branch protection, which you set on GitHub, stops a
  merge for certain.
- **Approving at `approval` also merges.**
- **Your project's rules win.** Put them in its `CLAUDE.md`.
- **Workers have internet access** and your `GITHUB_TOKEN`.
- **It merges its own improvements** when tests show a gain, except to its tests, review
  and security.

## Look closer

- [When a change passes, fails or needs you](workers/review/worker.md)
- [The script that spots risky changes](skills/check-the-change/SKILL.md)
- [Every route and gate](factory.yaml)
- [How finished work is graded](scorers/)

## Credits

Planning, bug-fixing, verification and review adapt ideas from
[pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (MIT licence).
`translate-intent` follows the "prompt translator" that xQc built on stream after Lauren Tan's
advice on precise vocabulary.
