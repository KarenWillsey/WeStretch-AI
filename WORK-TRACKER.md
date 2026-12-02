# Work Tracker

What is truly outstanding, by project. One line per decision or blocker. Detail lives in the project folder, not here. Cleaned up 2026-11-19: the old 157 KB version is word for word in `Archive/Work Tracker 2026-11-19 Full History.md`. Items below came from that file and were not re-verified, except where marked.

## Rules

1. New open item = one line here, same session, with the project path and date. Resolved = delete the line.
2. Only decisions, blockers and reviews waiting on a person. No run logs, no "done" entries, no build narration. That belongs in the project's `Memory.md`.
3. Max about 8 lines per project. If a project needs more, point to its own to-do file.
4. Never add items from `Ideas/`.
5. Start of any session: check this file, every role's `Review ToDo/`, and that the daily brief and Apple Opportunity Radar ran (`state/last-run.log` in each project).

## 28-Day Reset Challenge (CMO)

The challenge was set to start 2026-10-26. If it has run, most of this is pre-launch and can be closed.

- [ ] Karen: did it run? If yes, tell me and I close the pre-launch lines below.
- [ ] Review the 33 files in `Team/CMO/Review ToDo/` (static ads, pose-fix v3/v4, radiant square ads, video Ad 2). Approve the car-exit image for the catalogue. (flagged 2026-10-05 to 10-14)
- [ ] Email funnel: choose which redline lines ship; decide whether lapsed-Pro gets a forked Email 1; supply price, billing and refund terms, which no email states. (`Team/CMO/In Progress/28 Day Challenge/Email Funnels/`, 2026-09-22)
- [ ] Video Ad 1 says "chances to win prizes"; confirm contest rules with the ads expert. (`Reset Challenge Video Ads`, 2026-10-07)
- [ ] Landing page `/28-day-reset/` approval, plus the confirmation-page copy and a campaign Stripe link. (`Team/CMO/Ready/website-repo`, 2026-09-23)
- [ ] Meta launch inputs: budget, CPA target, conversion event, audience. Also shortlist the 25 Meta concepts and decide site vs App Store as destination. (`Team/CMO/Review ToDo/Meta Ads/`, 2026-09-17)

## Website (CMO, `Team/CMO/Ready/website-repo`)

- [ ] Trial-ending reminder email is promised on five pages and nobody has confirmed it exists. Confirm, or remove the line. (2026-09-07)
- [ ] Rotate the Meta Conversions API token (shared in chat) and give it a secure home. (2026-08-21)
- [ ] Go-live: DNS cutover window, remove the dev-site noindex, and find the one live URL that is noindexed. (2026-08-21, 2026-09-08)
- [ ] Name the real cancellation path on `/free-trial/`. (2026-09-07)
- [ ] Add names to the 15 unattributed quotes on `/review/` (do not invent any). Replace placeholder images. (2026-09-07)
- [ ] Decide on the `/mock-up/` homepage copy: adopt, headline only, or drop. Then sweep the word "joint" out of headlines and alt text. (2026-09-05, 2026-09-10)

## App Store (CMO, `Apple Opportunity Radar/Output/`)

- [ ] Premium vs Pro: the store sells "Premium", the app calls the paid tier "Pro", and a stray "Pro Quarterly" exists. Decide the name. (2026-09-07)
- [ ] Someone with App Store Connect Account Holder access: verify Small Business Program (15% vs 30%), confirm the EU agreement was accepted (deadline was 2026-10-01), and declare the blank Accessibility Nutrition Labels. (2026-09-05, 2026-09-09)
- [ ] Live description has four compliance flags (fall-outcome claim, "change your life", "as your body is ready", "7 days risk free"). Decide the rewrite. (2026-09-06)
- [ ] 7-Day Mobility Challenge event: pick a start date, then nominate for featuring. The nomination window for 2027-01-04 opened 2026-10-06. (2026-09-10)
- [ ] 12-month commitment plan: check non-US share of revenue, then park it or pilot UK + Canada. UK/German prices are about 40% below US; confirm intentional. (2026-09-11)
- [ ] The radar backlog has been empty since 2026-09-11 and it runs a no-op every night. Seed it (accessibility labels and `PurchaseIntent` are ready candidates) or pause the schedule. Its log also needs a lock cleared. (2026-11-18)
- [ ] Checklists written but not handed to anyone with App Store Connect or the iOS project: subscription offers, rating prompts, SDK and privacy audit, Custom Product Pages, screenshot A/B test, French and Spanish localisation. Assign an owner or drop. (Output folder, 2026-08 to 09)

