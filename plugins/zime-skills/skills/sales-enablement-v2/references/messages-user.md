# Odd answers from the user

| The user | Do this |
|---|---|
| Says "yes" before seeing the cost | Show counts and cost first, then ask again. |
| Says "maybe", "not sure", or asks a question | Answer it. Ask the yes question again. Do not build. |
| Says "no" or "stop" | Say nothing was built or charged. Offer to change the choices. |
| Changes subject, dates or deals after the cost | Call `artifact_build` without `confirm` again and show the new cost. The old yes no longer counts. |
| Picks a number or a word that fits no choice | Ask again with the same choices and name the closest one. |
| Asks to skip the cost step | Say the cost must be seen first, then show it. |
| Asks for a page of two types at once ("battle card and playbook") | Do one at a time, each with its own cost and yes. |
| Asks for a battle card on a product, objection or region | Say a battle card is about one competitor, and offer a playbook or learning path. |
| Asks to approve, reject, publish or refresh in chat | Point to the button on the page. |
| Says "cancel the build" | Say a started build cannot be cancelled from chat. Offer to leave it, and do not read it. |
| Asks for something else mid-way | Answer it, then offer to continue the page with the choices kept. |
| Goes quiet, then returns with a new message | Continue from the last open question. Ask for the yes again if a cost was shown before today. |
| Sends a refresh line copied from a page | Follow "Refresh" in `flow.md`. The line names the kind, the title and the version id. A battle card refreshes on the page itself. |
| Asks for a copy of the page | Say the page has an Export button, and give the artifact. |
| Attaches a file that is not a document of this kind | Say what you see in one line and ask whether to check it as the page, or build from calls. |
| Attaches a file over 60,000 characters | Say the limit and ask which part to check. |
| Asks for win rates or loss reasons that are not recorded | Say Zime does not record that, and show the counts it does have. |
