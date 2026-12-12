# Hosting and domain

- 2026-11-14: Site deployed as a Render static site `ms-group-global` (service srv-dbse0nui0phs73cs4s6g, workspace tea-dbids3g8v5cc738kjqjg) from Matanosh/Matan branch ccr-c38204d4-t5wcpg, URL https://ms-group-global.onrender.com.
- 2026-11-14: Auto-deploy did not fire reliably on pushes; from then on each push was followed by a manual deploy trigger.
- 2026-11-14: render.yaml added and adopted by a Render Blueprint; it lists the domain global.msgp.co.il (commit 08b8892).
- 2026-11-15: Render reported "We weren't able to verify global.msgp.co.il" — DNS record not yet added.
- The sandbox cannot reach onrender.com directly (proxy 403); the owner declined adding it to the allowlist on 2026-11-14.
- 2026-12-12: Deploy branch moved from ccr-c38204d4-t5wcpg to `main` (render.yaml and the Render Blueprint `exs-dbsf7qmi0phs73cv8mr0`). First deploy from `main` (commit 4fa9c74) went live at 12:37 UTC; site files identical to the previous live deploy f3f4c4f. The old branch was kept as a fallback. The GitHub default branch could not be changed from the Claude environment (settings writes blocked) and is still the old branch.
- 2026-12-12: The owner switched the GitHub default branch to `main`.

Related: [open-items](open-items.md).
- 2026-11-25: Open Graph, Twitter card and canonical tags on all 12 pages now point at https://global.msgp.co.il (set once in tools/social_meta.py). Share previews only show the image once that domain is live.
