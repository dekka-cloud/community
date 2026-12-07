# Contributing a post

## 1. Claim a topic

Open topics carry the `topic` label. Comment on one to say you'd like to write it, and a reviewer will assign it to you, so two people don't write the same post. If you have your own idea, open an issue with the **Suggest a post** form, and once a reviewer agrees it becomes a topic you can claim.

A claimed topic is yours for three weeks. If you need longer, say so on the issue; if it goes quiet, a reviewer may offer it to someone else.

## 2. Write it

Fork this repository and make a folder for your post under `posts/`, named with lowercase words and hyphens, such as `posts/deploy-laravel-with-postgres/`. Copy [`templates/post.md`](templates/post.md) into it as `index.md` and fill in the front matter:

| Field | What it holds |
|---|---|
| `title` | The post's title, as one natural sentence or phrase. |
| `summary` | One or two sentences for the blog's list and for link previews, at most 300 characters. |
| `kind` | One of `guide`, `benchmark`, `explainer`, `story`, `ai-tutorial`, `migration`, `perspective` or `event`. |
| `author.name` | Your name as you'd like it shown. |
| `author.github` | Your GitHub username. |
| `published` | The date you'd like it to go live, as `YYYY-MM-DD`. The reviewer sets the final date when merging. |
| `language` | The language the post is written in, such as `en`, `tw` (Twi), `gaa` (Ga), `ee` (Ewe) or `pcm` (Pidgin). |
| `ai` | How you used AI tools on this post, or `none`. |
| `ties` | Any job, payment or other tie to a company the post mentions, or `none`. |
| `topic` | The number of the topic issue, if there is one. |

Charts, diagrams and screenshots are encouraged, and [GUIDELINES.md](GUIDELINES.md#charts-diagrams-and-screenshots) has tips for making them clear. Put images in the same folder and link them with a relative path, such as `![The build log](./build-log.png)`. Images can be PNG, JPEG, WebP or GIF, up to 1 MB each. Benchmarks keep their scripts and raw results, and any chart's data and the script that drew it, in a `data/` folder beside the post.

Write in Markdown, including GitHub's tables and task lists. Raw HTML isn't rendered, and images from other websites aren't shown, so everything a post needs lives in its folder.

## 3. Open a pull request

Open a pull request from your fork and fill in its checklist, which includes agreeing to the [contributor terms](TERMS.md). Everything in a pull request is public from the moment you open it. An automatic check confirms the front matter, images and folder layout, and tells you exactly what to fix if something is off.

Any member of the Dekka team can review, and every post needs one approval from someone other than its author. A reviewer reads the post, tries the steps or reruns the benchmark where that's practical, and suggests changes in the pull request. Most posts go through a round or two. When it's ready, the reviewer merges it and it appears on [dekka.cloud/blog/community](https://dekka.cloud/blog/community) within a few minutes.

## 4. After it's published

Each published post earns its author Dekka credit, added to the Dekka account you name in the pull request. Reviewers set the amount for each topic, weighing the work it takes, and it's stated on the topic before you claim it. As a guide:

| Kind of post | Typical credit |
|---|---|
| Perspectives and event write-ups | GH₵50 |
| Guides, explainers, build stories and AI tutorials | GH₵100 |
| Benchmarks and migration stories | GH₵200 |

You can share the post anywhere, and you may republish it on your own site once it's live here, with a link back to the original.

If something in your post goes out of date, open a pull request with the fix, or ask a reviewer to add a correction note.
