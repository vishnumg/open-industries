Write the plan for this request, from the triage findings.

1. Read the parts of the project the triage findings name, with the feature
   specs and decision records they touch.
2. Open with the translated request from triage, its terms and assumptions.
3. Write the data shape, the approach, the acceptance criteria with the full-size
   case, how it will be verified, the files, and the slices in the order they will be built.
4. Draft the changes to feature specs and decision records.
5. When you have a `propose_tasks` tool and the plan has two or more slices, call it with
   the whole plan and one task for each slice. Then open the `plan-approval` gate. With one
   slice, do not call it.
6. If the person sent comments on an earlier plan, address each one and say
   what changed. If the slices changed, propose the tasks again.
7. End with one line: `Owner's approval: needed, because <reason>` or
   `Owner's approval: not needed`.
