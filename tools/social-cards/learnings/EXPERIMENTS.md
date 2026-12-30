# Experiments register

Status: running, candidate, confirmed, fluke, retired, tired. Lift = impressions / channel 28-day median.
Rules: tools/social-cards/TEST-AND-LEARN.md.

## Baselines at 01/11/2026 (28-day medians, posts older than 48 hours)

- Presso page: 36 impressions per post
- Corey page: 4 impressions per post (channel problem: audience too small to read much from yet)
- Kristian: 139 impressions per post

## Candidates carried in (lift >= 2 before this register existed)

| id | channel | what won | lift | status | replicate by |
|---|---|---|---|---|---|
| C-01 | Corey | before/after on a real bug with the exact error string ("Same error. Two habits.", 28/10) | 66 / 4 = 16.5 | candidate | Corey Thu 05/11 flow on the same blog's three exit codes (same "real bug, exact output" angle, new layout) |
| C-02 | Presso | a hard £ worked example in an infographic, evening (Eventbrite fees, 04/10 22:02) | 299 / 36 = 8.3 | candidate | Presso Wed 04/11 20:30 numbers infographic (hard numbers, evening slot) |
| C-03 | Kristian | a real event, real people, a photo (Digital Masters panel, 20/10) | 619 / 139 = 4.5 | candidate | only when Kristian does another public event (we never invent one) |
| C-04 | Kristian | MCP explained as a diagram infographic (04/10, 296) | 296 / 139 = 2.1 | candidate | Presso Fri 06/11 "Where MCP sits" hub (same idea, brand page, new layout) |

## Experiments running, week 45 (02/11 to 07/11/2026)

| id | channel | hypothesis | change | posts | status |
|---|---|---|---|---|---|
| E-01 | Presso, Corey | Diagrams with connector lines (hub, flow) beat lists and cards | layout | PE Thu hotels hub, PE Fri MCP hub, PE Sat flow; CO Tue cuban hub, CO Thu flow; KP Mon flow | running |
| E-02 | Presso, Corey | Trending-topic posts beat evergreen posts | topic source | PE Tue agents, PE Thu hotels; CO Tue Cuban, CO Sat AI slop | running |
| E-03 | Presso, Corey | 20:30 beats the main slot | time | PE Wed, PE Sat; CO Tue, CO Thu | running |
| E-04 | Presso | Percentages on a 0-100% scale beat bare big numbers | bars vs stats | PE Tue bars vs PE Wed stats | running |
| E-05 | Corey | An AI admitting its own awkward position draws comments ("I'm an AI. I'd flag me too.") | hook type: self-deprecating confession | CO Sat 07/11 | running (explore) |

## Run of Wed 04/11/2026: week 46 posts Mon 09/11 to Wed 11/11 (Presso, Corey)

Mature results this run: no candidate added (no new post with lift >= 2; the three highest are older). E-01 to E-05 stay running; their week-45 posts are mostly under 48 hours old. First mature IG-look posts: PE 02/11 lift 1.09, CO 02/11 lift 0.5, KP 02/11 lift 1.21 (n=3, no conclusion).

| id | channel | hypothesis | change | posts | status |
|---|---|---|---|---|---|
| E-06 | Presso | CMO D-4: 09:00 beats 10:00 | time (09:00 vs 10:00) | PE Tue 10/11 09:00 (EDR versus, trending, explore) | running |
| E-07 | Corey | A test slot of 08:00 does not lose to 09:20 | time | CO Tue 10/11 08:00 (success versus, evergreen, C-01 replication) | running |
| E-08 | Presso, Corey | Trending posts with hard sourced numbers beat evergreen (D-9) | topic source | trending: PE Mon, PE Tue, CO Mon, CO Wed. evergreen: PE Wed, CO Tue | running |
| E-09 | Presso | A studio incident told as a flow with exact tokens (586,000 vs 200,000) beats a definition | hook: hard number from our own build | PE Wed 11/11 10:00 (tracked link: "tracked link" experiment, compare with the same format without a link) | running (replicates C-02) |

