# Zime Sales Enablement for Claude

One skill, `sales-enablement`, that builds three pages from your recorded sales calls and CRM deals: a competitor battle card, a product sales playbook and a learning path (seller course).

Source and license: MIT.

## Who this is for

People who already have a Zime account. The skill reads your calls and deals through the Zime MCP connector at `https://mcp.zime.ai/mcp`. Claude asks you to sign in to Zime the first time it runs.

## Recordings and the other people on your calls

This skill does not record anything. It reads calls that Zime has already recorded for your account. When Zime's notetaker records a meeting, it joins as a visible participant in the meeting's participant list, under a name your Zime admin sets (the default is "Notetaker"). On Zoom, the host must grant the notetaker permission to record. The other people on the call can see the notetaker in the participant list.

## What is sent to Zime

- The subject, date range, deal filters and other choices you make.
- The full text and file name of a document you attach for checking. Zime saves it.
- Your approvals, rejections and edits made on a page.

Zime logs the tool calls made through the connector, with their arguments. Builds use AI models run by Zime and spend Zime AI credits. A build starts only after you confirm the cost. Zime's retention and your rights are described in the privacy policy: https://zime.ai/privacy-policy

## What runs on your machine

Zime's server builds the page file. The skill asks Zime for a download link that expires after a few minutes, and Claude saves the file with one `curl` command in your working folder. The plugin holds no programs or page templates.

## The page

Claude publishes the page as an artifact. Its buttons call the Zime connector (refresh, version history, review, publish). A learning path page also stores each reader's progress.

## Support

Report a problem at https://zime.ai/support or support@zime.ai.

## License

MIT. Copyright (c) 2026 Inner Fit Research Inc. (Zime).
