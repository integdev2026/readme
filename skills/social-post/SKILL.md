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

### Getting the image to each platform (checked 2026-11-29)

| Platform | How the image gets there | File limits |
|---|---|---|
| LinkedIn | `upload_image` via `upload_files` (local file, no URL needed), then `create_image_post` with `image_urn` and `commentary` | JPEG, PNG or GIF |
| Facebook | `upload_photo` via `upload_files`, then `create_photo_post` with `photo_id` and `caption` | JPEG, PNG or GIF, **≤ 4 MB** |
| Instagram | **No upload action.** `create_image_post` needs `image_url`, a **public https link to the file itself** | **JPEG only, ≤ 8 MB**, aspect ratio between 4:5 and 1.91:1 |

**Simplest path, tested 2026-11-29:** commit the final 1080×1350 JPEG to the public repo
`integdev2026/readme` under `social-posts/<yyyy-mm>-<slug>.jpg`, push it, and use
`https://raw.githubusercontent.com/integdev2026/readme/<branch>/social-posts/<file>`
as the `image_url` for **all three** platforms. No upload actions are needed. Check the link returns
`200 image/jpeg` first. Only public promotional images go there, never anything confidential.

Fallbacks: a Canva JPG export URL, or `UploadImageToWixSite` to the "Headless integPRO" site's media
library (never deploy or release the website).

Before posting, test the link: it must open the image without a sign-in. If no public link can be made, publish to LinkedIn and Facebook, then give the sender the Instagram image and caption to post by hand in the app.

Other details:
- Save all images as JPEG, compressed to under 4 MB.
- Set `alt_text` on Instagram, a short description of the photo.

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

   House standard: **1080×1350 (4:5 portrait) for all three platforms**, using the same image everywhere.
   If the source is a wide banner, rearrange its blocks to stack vertically rather than shrinking it, so the
   text stays readable on a phone.

   **Every image must carry the integPRO brand band:** the integPRO logo at bottom left and
   "Call us 1300 60 50 22" at bottom right, on a white strip with a gold top line. Run the bundled script
   on the sender's photo; it fits the image to 1080×1350 and adds the band:

   ```bash
   python3 scripts/brand.py <input> <output.jpg>              # keeps the whole image (pads with brand cream)
   python3 scripts/brand.py <input> <output.jpg> --fit crop   # fills the frame (best for photos)
   ```

   For a wide banner, stack its blocks vertically first, then run the script with the default `pad`.
   The logo is in `assets/logo.png`. The phone number is the Australia-wide line from the website; if it
   ever changes, edit `PHONE` in `scripts/brand.py`. Don't cover a face or the photo's main subject with the
   band. If it would, use `pad` instead of `crop`. Put the logo and phone number only in the band; don't add
   them anywhere else on the image.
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