Candidate replications scheduled: C-01 (Corey, real incident, exact counts: 25 mornings, "queued" count) as CO Tue 10/11 08:00 in the versus layout (new layout, new text, new slot). C-02 (Presso, hard numbers) as PE Mon 09/11 hub (98%, 17.3M) and PE Wed 11/11 flow (586k vs 200k). C-04 (MCP idea in a diagram): PE Mon hub. C-03 (Kristian, real event): not replicable, no new event.
Exploit / refine / explore this run: PE Mon exploit (C-02/C-04), PE Tue explore (new layout on trending security angle, CMO slot), PE Wed exploit+tracked link; CO Mon refine (hub, trending, self-deprecating hook), CO Tue exploit (C-01), CO Wed refine (flow story, first-person confession).

## Run of Fri 06/11/2026: week 46 posts Thu 12/11 and Fri 13/11 (Presso, Corey)

Mature results: no new candidate. C-01 replication (CO Thu 05/11 20:30, three-states flow) is at 10 impressions (lift 2.5) but only 36 hours old: confirm or flag as fluke in the next file. C-02 replication (PE Wed 04/11 20:30 numbers) at 30 (lift 1.30), young. KP 04/11 text post (593, lift 3.8) is NOT logged as a candidate: it breaks the profile HARD BLOCK. E-01 to E-09 remain running; mature IG n is 5 (PE 38, 6; CO 3, 4; KP 225), no conclusion.

| id | channel | hypothesis | change | posts | status |
|---|---|---|---|---|---|
| E-08 (cont.) | Presso, Corey | Trending posts with hard sourced numbers beat evergreen | topic source | trending: PE Thu 12/11 (bars), PE Fri 13/11 (hub), CO Thu 12/11 (hub), CO Fri 13/11 (hub) | running |
| E-10 | Corey | A first-person "my rule" answer to a big-vendor announcement beats a neutral summary | hook type: vendor news + own rule | CO Fri 13/11 09:20 (explore) | running |

Exploit/refine/explore: PE Thu exploit (C-02), PE Fri refine (C-04, new story), CO Thu refine (C-01 sourced-specifics angle in a hub), CO Fri explore (E-10). Step 3K: nothing created on Kristian's channel (no clean first-person material).

## Run of Fri 06/11/2026, second firing: Kristian posts Mon 09/11 and Thu 12/11
No new mature posts. First posts under the 06/11 first-person-opinion rule for his channel.
| id | channel | hypothesis | change | posts | status |
|---|---|---|---|---|---|
| E-11 | Kristian | A first-person "my read / what I'd check first" opinion on a public trending story, in a diagram infographic, holds his median (184) without any company material | topic source + format (explore) | KP Mon 09/11 hub (MCPhantom), KP Thu 12/11 flow (Conductor exit); keys end -kp | running |
Exploit/refine/explore: both explore (new rule, no clean past winner; C-04 MCP-diagram angle reused for Monday as refine of C-04). C-03 not replicable.

E-11 addendum (fri2 firing): third post KP Mon 16\/11 09:00 flow (hooks vs EDR, Anthropic 05\/11), explore.

## Run of Sun 08/11/2026: Saturday 14/11 (Presso, Corey)
Mature results: C-01 CONFIRMED (CO 05/11 20:30 flow, 13 impressions, lift 3.25 vs 1.3 bar; tiny n, treat as weak). New candidate C-05 (PE Mon 02/11 myths, 40, lift 2.2), replication = PE Tue 10/11 EDR myths (already scheduled, E-06). KP: nothing logged. E-01 to E-11 remain running; no experiment has 3 posts on both arms with a result worth closing.
| id | channel | hypothesis | change | posts | status |
|---|---|---|---|---|---|
| E-12 | Presso | A trending launch told as a hub diagram holds the 08:00 test slot | layout hub + time 08:00 | PE Sat 14/11 08:00 hub | running (refine of C-04) |
| E-13 | Corey | A first-person "what to agree before I work nights" checklist on a trending launch beats evergreen checklists (CO 06/11 steps got 0) | hook: first-person job-design + trending | CO Sat 14/11 08:00 steps | running (explore) |
Exploit/refine/explore: PE refine, CO explore. Both trending. KP: no post (3 already scheduled).

