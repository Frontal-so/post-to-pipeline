# Set up Post to Pipeline in ChatGPT

Two projects: a practice one to see a play run on a made-up company (optional), then your own. No code, no Git, nothing to install. ChatGPT's menus below are quoted from OpenAI's help pages as they read on 23 December 2026.

**What you need:** a ChatGPT plan with Projects (OpenAI: access to projects is included with every qualifying ChatGPT plan, [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)), and the three files in the [`chatgpt`](../chatgpt) folder:

| File | What it is | Where it goes |
|---|---|---|
| [`instructions.txt`](../chatgpt/instructions.txt) | how ChatGPT works in the project | pasted into the project's instructions |
| [`post-to-pipeline.md`](../chatgpt/post-to-pipeline.md) | the method: Frontal's rules, the profile set-up, Run this play, Read out my pilot | uploaded to both projects |
| [`practice-company.md`](../chatgpt/practice-company.md) | a fictional company and three practice plays | uploaded to the practice project only |

**Get the files:** on this repo's main page, select the green **Code** button, then **Download ZIP**, and unzip it. Or open each file above and use GitHub's download button.

## Part A: the practice project (optional, do it first)

1. **Make the project.** On the web, hover over **Projects** in the sidebar, select the plus icon (+) for a new project, name it `Post to Pipeline Practice` and select **Create project**. If you are offered a memory setting, choose **project-only memory**: OpenAI says chats in such a project cannot reference conversations outside it, and chats outside it cannot reference its conversations. You can also change it later in the project's settings.
2. **Paste the instructions.** Open the project, select the more options menu (•••) in the upper-right corner, then **Project settings**. Paste all of `instructions.txt` into the **Instructions** field.
3. **Add two files.** Upload `post-to-pipeline.md` and `practice-company.md` to the project.
4. **Run the three practice plays.** Start a chat in the project and say `Run practice play 1`. Then, each in a new chat, `Run practice play 2` and `Run practice play 3`. Play 1 fits the practice company, play 2 is missing answers on purpose (ChatGPT should ask for them, not invent them), and play 3 should not be run at all.
5. **Compare** each answer with what a good one looks like: [play 1](../examples/01-new-depot-outbound.md), [play 2](../examples/02-what-broke-this-week.md), [play 3](../examples/03-finance-dinners.md). Those are written by Frontal as targets, not produced by ChatGPT. Do not upload them to the project: they hold the answers.

Every practice answer starts with "Practice:". The practice company lives in its own project: on default memory, OpenAI says a project's chats can reference conversations in other projects unless the other project uses project-only memory. That is why step 1 picks it.

## Part B: your own project

