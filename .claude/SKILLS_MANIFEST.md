# Claude skills manifest

Installed 2026-12-03 into `~/.claude/skills/` (user level). That folder lives in the cloud container and is lost when the container is reclaimed. To reinstall, run:

```bash
bash scripts/install-claude-skills.sh
```

The script fetches each source at the commit listed below and copies files only. Before installing, each source was scanned for hidden Unicode, prompt-injection phrases, network calls and shell commands. No source scripts were run during installation.

## Sources

| Source | Stars / licence | Commit | Skills |
|---|---|---|---|
| mattpocock/skills | 338k, MIT | fe3b143 | grill-me, grill-with-docs, to-spec, to-tickets, handoff, teach, to-questionnaire, wait-what, setup-matt-pocock-skills (dependency) |
| obra/superpowers | 331k, MIT | 22f0b46 | brainstorming, writing-plans, executing-plans, subagent-driven-development, using-git-worktrees (dependencies of writing-plans) |
| blader/humanizer | 76k, MIT | a32f244 | humanizer |
| daymade/claude-code-skills | 1.5k, MIT | f3afb2b | fact-checker |
| nidhinjs/prompt-master | 16.5k, MIT | 49b3a72 | prompt-master |
| charlie947/social-media-skills | 4.8k, MIT | 10ca79c | hook-generator, voice-builder, post-writer, post-formatter, post-scorer, content-matrix, niche-research, profile-optimizer, pinned-comment, newsletter-voice, gemini-carousel, gemini-infographic, quote-post, graphic-designer, reels-scripting, youtube-thumbnail, analytics-dashboard |
| anthropics/skills | 204k, Apache-2.0 / source-available | 6e83444 | docx, pdf, pptx, xlsx, doc-coauthoring, internal-comms, brand-guidelines, skill-creator |

## Things to know

### Slash-command-only skills

The mattpocock skills set `disable-model-invocation: true`. They run only when you type them, for example `/grill-me` or `/handoff`. Run `/setup-matt-pocock-skills` once before `/to-spec` or `/to-tickets`.

### Overlap with built-in skills

`docx`, `pdf`, `pptx`, `xlsx` and `skill-creator` also exist as built-in `anthropic-skills:*` skills. The installed copies are the upstream GitHub versions, and both versions appear in the skill list.

### Platform focus

- The charlie947 skills are written for LinkedIn and Instagram. They can be adapted for Etsy and Pinterest content.
- `post-scorer` needs an Apify token.
- `reels-scripting` needs an Apify token and a Google AI key, but only for the URL-scraping step.

### Scripts that need extra tools

- `brainstorming` has an optional local visual server. When its telemetry is not disabled, the page loads a logo image from primeradiant.com.
- `skill-creator` evals call `claude -p`.
- The office skills call LibreOffice (`soffice`).
