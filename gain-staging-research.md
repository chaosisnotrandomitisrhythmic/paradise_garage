---
layout: default
title: Gain staging across loud and quiet masters
---

# Gain staging across loud and quiet masters

Research, 2026-12-09. Question: how DJs handle tracks mastered at very different
loudness (here: 90s garage around -17 LUFS next to modern masters around -10 LUFS)
without fighting the gain knob. Home setup is Mixxx; club setup may be CDJs from USB.

Each claim is marked: **[doc]** vendor documentation or manual, **[forum]** user
reports, **[blog]** third-party or vendor blog, **[mine]** my own reasoning or
memory, not checked against a source today.

## Short answer

1. In software (Mixxx, Traktor, Serato, rekordbox Performance mode) autogain does
   most of the work and DJs leave it on. It is loudness-based, per track, stored in
   the library, and it gets you within about 1–3 dB; the trim knob and ears finish it.
2. On CDJs from USB **nothing is applied**. The file plays at its mastered level.
   Club DJs either ride the trim per track or carry pre-levelled copies.
3. A 7 dB gap cannot be closed by gain alone on the quiet side: a dynamic -17 LUFS
   master usually already peaks near 0 dBFS. The clean fix is to bring the loud
   tracks **down** to meet it, or to accept light limiting on the quiet ones.

## Why the gap is hard

