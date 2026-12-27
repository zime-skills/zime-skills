# Getting the page file

Zime's server makes the page file. This skill holds no page template and no build program.

1. Call `artifact_page` with `kind` and `version_id`. For a battle card also send `subject_id`. The answer has `download_url`, `title`, `bytes`, `notes` and the counts of the page.
2. Run one command, from your working folder:

```
curl -sSf -o out.html "DOWNLOAD_URL"
```

3. Publish `out.html` as it is, with the `title` of the answer. Never open it to retype, shorten or change it, and never write a page by hand.

The link lives for a few minutes and needs no sign-in: do not show it to the user, put it in a page or keep it. When it has expired, call `artifact_page` again. Lines of `notes` are about Zime's data: there is nothing to fix.
