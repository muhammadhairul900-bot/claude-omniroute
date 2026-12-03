# Claude skills manifest

All skills live in this repo under `.claude/skills/` (58 folders). Claude Code loads them automatically in any session opened on this project, locally or in the cloud. Nothing needs to be installed.

Each source was scanned before install for hidden Unicode, prompt-injection phrases, network calls and shell commands. No source scripts were run. Licences are in `.claude/THIRD_PARTY_LICENSES/`.

To install the same skills globally on another machine (`~/.claude/skills`), run `bash scripts/install-claude-skills.sh`. That script covers the 42 skills from the official list; the marketing skills are copied from this repo.

## Sources (pinned commits, checked 2026-12-03)

| Source | Licence | Commit | Skills |
|---|---|---|---|
| mattpocock/skills | MIT | fe3b143 | grill-me, grill-with-docs, to-spec, to-tickets, handoff, teach, to-questionnaire, wait-what, setup-matt-pocock-skills |
| obra/superpowers | MIT | 22f0b46 | brainstorming, writing-plans, executing-plans, subagent-driven-development, using-git-worktrees |
| blader/humanizer | MIT | a32f244 | humanizer |
| daymade/claude-code-skills | MIT | f3afb2b | fact-checker |
| nidhinjs/prompt-master | MIT | 49b3a72 | prompt-master |
| charlie947/social-media-skills | MIT | 10ca79c | hook-generator, voice-builder, post-writer, post-formatter, post-scorer, content-matrix, niche-research, profile-optimizer, pinned-comment, newsletter-voice, gemini-carousel, gemini-infographic, quote-post, graphic-designer, reels-scripting, youtube-thumbnail, analytics-dashboard |
| anthropics/skills | Apache-2.0 | 6e83444 | docx, pdf, pptx, xlsx, doc-coauthoring, internal-comms, brand-guidelines, skill-creator |
| coreyhaines31/marketingskills | MIT | 68882ca | marketing-psychology, customer-research, competitor-profiling, pricing, offers, copywriting, copy-editing, cro, image, product-marketing, ab-testing |
| silennsong/etsy-listing-helper | MIT | 3944cf9 | etsy-listing-helper |
| pardesco/etsy-erank-research | MIT | 035b4e8 | etsy-erank-research |
| wondelai/skills | MIT | 436074a | contagious |
| (this project) | — | — | etsy-growth-system, find-skills |

## Things to know

### Slash-command-only skills

The mattpocock skills set `disable-model-invocation: true`. They run only when you type them, for example `/grill-me`, `/handoff` or `/teach`. Run `/setup-matt-pocock-skills` once before `/to-spec` or `/to-tickets`.

### Overlap with built-in skills

`docx`, `pdf`, `pptx`, `xlsx` and `skill-creator` also exist as built-in `anthropic-skills:*` skills. The copies here are the upstream GitHub versions, and both appear in the skill list.

### Platform focus

- The charlie947 skills are written for LinkedIn and Instagram. They can be adapted for Etsy and Pinterest content.
- `post-scorer` needs an Apify token.
- `reels-scripting` needs an Apify token and a Google AI key, but only for the URL-scraping step.

### Scripts that need extra tools

- `brainstorming` has an optional local visual server. When its telemetry is not disabled, the page loads a logo image from primeradiant.com.
- `skill-creator` evals call `claude -p`.
- The office skills call LibreOffice (`soffice`).