- Loudness (LUFS) and peak level are different things. A 90s master and a modern
  one can both peak at 0 dBFS and still sit 7 dB apart in loudness, because the
  modern one has been limited. [mine; consistent with the Traktor manual passage
  quoted in the NI thread below: "the maximum volume level of a single musical
  element in a track can be significantly louder than the average volume"]
- Reported spreads between old and modern material: 4–8 dB and 6–10 dB. [blog:
  sirenmix, greenhitz] His -17 vs -10 fits that.
- So matching by ear means the quiet track's peaks land ~7 dB higher on the channel
  meter than the loud track's. That needs headroom, which is why every autogain
  targets a level well below full scale. [mine]

## Traktor

- Autogain is computed at analysis and applied to the deck's gain knob on load
  (Preferences → Mixer → Level: "Set Autogain When Loading Track"). The gain knob
  has two layers: the user gain and the autogain value. [mine, from Traktor use;
  not re-read in the manual today]
- Stored in `collection.nml` per entry as `<LOUDNESS PEAK_DB PERCEIVED_DB
  ANALYZED_DB>`. NI does **not** document these fields; support answered a user
  "we do not have access and cannot share that kind of information", and the user's
  ReplayGain 2 measurements did not match Traktor's values. [forum: NI 7474]
  Commonly held reading: `ANALYZED_DB` is the analysis result, `PERCEIVED_DB` the
  value actually applied (it changes when you save a manual correction), `PEAK_DB`
  the peak. [mine, unverified]
- It does not prevent clipping: users see some tracks clip and others not with
  everything at unity. NI's answer is the Headroom setting (-3 dB for two decks
  without FX, -6 with FX/EQ, -9 to -12 for four decks) and the limiter. [forum: NI
  35592, quoting NI's recommendation]
- A third-party tool, `dj-library-gain-calculator`, re-analyses a Traktor
  collection with EBU R128 metering and writes its own values into the NML,
  default target -14 LUFS. It exists because people found Traktor's own values
  inconsistent. [doc: its README]

## rekordbox and CDJs

- Auto Gain is a **Performance mode** feature: rekordbox measures loudness at
  analysis and applies the gain itself while playing through a controller. [blog:
  zenn; forum summaries of the Pioneer threads]
- **Export mode / USB: no auto gain.** CDJs have no such function and nothing reads
  a gain value from the stick. A Pioneer forum answer says the auto gain data is not
  stored on the export "as there are no devices which support it". [blog: zenn;
  forum: Pioneer community, seen only as search excerpts because the pages refuse
  automated reading]
- CDJs and rekordbox also ignore ReplayGain tags. [blog: zenn]
- Not confirmed either way for the newest players (CDJ-3000X, OPUS-QUAD). I found
  no documentation of an auto gain there; check the Utility menu before relying on
  this.

## Serato

- Auto Gain is calculated while building the overview: "the gain adjustment
  required to match the perceived loudness of the track to a reference level".
  [doc: Serato blog, 2013]
- Target is selectable from 89 dB (quieter) to 98 dB (louder); 92 dB is the default
  and recommended. With "Use Auto Gain" ticked (Setup → DJ Preferences) the track
  gain knob is set on load; Alt+click returns to the saved value. [doc: same]
- Users still report clipping on a share of tracks at 92 dB (one measured about
  7 %). [forum: Serato]

## Mixxx (as configured: ReplayGain on, about -18 LUFS)

I did not read `~/.mixxx*`, as instructed; the settings are taken from the brief.

- Mixxx applies ReplayGain by default "so tracks have approximately equal loudness
  at unity gain". Tracks must be analysed; a value calculated on load is not
  applied once the track is already playing. [doc: Mixxx manual, user interface]
- -18 LUFS is the ReplayGain reference. The preference slider's "dB" is an extra
  gain on top of that reference, not dBFS. [forum: Mixxx maintainer in bug 1561131]
  Raising it trades headroom for level: at +6 dB (-12 LUFS) a dynamic 90s master
  will clip.
- Wrong value on one track: track menu → **Update ReplayGain from Deck Gain**. It
  folds the deck's gain knob into the stored value and re-centres the knob with no
  audible change, "safe to use during performance". [doc: Mixxx manual, library]
- Values live in Mixxx's library database, not in the files, so they do not travel
  to a USB stick. [mine]

## What working DJs do

- **Software DJs:** autogain on, trim by ear for the last dB or two. Nobody treats
  it as exact. [forum, blog]
- **CDJ DJs, the majority:** trim per track, meters as a guide and ears as the
  judge, peaks in high green to low yellow. [blog: sirenmix, edm-ghost-production,
  Digital DJ Tips; Rane's level-setting note says the same]
- **CDJ DJs who prepare:** levelled copies. A 2014 DJ TechTools thread describes a
  headliner who "had standardized all of his tracks to be the same volume so no
  gain adjustments were necessary"; the tools named are MP3Gain (gain only,
  reversible) and Platinum Notes. [forum: DJ TechTools]
- **Platinum Notes** is the contested one: it does more than gain (multiband
  processing, an iZotope limiter, optional "warmth"). Reviews say it "has always
  divided DJs"; the objection is that it remasters finished records. [blog: DJ
  TechTools review, Digital DJ Tips]
