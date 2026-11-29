# Social auto-post runbook

A scheduled Claude task runs this every **Tuesday and Thursday morning (Australia/Sydney)** and posts one
blog post to LinkedIn, Facebook and Instagram, with no human approval (owner's decision, 29 Nov 2026).

## Accounts (Windsor.ai)

| Platform | Windsor connector | Account id |
|---|---|---|
| LinkedIn Page integPRO | `linkedin_organic` | `69360897` |
| Facebook Page Integpro | `facebook_organic` | `620083444519629` |
| Instagram integpro.iso | `instagram` | `17841472500512826` |

## Canva

- Master template "integPRO social MASTER (do not edit)" (vertical 1080x1920, 7 pages): **`DAHcRMPVsUs`**. Official logo (Canva asset `MAHcRCn0g3Y`) at the bottom of every page, inside the Reels safe zone.
  1. Opener headline
  2–6. Five short points (max 6 words each)
  7. White ending slide: "Ticked 3 or more?" / "Comment READY or DM us" (keep exactly as is)
- Approved 29 Nov 2026: navy slides, white final slide, gold READY button with white text. Canva's MP4 export uses its
  default page timing (about 5 s a page). Music: royalty-free Canva audio track added to the master by the owner (29 Nov 2026), checked in a test export; copies inherit it.
- Each run: `read-design` the copy (open a transaction) to get the text element locators on pages 1–6, then replace
  only those texts. Never edit the master itself, and never move or remove the logo.

## Steps for each run

1. **Pick the post.** Read `docs/social/queue.txt` (ignore `#` lines). Run number N = the number of Tuesdays and
   Thursdays from 2026-12-01 (Tue) up to and including today (Australia/Sydney). Use line ((N-1) mod count)+1.
   If today is not a Tuesday or Thursday in Sydney, stop and do nothing.
2. **Duplicate check.** List recent Facebook Page posts if possible (or `list_scheduled_posts`); if the
   blog URL was already posted in the last 7 days, stop and report.
3. **Read the blog post** at `https://www.integpro.com.au/post/<slug>`.
4. **Write the copy** (Australian English):
   - Opener (max 6 words) and 5 points (max 6 words each), taken only from what the post says.
   - Instagram caption: 2 short lines + "Comment READY or DM us 👇" + 5–9 hashtags.
   - Facebook caption: 1 question line, the 5 points as ✅ list, call to action, blog link, 3 hashtags.
   - LinkedIn commentary: 3–5 short lines, the 5 points, blog link, 3–5 hashtags.
5. **Content rules — skip the run and report instead of posting if any fails:**
   - No promise or implication of a certification outcome ("guaranteed", "pass first time", "100%").
   - Every standard named exactly (e.g. ISO 9001, ISO 14001, ISO 45001, ISO 27001, ISO 13485, DISP); don't merge standards into one claim.
   - No client names or identifying details.
   - Nothing that is not in the blog post.
6. **Canva.** `copy-design` the master, edit the copy's page 1–6 text (`find_and_replace_text`), keep page 7,
   set the title to `Social <date> <slug>`, commit. Then export:
   - `mp4` (vertical) → Instagram Reel (`instagram.create_video_post`, share_to_feed true) and Facebook Reel (`facebook_organic.create_reel`).
   - `pdf` → LinkedIn carousel (`linkedin_organic.create_document_post`, title = blog title).
   Export download URLs are public and short-lived: post straight after exporting.
7. **Post** to all three. If one platform fails, still post to the others; never retry more than once.
8. **Report** a summary: post chosen, links/ids for each platform, anything skipped and why.

## Stop / change

- Pause: ask Claude to disable the scheduled task "integPRO social auto-post".
- Change topics: edit `docs/social/queue.txt`.
