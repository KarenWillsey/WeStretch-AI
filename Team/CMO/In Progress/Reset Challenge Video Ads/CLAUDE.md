# Reset Challenge Video Ads; CLAUDE.md

Scope: four paid-social video ads (Instagram + Facebook) for the 28-Day Reset
Challenge, starting October 26th. One voiceover ad (Ad 1) and three
B-roll-plus-text ads (Ads 2-4), each delivered as 9:16, 4:5 and 1:1 MP4.
Read `Memory.md` first, then `references/Ad Specs.md` (the full brief).

## Where things live

- `references/Ad Specs.md`: the brief from Karen's ads expert, transcribed.
  Copy and VO wording are approved; don't rewrite them.
- `Source Footage/`: local working copies, proxies and contact sheets of the
  raw footage. Gitignored (huge). The originals stay on the shared drive:
  `G:\Shared drives\WeStretch\Marketing\Assets\Video Assets\Raw Videos\`.
  Never modify or move anything on G:; read only.
- `Footage Index.md`: what every candidate clip is (length, size, what it
  shows, best use). Built from contact sheets, not guesses.
- `Output/`: finished MP4s. Reviewed ones also go to `Team/CMO/Review ToDo/`
  for Karen's sign-off.

## How to work here

- ffmpeg is installed (winget, Gyan.FFmpeg). A shell opened before install
  needs `$env:Path` refreshed from Machine + User.
- Footage rules: existing B-roll, created B-roll and real app footage only.
  AI generation (Seedance/Higgsfield) only to fill a gap, never whole ads.
- Voice, banned words and colours come from `Team/CMO/In Progress/Brand
  System/core/` (voice.md, tokens.css). Sizes/safe zones: the spec file plus
  `Brand System/marketing/formats.md`.
- Show Karen one ad in 9:16 first; render 4:5 and 1:1 only after it is
  approved. Each size is laid out separately, not cropped.
- Order of work: Ad 2, Ad 3, Ad 4, then Ad 1.
