# Context card

Fill this at Gate 2 from the build and the context pack. Show it to the user
in under 12 lines. Mark each field **Given**, **Inferred** or **Missing**.
Inferred fields need a one-clause reason. Missing fields lower the confidence
of every finding that depends on them.

```
PRODUCT        <one line: what it is and the stage>
TYPE           <archetype from archetypes.md, or two if hybrid>
USER           <role, what they own, what they are judged on>
TRIGGER        <the moment they reach for this product>
PAIN           <what is hard, slow or risky for them today, in their words>
JOB            <the single job, one sentence: "<user> can <outcome> without <pain>">
SOURCE OF TRUTH <the user's own document, template, CRM view or process the product anchors on, or "none">
VALUE WE ADD   <what the user cannot get from their own source alone>
ACTIONS        <the real decisions or actions the user takes after reading, usually 1 to 3>
NUMBER LABELS  <the headline numbers and the label, unit and window each is shown with>
SETTLED        <decisions already agreed that the review must not reopen>
KNOWN GAPS     <what the builder already knows is unfinished>
```

## Quality bar for each field

- **USER.** A role and a context, not "customers". If the user is a person
  who is proud of their own document, say that: it changes how much of their
  wording may be changed.
- **TRIGGER.** A moment in their workflow, not a feature. "Before a quarterly
  refresh of the playbook" is a trigger. "When they open the dashboard" is not.
- **PAIN.** Written without the product's name or feature names. If the pain
  only makes sense with the product in the sentence, it is not yet a pain.
- **JOB.** One job. An "and" joining two different outputs means two jobs and
  two reviews. Name the first one and ask which to review.
- **TYPE.** Decides which checks run. A dashboard gets metric and chart checks;
  a flow gets step and validation checks; an AI suggestion tool gets
  evidence and value-add checks. See archetypes.md.
- **SOURCE OF TRUTH.** Applies only when the user brings their own material.
  If the product reshapes the user's own material, the
  source is the anchor and the product is a redline of it, not a replacement.
  If there is no user source, write "none" and move to VALUE WE ADD.
- **VALUE WE ADD.** If this equals what the source already says, the product
  has no reason to exist for that section. Flag it at Gate 2.
- **ACTIONS.** If the user cannot name what they do next, the product ends in
  an insight, which is a Gate 3 finding.
