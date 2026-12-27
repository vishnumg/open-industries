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
Exports over 10 MB fail. Find out why and fix it
Build a web app that shows tonight's sky where I am
How is the pitch computed?
```

## How it works

1. **`triage`** puts the request in precise terms and picks the route. A question is answered here.
2. **`plan`** is for new projects and design choices. You approve it at `plan-approval`.
3. **`implement`** builds one slice as a pull request, with tests.
4. **`review`** runs the change and tries to break it. A fault goes back to `implement`. You may
   get a version to try at `try-it`, or a risky change to decide at `approval`.
5. **`merge`** merges it and checks the main branch. Then the next slice starts.
6. **`handoff`** reports to you.

**`improve`** runs apart from tasks: a weekly [improvement round](../RUNNING.md#improvement-rounds).

## Good to know

- **Its limits are its own rules.** Only branch protection on GitHub can stop a merge for certain,
  and only you can set it.
- **Approving at `approval` also merges.**
- **Your project's rules win.** Put them in its `CLAUDE.md`, which every worker reads.
- **Workers have open internet access** and your `GITHUB_TOKEN`.
- **It merges its own improvements** when they win on the test tasks, except changes to how it
  is tested, reviewed or secured.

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
