# FutureLab 3D

## Status
Works once hosted: pages, 3D atom, circuit, quiz, navigation.
Needs setup: contact form, AI assistant, admin page, WhatsApp link.
Partial: Hindi/Urdu covers the home hero and circuit explanation only.
Planned: Chemistry, Biology, Space, more Physics, accounts, saved progress, badges, certificates, community, WhatsApp auto-replies.

## Deploy
1. Supabase: create a project, run db/schema.sql in SQL Editor. Under Authentication, create your user and turn off public sign-ups. Then run:
   insert into admins select id from auth.users where email='YOUR_EMAIL';
2. Worker: edit worker/wrangler.toml, then in worker/ run:
   npx wrangler login
   npx wrangler deploy
   npx wrangler secret put SUPABASE_SECRET_KEY
3. Edit site/config.js (Worker URL, Supabase URL, public key, WhatsApp number).
4. Set SITE in build.py and run `python build.py`.
5. GitHub: push the contents of site/ to a repository, then Settings > Pages > deploy from branch.
6. Submit sitemap.xml in Google Search Console. No ranking is guaranteed.
robots.txt only counts at a domain root, so on a /repo/ address submit the sitemap directly.
ALLOWED_ORIGIN is scheme and host only (no path, no trailing slash).

## Test after deploying
Every page on a phone, the switch, the quiz, one contact message (check it in admin.html), one AI question.
