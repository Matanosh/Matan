# Instagram, 60 days (15.12.2026 to 9.2.2027)

Plan: `../instagram-calendar-60d.md`. Approval page (owner approves each post): https://claude.ai/artifact/SfffrvKL9CLH1cPdVnarGK, database collection `approvals`, one doc per post (`post-01` … `post-25`, `{status: approved|changes, note, at}`).

- `posts/`: full-quality files for upload. Reels are cut from the approved NEO films (branch `origin/ccr-a71ecdfa-cwz8qk`, `marketing/neo-reel/`, `marketing/neo-bat-yam-reel/`), each ending on the film's phone end card; cuts sit on narration pauses. Images are 1080x1350.
- `make-slides.js`: renders the image and carousel posts. Run with `ASSETS=<folder holding neo-reel, neo-bat-yam-reel, brand>`.
- Nothing is scheduled in Metricool until the owner approves that post on the page.
