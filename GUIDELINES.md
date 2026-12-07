# What we publish

## Kinds of posts

- **Guides** walk through deploying, connecting or running something on Dekka, step by step, with commands a reader can copy.
- **Benchmarks** measure something about Dekka, on its own or beside other platforms, and publish the method and the raw data.
- **Explainers** unpack Dekka's [research](https://dekka.cloud/research) for a wider audience, or test and extend it.
- **Build stories** tell what you built on Dekka, why, and what you learned, including the Ghanaian business and regulatory context around it.
- **AI tutorials** build something with AI models through Dekka's AI Gateway, including keeping personal details out of prompts with Veil.
- **Migration stories** cover moving a product to Dekka from another platform, with the steps, the costs, any downtime and what changed.
- **Perspectives** argue a view about cloud, data or AI in Africa. They're marked as the author's opinion.
- **Event write-ups** recap a meetup, talk or workshop, with slides or a recording where there is one.

Posts in Twi, Ga, Ewe, Pidgin and other languages are as welcome as posts in English. Say which language you're writing in when you claim the topic, so we can find a reviewer who reads it.

## Writing well

Write for someone who will follow along at their own laptop, and give them what they need to get from where they start to where you finish. Specific beats grand, so name the version, the command, the error message and the number, and leave out adjectives that a reader can't check. Keep it as short as the subject allows.

## Charts, diagrams and screenshots

Show your work wherever a picture says it faster than prose. A chart of your benchmark results, a diagram of how your services connect, or a screenshot of the step a reader is on often does more than a paragraph, and the best posts tend to have several.

- Export charts and diagrams as PNG or WebP, at twice the size they'll appear so they stay sharp, and keep each file under 1 MB.
- Label axes with their units, say what each colour means on the chart itself, and pick colours that still read for someone who is colour-blind.
- Put the data and the script or notebook that drew each chart in the post's `data/` folder, so a reader can redraw it or check it.
- Give every image alt text that says what it shows and what the reader should take from it, such as "Median page load by network: Accra 0.4 s, Frankfurt 1.2 s".
- Crop screenshots to what matters, and blur anything private, including emails, keys, tokens and account names.

## Using AI tools

You may use AI tools to help draft, edit or translate, as long as the post stays yours.

- Say how you used them in the `ai` field of the front matter, such as "drafted the first outline with a chat assistant, then rewrote it" or "none". The blog shows this at the end of the post.
- Check every fact, command and figure yourself. You answer for everything in the post, whoever or whatever first wrote it.
- Run every benchmark and every guide for real. Results, logs and screenshots must come from your own runs, never from a model.
- Label AI-generated images as such, and never use them to show real people.

## Benchmarks

Naming other platforms is fine when the comparison is fair.

- Compare like with like, meaning plans of similar size and price, the nearest regions each platform offers, and the same code and data on each.
- Record when you ran each test, from where, on what network, and the versions of everything involved.
- Ship your scripts and raw results in the post's `data/` folder so anyone can rerun them, and report medians and spread as well as the best run.
- Stick to what the numbers show, and say what your test can't tell a reader.
- Stay within each service's terms. That means no load tests that could harm a service or its other users, no scraping against a site's terms, and no tests on accounts that aren't yours.

## Rules every post follows

- **Original work.** Send posts that haven't been published elsewhere. You can republish on your own site after it's live here, with a link back.
- **Disclose ties.** If you work for, are paid by, or have a stake in a company the post mentions, say so in the `ties` field. Posts aren't advertisements, and they carry no affiliate or tracking links.
- **No personal data.** Keep real customers' data, phone numbers, Ghana Card numbers, email addresses and other private details out of the text, screenshots and datasets. Use made-up examples instead.
- **Security goes private first.** If you find something that looks like a vulnerability in Dekka or any other service, email security@dekka.cloud and don't publish anything about it until it's fixed and you've agreed timing with the affected party.
- **Rights to what you use.** Only use images, code and datasets you made or have the right to use, and credit your sources.
- **Speak for yourself.** Don't present your post as Dekka's position, and don't describe Dekka features, plans or prices that Dekka hasn't announced.
- **Leave out Dekka's suppliers.** Don't name or guess at the companies whose hardware or data centres Dekka runs on.

## Edits, corrections and removal

Reviewers suggest changes in the pull request, and only the changes you accept are made. Once a post is live, Dekka never rewrites it, though it may add a note marked as its own when a fact changes, or take the post down if it breaks these rules. You can ask for your own post to be taken down at any time by opening an issue or emailing hello@dekka.cloud. The [contributor terms](TERMS.md) set all of this out in full.
