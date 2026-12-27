---
displayName: Linear issue
# No team or project filter: the label alone says that an issue is for this factory.
triggers:
  - provider: linear
    event: issue_labeled
    filter:
      labels: [factory]
---
Someone labeled a Linear issue for you. The issue is the request, and its comments are the
background. Both are in /ofr/event-payload.json, under `data` and `thread`. What you write is
posted as a comment on that issue.

When the payload has `repository.full_name`, that repository is checked out for this task. Without
it, none is: when the request needs one, ask in your reply which one it is, as `OWNER/NAME`, and do
nothing else yet. Say too that linking the repository in the Linear project spares the question.
Once you know it, tell the worker of every stage which one it is, and that it has to clone it into
/workspace itself with `gh repo clone`, after `gh auth setup-git`.