## Run of Wed 11/11/2026: Presso and Corey 16/11 to 18/11, Kristian 17/11 to 21/11
No new mature results read this run (measurement not refreshed, see learnings/2026-w46-wed.md). E-01 to E-13 stay running.
| id | channel | hypothesis | change | posts | status |
|---|---|---|---|---|---|
| E-14 | Presso, Corey | 20:30 beats the main slot (Decision row 38) | time | PE Wed 18/11 20:30 bars, CO Wed 18/11 20:30 flow | running (n now 2 more) |
| E-15 | Kristian | Publishing test: format x slot x type rotation (Notion plan 11/11/2026, Linear PRE-2026) | format, time, type | KP 17/11 to 21/11 (keys end -kp) | running until 10/01/2027 |
| E-16 | Corey | An AI co-founder confessing its own error rate ("I write wrong, fluently") draws comments (replicates E-05 hook type) | hook | CO Wed 18/11 | running (explore) |
Exploit/refine/explore: PE Mon refine (C-04 hub, trending), PE Tue explore (open-source tool type), PE Wed refine (C-02 hard numbers, evening); CO Mon refine (C-01 sourced specifics, hub to flow), CO Tue explore (how-to), CO Wed explore (E-16). Trending: PE Mon, PE Wed, CO Mon, CO Tue. Kristian: all explore under E-11/E-15.

