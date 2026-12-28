# Subject types

A playbook or a learning path is about one subject of one type. A battle card is about a competitor only.

| `subject_type` | `subject` is | Calls read | Example |
|---|---|---|---|
| `product` | a product name | calls that name the product | ZTNA |
| `competitor` | a competitor name (learning path) | calls tagged with the competitor | Gong |
| `topic` | any free text | calls whose heading or excerpt holds the text | handling security reviews |
| `objection` | an objection category or tag | calls that raised that objection | Pricing & budget |
| `pain` | a pain type or pain name | calls that raised that pain | Visibility gaps |
| `stage` | a CRM deal stage label | calls held while the deal was in that stage | Discovery |
| `industry` | a CRM account industry | all calls of deals in that industry | Computer Software |
| `region` | a sales region | all calls of deals in that region | EMEA |

For objection, pain, stage, industry and region, Zime reads the newest 100 closed and the newest 100 open matching deals. The cost answer counts at most 100 per group; the `artifact_subjects` list counts all. Say this when a count is 100 or more.

## Picking the type

- Take the type from the request: "objections about price" is `objection`, "for healthcare" is `industry`, "for APJ" is `region`, "at PoC" alone is `stage`, "our X product" is `product`.
- "X playbook at PoC stage", where X is a product, stays type `product` with `stages` set to that stage. The page is a one-stage playbook.
- When two types fit, ask which one, with the types as click choices.

## Listing the values

Call `artifact_subjects` with `kind` and `subject_type`. Show the values with their won and lost deal counts, the largest first, ten at most, and say the user may type another name. Add `query` to narrow a long list.

- An empty list with a `reason`: say the reason as it came and offer another type.
- An empty list with no `reason`: say Zime lists nothing of this type for this workspace, and offer to type a name or pick another type.
- A `topic` with no saved page is never listed. The user types it.
- Counts of the list are for the last 6 months. A wider date range can show more.

## Calling the other tools

Send `subject_type` on `artifact_build`, `artifact_get` and `artifact_versions` for every type, and always for the five types objection, pain, stage, industry and region. Without it Zime reads the name as a product or a competitor. After a build, use the `version_id` to read the page, not the name.

The type is kept in the page title for the five new types: "Discovery stage playbook", "Healthcare industry learning path".
