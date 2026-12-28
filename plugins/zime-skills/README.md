# Zime Sales Enablement for Claude

One skill, `sales-enablement-v2`, that builds three pages from your recorded sales calls and CRM deals: a competitor battle card, a product sales playbook and a learning path (seller course).

Source and license: MIT.

## Who this is for

People who already have a Zime account. The skill reads your calls and deals through the Zime MCP connector. Claude asks you to sign in to Zime the first time it runs.

## Recordings and the other people on your calls

This skill does not record anything. It reads calls that Zime has already recorded for your account. When Zime's notetaker records a meeting, it joins as a visible participant in the meeting's participant list, under a name your Zime admin sets (the default is "Notetaker"). On Zoom, the host must grant the notetaker permission to record. The other people on the call can see the notetaker in the participant list.

## What is sent to Zime

- The subject, date range, deal filters and other choices you make.
- The full text and file name of a document you attach for checking. Zime saves it.

Zime logs the tool calls made through the connector, with their arguments. Builds use AI models run by Zime and spend Zime AI credits. A build starts only after you confirm the cost. Zime's retention and your rights are described in the privacy policy linked from the listing page.

## What runs on your machine

Nothing is installed or run. Claude writes each page as one HTML artifact from Zime's data, and Zime's server builds and stores the data.

## The page

Claude publishes the page as an artifact. Its buttons call the Zime connector: refresh, version history, review, export and publish. A learning path page also stores each reader's progress.

## Support

Use the support link on the listing page.

## License

MIT. Copyright (c) 2026 Inner Fit Research Inc. (Zime).