1. **Make a second project**, named `Post to Pipeline`, and paste the same `instructions.txt` into its instructions. Leave its memory on the default: OpenAI says some tools may be unavailable in a project with project-only memory, and your profile step uses web search.
2. **Upload `post-to-pipeline.md`** to it. Not the practice file.
3. **Make your company profile.** In a chat in the project, say `Set up my company profile`. ChatGPT asks for your website and tries to read it with web search. If it answers without searching, select **+** in the message box, then **Web search** ([ChatGPT search](https://help.openai.com/en/articles/9237897-chatgpt-search)). In a managed workspace, OpenAI says to ask your administrator whether web search is enabled for your role. If it still cannot read your site, paste your homepage and one product page as text. It then asks for what the site does not say. Add the profile to the project: OpenAI lets you add reference material by uploading files or by pasting text. [What goes in the profile](company-profile.md), with a worked example.
4. **Run a play.** Start a new chat in the project, share a play you saved (below) and say `Run this play`.
5. **Set your three numbers.** When ChatGPT runs the play (as is or adapted), the answer leads with a launch card; when it decides not to, you get the reasons and the closest version that would fit instead. You set the owner, the launch date and the pass line before day 1: ChatGPT asks for them and shows how to choose a pass line from your numbers. Until every item of the launch gate is in hand (your list, your current do-not-contact export, every asset the drafts offer, your sending setup and the rest), the card says "Draft only: not launch-ready". When you answer, ChatGPT gives back the launch card alone, filled in.
6. **On the last day,** say `Read out my pilot` and paste your results log.

## Three ways to share a play

| Way | How | What to know |
|---|---|---|
| **Pasted text** (start here) | Copy the post's words and paste them into the chat. | Not a file upload, so the best way on the Free plan. The instructions still ask ChatGPT to show "What I read" first. |
| **A screenshot** | Select **+** in the message box, then **Add photos & files**, or drag or paste the image into the chat ([Image inputs FAQ](https://help.openai.com/en/articles/8400551-image-inputs-for-chatgpt-faq)). | PNG, JPEG or non-animated GIF, up to 20 MB. OpenAI says unclear images give less accurate results: enlarge the text, but do not crop details. A long post or a carousel may need several screenshots. Add it to the chat, not to the project's files. |
| **A link** (try it) | Paste the post's address. | ChatGPT may not be able to open it: OpenAI says it may not be able to read a site because of technical issues, paywalls or a site's robots.txt settings, and OpenAI's help pages did not say, on 23 December 2026, what ChatGPT does with a LinkedIn post link. On LinkedIn, a post set to Connections only is visible only to the author's 1st-degree connections, and a post from a member whose profile is not public only to signed-in members. So after a link, the instructions ask ChatGPT to show "What I read" and wait for your yes. If it is not the post, paste the text. |

**Where your saved LinkedIn posts are:** on desktop, select **Saved Items** on the left of your LinkedIn homepage, then **Saved posts and articles**; on mobile, tap your profile picture, then **Saved posts** ([LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a527126/save-content-in-your-feed?lang=en)).

A play is runnable when it says, or lets you work out, who was targeted, what was done or sent, through which channel, and what came of it or why it should work. A bare email with no context, or a framework nobody says they ran, is not: ChatGPT will ask for the missing context.

## On the Free plan

OpenAI allows Free users 3 file uploads a day and 5 files per project ([File uploads FAQ](https://help.openai.com/en/articles/8555545-file-uploads-faq), [Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)). The practice project uses 2 uploads; your own project 1, if you paste the profile and the play as text. That is 3, so both fit one day only if nothing else is uploaded; OpenAI also says failed upload attempts can sometimes count, and that it may lower limits at peak hours. Otherwise, do Part B the next day. OpenAI's help pages did not say in words, on 23 December 2026, whether a screenshot added to a chat counts toward the 3; images sit in the same section of its upload rules, so this kit counts each screenshot as one upload.

## Your data

Leave out anything you would not show a new hire: customer names without permission, private messages, contract terms. For the launch gate, paste only the columns a step reads: your target rows (company, contact, title, the fact and its source). The way that shares least: run the do-not-contact match in your CRM or sending tool (opt-outs, hard bounces, customers, open deals, competitors and partners) and paste only the rows left and the reason each removed row went. If you paste the export instead, paste only its companies and email addresses. No phone numbers, home addresses or private CRM notes. On Free, Plus and Pro, OpenAI says it may use information accessed from projects to train its models if your "Improve the model for everyone" setting is on; you can turn it off under Settings, then **Data controls** ([Data controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq)). More in [safety](safety.md) and [SECURITY.md](../SECURITY.md).

## Share it with your team

Share the project: open it, select **Share**, enter a name, email address or group, then choose chat or edit access ([Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)). Every member can view and download the project's files. A shared project uses project-only memory and cannot be switched back to the default, and OpenAI says that can limit some tools without naming which. So keep the company profile in the project, keep only what the whole team may see, and if ChatGPT cannot read a website there, paste the text. Free projects take up to 5 collaborators, Plus and Go 10, Pro 100. Each person runs plays in their own chats.

## Keep it current

- Your company changed (a new offer, a new segment, a new result you may quote): say `Set up my company profile` again and replace the profile in the project.
- This kit changed on GitHub: download `post-to-pipeline.md` again and replace it in your project.

## When something goes wrong

- **ChatGPT skipped a step or the launch card.** Say `Follow every step of Run this play`. If it still drifts, open [`post-to-pipeline.md`](../chatgpt/post-to-pipeline.md), copy the Run this play section and paste it into the chat with your play.
- **It filled in your owner, date or pass line.** Say `Those are mine to set. Ask me.` Then set them yourself.
- **It could not open your link, or read something else.** Paste the post's text, or add a screenshot.
- **It used today's date on the practice company.** Say `Use the practice date, Monday 9 February 2026`.
- **It asks for your profile in every chat.** Check the profile is in the project, not only in a chat.
- **An upload is refused.** Check the format and the plan's limits above.

## More

- [Safety](safety.md): what the instructions ask, what ChatGPT itself does, and what you still check.
