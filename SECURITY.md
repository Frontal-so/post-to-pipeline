# Security and your data

This kit is text: instructions, method pages, a practice company and three practice plays, plus one Python script for people who change the kit. Nothing in it connects to your accounts. This page says what reaches ChatGPT, what to keep out of it, what your plan's data settings do, and how to report a problem. Everything said here about ChatGPT comes from OpenAI's help pages as they read on 23 December 2026, each one linked.

## What this repository can touch

- **Nothing on its own.** ChatGPT can use the files you add to your project and the text you paste. The kit sends nothing anywhere and holds no key, token or password.
- **`tools/check.py`** reads and writes files inside this repository's folder only. It makes no network call and needs no dependency beyond Python's standard library.
- **Your apps, only if you connect them** in ChatGPT. That is ChatGPT's own feature, under your plan's settings, and this kit needs none: see [Safety](setup/safety.md) for the app permission settings OpenAI describes.

## Try it with none of your data

The practice project runs the kit on a fictional company (reading a play, the fit check, the drafts and the launch card; the link step and the read-out need your own play and results): every name, number and address in [`practice/`](practice/README.md) is made up and labelled so, and the three plays are written by Frontal. Use it to see how a play is read, checked and written up before any of your own company, list or contacts go into ChatGPT.

## What to keep out of your uploads

OpenAI's own advice is short: "Please don't share any sensitive information in your conversations." ([What is ChatGPT?](https://help.openai.com/en/articles/6783457-what-is-chatgpt)) For this kit, that means:

- **Your company profile holds what you would show a new hire,** not more: no contract terms, pricing exceptions, board material or anything under a confidentiality agreement. A customer goes in heading 7 only if you may name them in public, with their written permission.
- **A screenshot shows whatever was on screen.** Check it holds only the post: no messages, notifications or other people's details around it.
- **Paste only the columns a step reads.** For the launch gate, that is your target rows (company, contact, title, the fact and its source). The way that shares least: run the do-not-contact match in your CRM or sending tool and paste only the rows left. If you paste the export instead, paste only its companies and email addresses. A phone number, a home address or a private note from your CRM is not on that list.
- **No passwords, keys or account numbers,** in a file or a chat.
- **Check your own obligations** to the people on your lists (your privacy notice, your customers' contracts, the law where you sell). This kit does not settle them for you.

## Your plan's data settings

- **Free, Plus and Pro:** OpenAI says data sharing is on by default for personal workspaces, and that you can turn off **Improve the model for everyone** and keep your chat history, under **Settings > Data controls** ([Data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)). OpenAI also says it may use information accessed from projects to train its models when that setting is on ([Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)).
- **Business, Enterprise and Edu:** OpenAI says that by default it does not use content from these workspaces to train its models ([Data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)).
- **Feedback:** if you select thumbs up or thumbs down on an answer, OpenAI says the whole conversation may be used to train its models ([Data controls in ChatGPT](https://help.openai.com/en/articles/7730893-data-controls-faq)).

Settings change. Check your own plan's page before you upload real data.

## Shared projects

Every member of a shared project can view and download the files added to it ([Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)). Put in a shared project only what the whole team may see, and keep your lists in your own project.

## If you change the kit

A fork of this public repository is public. Keep your company profile, your lists and your saved posts out of it: work on them outside the repository's folder, or in a folder named `private/`, which Git ignores here.

## Report a problem

Report it privately on GitHub: open this repository's **Security** tab and choose **Report a vulnerability**. Only you and the repository's maintainers see the report. Please do not open a public issue for a security problem. For a mistake in the method or a fact about ChatGPT that has changed, a public issue is fine.
