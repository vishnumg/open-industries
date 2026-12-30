# Running a factory

This is the same for every factory here. `NAME` is the factory's folder, such as `software`.

## Set up once

You need Linux, Docker and [Claude Code](https://claude.com/claude-code), and one of these:

| Runtime | Add a factory | Start a task |
| --- | --- | --- |
| [Estate Manager](https://github.com/vishnumg/estate-manager), an app on top of ofr | **Factories > Add a factory > From GitHub**, `vishnumg/open-industries/NAME` | **New workstream** in a project |
| [ofr](https://github.com/vishnumg/open-factory-runtime), in the terminal | `ofr factory add --github vishnumg/open-industries/NAME@main` | `ofr run --factory NAME --repo OWNER/REPO "request"` |
| SuperQode Web, not published yet | **Factory Studio > All Studio Tools > Open Factory Spec**, `vishnumg/open-industries/NAME` | On the same page |

A factory added from GitHub uses the newest version for each new task. The first task takes
longer, because it downloads an image of several gigabytes.

Every factory needs these. Its README names any others.

| Secret | Value |
| --- | --- |
| `GITHUB_TOKEN` | May write contents and pull requests in the repositories it works on |
| `CLAUDE_CODE_OAUTH_TOKEN` or `ANTHROPIC_API_KEY` | From `claude setup-token`, or an API key |

## From Slack

`software` also starts when someone mentions the Slack app, with ofr or Estate Manager. Name the
repository, as in `@factory-bot add a mute button to OWNER/NAME`. It asks and answers in that
thread.

[Create the Slack app](https://github.com/vishnumg/open-factory-runtime/blob/main/docs/slack.md#creating-the-slack-app)
once, and invite it to a channel. **Anyone in that channel can start paid tasks and approve
changes**, so choose one whose members you trust.

## From Linear

`software` also starts when someone adds the label `factory` to a Linear issue, with ofr or
Estate Manager. It asks and answers in the issue's comments, links its pull requests, and moves
the issue to Done once they are merged.

1. Connect Linear once: in Estate Manager under **Settings > Connections**, or
   [by hand](https://github.com/vishnumg/open-factory-runtime/blob/main/docs/linear.md#setting-up-linear).
2. Create the label `factory`.
3. In each Linear project, add a link to its GitHub repository. For an issue without a project,
   put the link in the issue.

**Anyone in the workspace can start paid tasks and approve changes** by a label or a comment.

## Task lists

With ofr and Estate Manager, a project has a task list: what is to do, in order. When you
approve a larger plan of `software`, its tasks go on that list. The next one starts by itself
once the project is free and what it waits for is merged. A task with a question for you holds
up only what waits for it. Tasks that workers find on the way are suggestions, which start only
when you say so.

In Estate Manager, open the project's **Task list**. In the terminal, `ofr list show OWNER/NAME`
shows it, and [ofr's page on task lists](https://github.com/vishnumg/open-factory-runtime/blob/main/docs/task-lists.md)
has the rest. In SuperQode Web, one task builds the whole plan.

## While it works

- **Questions** wait for you in the app, or answer with `ofr answer TASK "approved"` or
  `"changes: ..."`.
- **Corrections:** write to the task what you did not like. Improvement rounds learn from it.
- **When a task waits for you to merge its pull request,** ofr and Estate Manager notice the
  merge and go on. In SuperQode Web, start a new task for what remains.
- **A message after the end** goes on with the same task in ofr and Estate Manager. In
  SuperQode Web it starts a new one.

## Improvement rounds

Once a week, a factory can look for what went wrong in its last 30 days of tasks, find the
cause and change one thing. It runs the old and the new version three times each on the same
test tasks. A change that does not win is closed. A proven repair without a measured gain is
proposed to you. The full rule is in each factory's `workers/review/worker.md`.

**Rounds cost real money.** In ofr and Estate Manager the weekly schedule is on when you add a
factory. This pauses it:

```sh
ofr automation pause weekly-improvement --factory NAME
```

In SuperQode Web it is off until you switch it on.

A round needs:

- the factory added from GitHub;
- test tasks, some visible to it and some hidden, kept out of this public repository;
- a spending limit;
- a `GITHUB_TOKEN` that can also write here, and that cannot reach the test tasks.

## Other runtimes

The files use only the [Open Factory Spec](https://github.com/warpdotdev/open-factory-spec) 0.1
and its extension fields (`x-...`), so any runtime for it can load them. Rounds also need
`x-past-tasks` and `x-comparisons`, and end at once without them. SuperQode 2.50.1 without
SuperQode Web loads the factories but cannot run them, because its workers have no shell,
network or secrets.
