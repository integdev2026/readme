---
name: social-post
description: Turn a photo plus a short note from any integPRO staff member into finished, platform-fitted posts for LinkedIn, Facebook and Instagram, show one preview, and publish on the sender's "yes". Trigger whenever someone sends a photo with words like "post this", "put this on socials", "share this", or just a photo and a one-line description, even with no other instructions. The sender needs no AI, design or marketing knowledge.
---

# Social post: photo in, three posts out

The sender is not a marketer. They send a **photo** and a **short note** (who, what, where). Do everything
else for them. Ask them only for what is missing, and do not ask them to make design or wording choices.

## Accounts (Windsor.ai connector)

| Platform | Connector slug | Account id | Action |
|---|---|---|---|
| LinkedIn | `linkedin_organic` | `69360897` (integPRO Company Page) | `create_image_post` (`upload_image` first if needed) |
| Facebook | `facebook_organic` | `620083444519629` (Integpro) | `create_photo_post` |
| Instagram | `instagram` | `17841472500512826` (integpro.iso) | `create_image_post` |

Before each execute call, check the exact parameter schema with `list_actions`. Use `upload_files` when an action takes a file.

## Steps

1. **Intake.** You need the photo and one sentence of context. If the photo is missing, ask for it. If the note
   is vague, ask **one** plain question (for example, "What's happening in this photo?"). Otherwise carry on.
2. **Safety check on the photo.** Stop and ask the sender if the photo shows any of these:
   - a client's name, logo, documents or screens that weren't cleared for posting
   - certificates or audit results
   - faces of people outside integPRO
   - anything confidential

   Never name a client unless the sender says the client approved it.
3. **Fit the image** for each platform. Don't distort or stretch it: crop to the subject, or pad with a brand
   colour. Use Canva (`resize-for-social-media` skill or the Canva tools) or local image tools.

   | Platform | Size |
   |---|---|
   | LinkedIn | 1200×1200 (square) or 1200×627 |
   | Facebook | 1080×1080 or 1200×630 |
   | Instagram | 1080×1350 (4:5 portrait), or 1080×1080 |
4. **Write the captions** in Australian English, in a professional, warm and plain voice. If the
   `integpro-marketing` skill is available, follow its brand voice.

   | Platform | Caption style |
   |---|---|
   | LinkedIn | 80–150 words, first line is a hook, one insight or takeaway, 3–5 hashtags (e.g. #ISO9001 #IntegratedManagementSystems #integPRO), link to integpro.com.au where relevant |
   | Facebook | 40–80 words, friendly and community-focused, 1–3 hashtags |
   | Instagram | first 125 characters must carry the message, short lines, emojis sparingly, 8–15 relevant hashtags at the end, "link in bio" instead of URLs |

   Rules:
   - Never claim or imply that a client is certified, compliant or has passed an audit unless the sender
     states it and confirms the client approved it.
   - Quote standards correctly: ISO 9001:2015, ISO 14001:2015, ISO 45001:2018, ISO/IEC 27001:2022,
     ISO 13485:2016. If unsure of the current edition, leave the year off.
5. **One preview.** Show the sender, in a single message:
   - the three images
   - the three captions, as a table: Platform | Caption
   - the question: "Reply **yes** to publish all three, or tell me what to change."
6. **Publish only after an explicit "yes"** from the sender. Post to all three platforms, then reply with the
   post links (or ids) for each one. If one platform fails, say which one and why, publish the others
   anyway, and offer to retry the failed one.
7. Never delete, edit or re-post existing content unless the sender explicitly asks.