## App prototype and Unity handoff (CXO, `Team/CXO/In Progress/Westretch-UX`)

- [ ] Copy owed by Karen: review the merged story-arc copy (8 open questions in `Copy Drafts/story-arc-copy-review.md`, includes the Codex draft), then the 549 empty chapter slots. (2026-09-08, 2026-09-15)
- [ ] Walk the flow map and confirm the board layout and where S52 belongs. (2026-09-13)
- [ ] Small decisions waiting: first routine gets no coin; Guest never sees S52; S28 login does not resume the drip; `routine_length_minutes` default of 5. (2026-09-10 to 09-12)
- [ ] Jacque's list in `Jacques-TODO.md`: Unity variable names, config reconciliation (`DefaultRemoteConfig.v2.json` disagrees with the prototype), purchase entitlement, required-update rule.
- [ ] Missing art: sign-in prompt and paywall designs (S28, S29), brain-exercise loop, guided-routine UI, badge animation. Re-cut 9:16 artwork that crops in the 390 x 844 frame. (2026-09-08, 2026-09-12)
- [ ] Deploys are on hold unless Karen approves each one; the live prototype is an old build. (2026-09-08)
- [ ] Routine Screen Redesign: pick from Round 07 images, test on real phones, confirm Unity speed, hold and progress behaviour. (`Team/CXO/In Progress/Routine Screen Redesign`, 2026-09-12 to 09-30)

## Brand and proof (CMO, `Brand System`)

- [ ] Competitor profiles: only Bend is named. Run `competitor-profiling`. (2026-09-09)
- [ ] No user counts, outcomes or testimonials exist anywhere, so copy cannot cite proof. Karen to supply. (2026-09-09)
- [ ] No growth or funnel targets recorded in `Team/CGO/` or `Team/CRO/`. (2026-09-09)
- [ ] Claude Design project not created, so `/design-sync` is blocked until Karen approves the components. (2026-09-09)
- [ ] Review the free-trial voice test (keep, tweak or revert marks). (2026-09-10)

## Daily systems (CEO, `Set Up Daily Housekeeping`)

Daily brief ran this morning (2026-12-02). Improvements still open:

- [ ] Karen: run `claude auth login` (or `claude setup-token`) before Dec 4, or the 5am brief stops. (2026-12-02)
- [ ] The Dec 1 run exited at 05:07 while still waiting on email triage, so no brief was sent. Find out why the CLI quit with a subagent still running. (2026-12-02)
- [ ] Work queue lacks real message ids for many items; Asana overdue work is not flagged at source; the Inbox read caps at 50; days with no run are not alerted (set the task to wake the PC). (2026-09-11 to 09-16)
- [ ] Decide whether to pay for a natural audio voice after a week of use. (2026-09-12)
- [ ] Image generation: an old note says no image tool was connected. Actor images were made in October, so likely resolved. Confirm and close. (2026-09-10)

## CEO Data Studio Dashboard (CEO, `Team/CEO/In Progress/CEO Data Studio Dashboard`)

- [ ] Data Studio cannot connect to the MySQL database (error 5df47415). Recommended fix: programmer switches to the Cloud SQL connector (no firewall opening), see `HANDOVER.md`. Ask him if the DB is Cloud SQL. (2026-11-24)
- [ ] Need table and column names for Campaign_Tbl, CM__Map_Tbl, Entry_Tbl, and confirmation that all 8 Apple numbers exist as daily rows. (2026-11-23)

## Personal and other

- [ ] Yard Design: pick one of three parcel concepts. (`Team/CEO/_Personal/In Progress/Yard Design/`)
- [ ] Lazy Millionaire Suggestions: confirm the four quiz result types, fill the prompt placeholders, run prompts 1 to 5, read cards 6 to 14. (`Team/CMO/Ready/Lazy Millionaire Suggestions`, 2026-11-19)