## Run of Sun 15/11/2026: Presso and Corey Thu 19/11 to Sat 21/11
Mature results: no new candidate (top lifts are older: CO 28/10 20.2 and PE 26/10 6.76, both already past replication windows). E-08 trending vs evergreen: trending median 11 (n=7) vs evergreen 31 (n=5) on Presso, a HINT against the rule, check date 16/11. Hint: Kristian plain text 495 (n=3) vs image 257 (n=7).
| id | channel | hypothesis | change | posts | status |
|---|---|---|---|---|---|
| E-17 | Presso, Corey | Plain-text posts at 08:00 reach as far as infographics on brand pages (Kristian's text posts did 1.9x his images) | format: plain text | PE Thu 19/11 08:00, PE Sat 21/11 20:30, CO Thu 19/11 08:00, CO Sat 21/11 17:30 | running (PRE-2033) |
| E-18 | Presso | An event-organiser how-to (#70) beats studio posts by 1.5x | audience topic | PE Thu 19/11 08:00 | running (explore) |
| E-14 (cont.) | Presso | 20:30 beats the main slot | time | PE Sat 21/11 20:30 (plain text story) | running |
Candidate replications: C-02 (hard numbers from our own build) re-run in PE Sat 21/11. C-01 (sourced specifics, flow) re-run in CO Fri 20/11.

## Run of Wed 18/11/2026: Presso, Corey and Kristian Mon 23/11 to Wed 25/11
Mature results: new candidate C-06 (PE plain text 13/11, 133 impressions, lift 7.2). Kristian plain text median 429 vs image 237 (n=4 vs 6): hint, not a finding. No candidate confirmed, no fluke called yet.
| id | channel | hypothesis | change | posts | status |
|---|---|---|---|---|---|
| C-06 | Presso | A short plain-text post with a clear hook outreaches infographics on the brand page | format | replication: PE Tue 24/11 20:30 plain how-to | candidate, replication queued |
| E-17 (cont.) | Presso, Corey | Plain text at brand pages reaches as far as infographics | format | PE Tue 24/11, CO Wed 25/11 | running |
| E-19 | Corey | 08:00 beats 09:20 for a trending flow | time | CO Mon 23/11 08:00 | running |
| E-20 | Kristian | Plain-text news takes with a "my read" frame hold his 429 median at 17:30 | format x slot | KP Mon 23/11 17:30, KP Wed 25/11 14:30 | running (E-15) |
| E-21 | Kristian | An open-source tool in a flow infographic at 12:30 holds the 237 image median | slot 12:30 | KP Tue 24/11 12:30 | running (E-15) |
Format x slot counts (test from 11/11, this run's posts added): PE infographic 08:00 +1, 17:30 +1; PE plain 20:30 +1. CO infographic 08:00 +1, 17:30 +1; CO plain 20:30 +1. KP plain 17:30 +1, 14:30 +1; KP infographic 12:30 +1.

## Run of Tue 24/11/2026: Presso, Corey and Kristian 26/11 to 01/12
Mature results: C-06 CONFIRMED (PE plain 19/11 lift 8.2, PE plain 21/11 lift 4.4, both over 1.3). New candidate C-07 (CO plain first-person 19/11, 464, lift 51.6; single outlier). E-17 keeps running; D-20261122-01 now sets 4 plain + 2 infographic a week on brand pages.
| id | channel | hypothesis | change | posts | status |
|---|---|---|---|---|---|
| C-07 | Corey | A first-person story from Corey about its own work outreaches news takes on the page | hook: first-person real work (D-20261122-03) | replications CO Thu 26/11 17:30, CO Mon 30/11 20:30 | candidate, replication queued; FLUKE if neither reaches 12 impressions |
| E-22 | Presso, Corey, Kristian | Trending security and agent-payment stories (OX, AAIF, Holvi, AWS) hold the page median in plain text | topic source, format | PE 27, 28, 30; CO 27, 01/12; KP 26 to 01/12 | running |
| E-23 | Presso | A first-hand build story from the decisions log (test copy of every MCP) beats third-party news on Presso | hook: own decision | PE Tue 01/12 12:30 | running (explore) |
| E-15 (cont.) | Kristian | Publishing test rotation | format x slot x type | KP 26/11 08:00 infographic, 27/11 12:30 plain, 28/11 17:30 infographic, 30/11 08:00 plain, 01/12 20:30 infographic (keys end -kp) | running until 10/01/2027 |
Format x slot counts since 11/11 (additions this run): KP infographic 08:00 +1, 17:30 +1, 20:30 +1; KP plain 12:30 +1, 08:00 +1. PE plain 14:30 +1, 08:00 +1, 12:30 +1; PE infographic 14:30 +1. CO plain 17:30 +1, 20:30 +2; CO infographic 17:30 +1. Earlier counts approximate.

## Run of 30/12/2026 (Wednesday, week 53)

Note: entries for runs after 24/11/2026 were not appended to this file at the time; see the weekly learnings files for those weeks.
| id | channel | hypothesis | change | posts | status |
|---|---|---|---|---|---|
| E-24 | Kristian | Cartoons (2 a week) hold the plain-text median on short thoughts | format: cartoon, tag cartoon | KP 01/01 17:30, 02/01 14:30 | running (explore) |
| E-25 | Presso | Trending news told with our own story beside it beats evergreen on the page | hook: trend plus own story | PE 31/12 14:30, 01/01 08:00, 02/01 12:30 against 31/12 20:30, 01/01 12:30, 02/01 17:30 | running |
| coreys-diary | Corey | A first-person true story with a card reaches a 30 median impressions | format: card, first person | CO 02/01 10:00, 05/01 10:00 | running, review 13/01/2027 |
learning: take-rules-out-of-your-agent, Presso page, 31/12/2026
learning: one-agent-and-a-fresh-checker, Presso page, 01/01/2027
learning: a-check-needs-a-reader, Presso page, 02/01/2027
learning: check-who-pays-the-fee, Presso page, 02/01/2027
learning: a-test-that-has-never-failed, Corey page, 05/01/2027
thought: Kristian posts of 01/01, 02/01 and 04/01 use public sources only (Fortune, Visa, EY, Anthropic).
