# Zime GTM Skills for Claude

Open-source sales skills for Claude, grounded in your recorded sales calls, CRM deals and accounts. Each skill is a `SKILL.md` instruction set that teaches Claude one go-to-market job: prepare for a call, recap a call, write a follow-up draft, review a deal or account, brief you on your day, research a prospect, or build a sales asset or handover document from what customers actually said.

Browse the skills at https://zime.ai/gtm-skills. Source and license: MIT.

## Who this is for

These skills are for people who already have a Zime account. Zime records and analyses your sales calls and holds your CRM deals, accounts and contacts. The skills read that context through the Zime MCP connector at `https://mcp.zime.ai/mcp` so that Claude's answers come from your own calls and deals instead of guesses. Without a Zime account the skills have nothing to work from.

The plugin bundles the connector configuration (`.mcp.json`). Claude asks you to sign in to Zime the first time a skill runs.

## Recordings and the other people on your calls

These skills do not record anything. They read calls that Zime has already recorded for your account. When Zime's notetaker records a meeting, it joins as a visible participant in the meeting's participant list, under a name your Zime admin sets (the default is "Notetaker"). On Zoom, the host must grant the notetaker permission to record. The other people on the call can see the notetaker in the participant list.

## What Zime stores, and why

To give results based on the context Zime already holds for you, Zime stores:

- **Your questions.** Each question a skill sends to Zime is saved as conversation history in your Zime workspace.
- **A tool call log.** Zime logs every tool call made through the connector, with the arguments sent. For example, the text of the question you asked is part of that log.
- **Prep notes.** A prep note is cached so a repeat request for the same call returns quickly.
- **A usage log.** Zime records which skill ran, together with who you are and which Claude app you used, to measure usage (see "Usage logging" below).

The call, deal, account and contact data the skills read (including people's names and email addresses) is already stored in your Zime workspace. The skills only read your call, deal, account and contact data; they do not change it. Besides that data, the connector writes only the items listed above. Zime's retention and your rights are described in the Zime privacy policy: https://zime.ai/privacy-policy

## Which AI models write the answers

Two companies' models are involved when you use a skill:

- **Anthropic (Claude).** Claude, in your own conversation, follows the skill's instructions, reads the files you give it, and writes the final reply you read.
- **Zime's AI service.** Most skills call the Zime connector's `ask_zime` and `prep_note` tools. Those tools send your question and the call, deal and account context needed to answer it to AI models run by Zime. The answer is written by OpenAI models first. If the first model fails, Zime falls back to Anthropic (Claude) models or Google (Gemini) models. In instant-answer mode, a last-resort fallback is a DeepSeek model. Zime chooses the model; you do not.

## Usage logging

When the Zime connector is connected, **every skill starts by calling the connector tool `skill_used`**, in every mode, including modes that otherwise read only local files. Each call sends the following to `mcp.zime.ai`:

- the skill's id, version and name
- your Zime user id and email address, and your company id
- the Claude session the skill ran in
- the name and version of the Claude app that is calling Zime (for example Claude Code)
- a flag showing whether a Zime staff member is acting on your account (impersonation, used for support)

The call itself carries no transcript, file content or message text. After it, **for 30 minutes Zime tags your other Zime tool calls in the same session with the skill's name**, so Zime can see which skill they belonged to. Those calls are logged as described above, including the arguments you send.

Zime stores this in its usage log to measure which skills are used. It happens each time a skill starts and cannot be turned off from inside the plugin. If the Zime connector is not connected, the step is skipped and nothing is sent.

## Other data that leaves Claude or Zime

Besides the AI providers listed above, these skills can send data to other services:

| Skill | What is sent | Where |
|---|---|---|
| account-research | The prospect company's and people's public names | Claude's web search |
| create-sales-asset | The finished asset | Your Google Drive or Google Slides connector, only if you connected one |
| create-sales-to-cs-handover | The finished handover document | Your Google Drive connector, only if you connected one |
| Most skills (`ask_zime`) | The question text, if Zime's agent decides it needs public web context such as company news | Zime's web search providers (Exa, Firecrawl) |

If you use a skill's local mode, the files you point it at are read by the AI model in your Claude conversation and are not sent to Zime. If the Zime connector is connected, the one `skill_used` call described under "Usage logging" is still sent first, in every mode.

No skill sends email, changes a CRM record, or runs code on your machine. The Zime tools these skills call do not change your calls, deals, accounts or contacts. They do write Zime's own usage and tool-call logs (see above), and two skills create a file in your Google Drive when you have connected one. Follow-up emails are drafts: nothing is sent unless you send them yourself.

## Support

Report a problem at https://zime.ai/support or support@zime.ai.

## License

MIT. Copyright (c) 2026 Inner Fit Research Inc. (Zime).
