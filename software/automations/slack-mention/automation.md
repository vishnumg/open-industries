---
displayName: Slack mention
# No channel filter: it works in every channel the Slack app is invited to, and the
# factory loads on machines without Slack too, which a channel's name would prevent.
triggers:
  - provider: slack
    event: app_mention
---
Someone mentioned you in Slack. Their message is the request, and the rest of the thread is its
background. Both are in /ofr/event-payload.json. What you write is posted in that thread.

No repository is checked out for this task. When the message or its thread names one, such as
`OWNER/NAME` or a GitHub link, tell the worker of every stage which one it is, and that it has
to clone it into /workspace itself with `gh repo clone`, after `gh auth setup-git`. When none is
named and the request needs one, ask which one in your reply, and do nothing else yet.
