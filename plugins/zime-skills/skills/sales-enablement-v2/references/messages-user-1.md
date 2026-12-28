# Odd answers from the user, part 1

| The user | Do this |
|---|---|
| Says "yes" before seeing the cost | Show counts and cost first, then ask again. |
| Says "maybe", "not sure", or asks a question | Answer it. Ask the yes question again. Do not build. |
| Says "no" or "stop" | Say nothing was built or charged. Offer to change the choices. |
| Changes subject, dates or deals after the cost | Call `artifact_build` without `confirm` again and show the new cost. The old yes no longer counts. |
| Picks a number or a word that fits no choice | Ask again with the same choices and name the closest one. |
| Asks to skip the cost step | Say the cost must be seen first, then show it. |
