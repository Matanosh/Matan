# Open items

Sorted by who has to act next. Each item keeps the date it was opened; "Checked 2026-12-12" lines record what the repository showed on that day.

## Waiting on the owner

| Opened | Item | What is needed | Checked 2026-12-12 |
|---|---|---|---|
| 2026-11-15 | Contact and VIP club forms don't reach the inbox directly | One "Activate Form" click in the FormSubmit email that arrived at office@msgp.co.il. Until then forms fall back to a prepared email (commit 3817715). | Can't be seen from the repository. |
| 2026-11-14 | Privacy page has no data controller | Legal entity name and company number. | Still a placeholder in `privacy.html`. |
| 2026-11-14 | Accessibility page has no coordinator | Coordinator's name, if the company appoints one. | Still a placeholder in `accessibility.html`. |
| 2026-11-14 | Bay Residence status | Confirm the right status: the site says "occupied" (אוכלס), its film says "New Release". | Site still says "occupied". |
| 2026-11-15 | Hero images not sharp enough | Larger original renders for SORA, VOXA and Bay (commit cac2ef9). | Not supplied yet. |
| 2026-11-14 | 12 project films have only partial text descriptions | The video files, so full descriptions can be written (commit a1eb2c9). | Not supplied yet. |
| 2026-11-24 | NEO reel (Beit Shemesh) | Remaining floor plans (only Type D on hand). The Drive folder "NEO בית שמש" was not visible to Claude. See [marketing-films](marketing-films.md). | Not checked. |
| 2026-11-23 | Project tabs use typed names in round colored badges (no official logos in the repo) | Each project's real logo, to swap into the badge (`index.html`, `en`, `fr`; `.project__badge` in `site.css`). | Not supplied yet. |
| (found 2026-12-12) | Country cards for Portugal, Romania and Georgia have no photo | A photo for each country. The places are already marked in `index.html`. | Empty placeholders. |

## Waiting on a third party

| Opened | Item | What is needed | Checked 2026-12-12 |
|---|---|---|---|
| 2026-11-15 | global.msgp.co.il not verified on Render | Whoever manages the msgp.co.il DNS adds a CNAME `global` → `ms-group-global.onrender.com`. See [hosting-and-domain](hosting-and-domain.md). | Not checked: this environment can't reach Render. |

## Claude can do without the owner

| Opened | Item | Next step |
|---|---|---|
| 2026-11-16 | Country guides (research recommendation #1) | A subagent stopped on the weekly usage limit before writing any file. Restart when the owner asks. |

Related: [owner-preferences](owner-preferences.md), [site-conventions](site-conventions.md).
