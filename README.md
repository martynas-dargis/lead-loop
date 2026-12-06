# lead-loop

A small loop that reads posts from community groups and picks out people who want to hire someone to build a website, shop or automation. It drafts a reply for each hit, and a person approves it before anything is posted.

This is a cleaned-up version of a loop I run every 5 minutes over 38 Facebook groups for my web studio in Klaipėda. The browser part that collects the posts stays private, so here the posts come in as JSON lines.

## How it decides

Two nets look at every post.

1. Regular expressions in `rules.py`: someone asks for help (`NEED`), about something I build (`TOPIC`), and they aren't selling their own services (`OFFER`). `SKIP` holds requests I never take.
2. A cheap model makes one yes or no call per post. Any OpenAI-compatible endpoint works. The one I use costs about $0.00002 per post. If the call fails, the regex net decides alone and the loop keeps going.

A post is a hit if either net says yes. The regex alone missed people who wrote in other languages or phrased the request loosely, and the model alone sometimes took an agency ad for a request.

## How I know it's wrong

Every post goes into `data/posts.jsonl` with both verdicts, hit or not. `python lead_loop.py review` lists yesterday's posts where the two nets disagreed, and I read that list once a day.

When a hit turns out to be junk (another studio advertising, someone looking for help cheating on an online exam), the post goes into `tests/test_rules.py` first and the rule changes after. The tests are the list of mistakes the loop has already made.

## Run it

```
python lead_loop.py scan examples/posts.jsonl
python lead_loop.py approve L1
python lead_loop.py review
python -m unittest discover tests
```

Optional, for the second net:

```
export LLM_URL=https://.../v1/chat/completions LLM_KEY=... LLM_MODEL=...
```

No dependencies outside the Python standard library.

## What stays with a person

The loop never posts or sends anything. `approve` prints the link and the draft, and posting happens in a separate step that I trigger by hand. In my setup the draft arrives on my phone and I reply with the lead number to publish it.