- **Gain-only tools** are the newer answer: `headroom` raises each file only as far
  as its true-peak headroom allows, no limiter, and keeps the path so rekordbox
  cues survive. [blog: zenn, by the tool's author] It cannot lift a track that
  already peaks at 0 dBFS, which is the 90s garage case.
- Targets quoted for club copies run from -14 LUFS (the gain calculator's default)
  to about -9 LUFS (a library-tool vendor, who calls -14 "weak in a booth").
  [doc, blog] The level in the file matters less than the spread: the mixer trim
  makes up any uniform offset. [mine]

## What CDJs and club mixers expect

- A full-scale digital file at trim 12 o'clock sits around 0 dB on a DJM channel
  meter; red is the limit, and a digital mixer clips hard there. [mine; the forum
  advice is "stay well out of red"]
- The trim has ample upward range for a quiet file (about +9 dB on a DJM-900NXS2).
  [mine, from memory of the spec; not verified today]
- The house expects the DJ to keep channels and master out of the red and leaves
  overall volume to the sound engineer. A quiet file with the trim up is normal and
  harmless; a clipped channel is not. [blog; mine]

## Recommendation

**At home (Mixxx):** leave ReplayGain on and leave the target near -18 LUFS. That
reference exists precisely so a dynamic -17 master and a limited -10 master both
fit; turn the amp up instead of the target. Fix the odd misjudged track with
"Update ReplayGain from Deck Gain". This already solves the problem at home.

**For clubs (USB):** do not process the library. Make club copies at export time:

1. Gain only, no limiter, to about **-14 LUFS** with a -1 dBTP ceiling. That turns
   the modern -10 masters down 4 dB, which is always possible and lossless in
   effect, and it shrinks a 7 dB spread to about 3 dB.
2. The 90s masters that cannot reach -14 by gain alone stay where their peaks allow.
   Write the shortfall into the comment field ("+3") so it shows on the CDJ, and
   give them that much trim.
3. Only if the leftover trimming still annoys: a transparent true-peak limiter
   taking 2–3 dB off those few tracks, on the copies only. This is the one step
   that alters the music, so it is his call per track, not a batch default.

The originals in `~/Music/Library` stay untouched either way. A `pg` export step
could do 1 and 2 from loudness and true-peak measurements; that is a build, so it
wants a plan first.

## Gaps

- Traktor's NML field meanings and the DJM trim range are from memory, not a
  source read today.
- The Pioneer community threads and Serato's support article refuse automated
  reading (HTTP 403); their content above comes from search excerpts.
- Much of the "what DJs do" evidence is vendor blogs with a tool to sell. The
  forum threads agree with them on the practice, less so on targets.

## Sources

- Native Instruments forum, "How do the loudness attributes work in collection.nml":
  https://community.native-instruments.com/discussion/7474/how-do-the-loudness-attributes-work-in-collection-nml
- Native Instruments forum, "Gain analysis parameters (autogain clipping)":
  https://community.native-instruments.com/discussion/35592/gain-analysis-parameters-autogain-clipping
- dj-library-gain-calculator README: https://github.com/rlustin/dj-library-gain-calculator
- "Eliminating Track Volume Differences in Rekordbox Export" (headroom's author, 2026-01):
  https://zenn.dev/jphfa/articles/67ae6fc23f4561?locale=en
- Pioneer DJ community, "Auto Gain" (excerpt only):
  https://community.pioneerdj.com/hc/en-us/community/posts/22976552680217-Auto-Gain
- Serato blog, "Auto Gain: What's all that about?" (2013):
  https://serato.com/latest/blog/15577/auto-gain-whats-all-that-about
- Serato forum, clipping at the 92 dB target (excerpt only):
  https://serato.com/forum/discussion/1230013
- Mixxx manual source, library chapter ("Update ReplayGain from Deck Gain") and user
  interface chapter (ReplayGain note): https://github.com/mixxxdj/manual/tree/main/source/chapters
- Mixxx bug 1561131 / issue 8499, the dB vs LUFS slider:
  https://bugs.launchpad.net/mixxx/+bug/1561131 and https://github.com/mixxxdj/mixxx/issues/8499
- DJ TechTools forum, "Normalize Volume + BPM when DJ'ing from CDJ?" (2014):
  https://forum.djtechtools.com/t/normalize-volume-bpm-when-djing-from-cdj/68247
- DJ TechTools, Platinum Notes 4 review: https://djtechtools.com/2013/07/16/review-mixed-in-key-platinum-notes-4/
- Digital DJ Tips, Platinum Notes 10: https://www.digitaldjtips.com/platinum-notes-10/
- Digital DJ Tips, mixer gain controls: https://www.digitaldjtips.com/mixer-gain-controls-three-tips/
- Rane, "How to properly set Rane mixer level controls":
  https://www.rane.com/how-to-properly-set-rane-mixer-level-controls/
- Sirenmix, DJ gain staging guide: https://sirenmix.com/blog/gain-staging-guide
- GreenHitz, gain staging: https://greenhitz.com/blog/why-is-my-dj-mix-clipping-gain-staging
- CrateCleaner, clipping and loudness in a DJ library (the -9 LUFS claim):
  https://cratecleaner.com/guides/fix-clipping-and-loudness-dj-library/
