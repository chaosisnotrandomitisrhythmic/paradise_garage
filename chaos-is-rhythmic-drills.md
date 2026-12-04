---
layout: default
title: Chaos is Rhythmic — Lagos to Chicago and the Acid Peak
---

# Chaos is Rhythmic — Lagos to Chicago and the Acid Peak

Practice notes for chapters VI and VII of the mix (tracks 26–34), on the current setup:
Mixxx-dev, Xone:96, Traktor MK2 timecode vinyl, X1 MK3. The full 41-track list is in
[`playlists/chaos-is-rhythmic.m3u8`](playlists/chaos-is-rhythmic.m3u8) and in Mixxx as
*Chaos is Rhythmic*. Tracklist source: [metadata/chaos-is-rhythmic-soundcloud.md](metadata/chaos-is-rhythmic-soundcloud.md).

**How the February 2026 mix really went.** The original upload (SoundCloud → Edit → Download
file, a 44.1 kHz WAV, kept at `~/Music/Mixes/dirty_talk_at_the_paradise_garage.wav` on xenolaptop)
was fingerprinted against the 41 library tracks on 2026-12-04 (`localmatch.py`, 39 of 41 found
with confidence; *Optimo* and *Moody* not, *Go Bang!* only weakly). The headline: **every track
plays at its original speed (±0.1 %)**. Nothing was pitched to match; the transitions are overlaps
of tracks at their own tempo, between 20 s and 1 min 40 s long.

| Transition | Incoming starts | Overlap |
|---|---|---|
| 26 → 27 *Enjoy Your Life* → *Better Change Your Mind* | 2:05:48 | ~20 s |
| 27 → 28 → *Can You Feel It* | 2:13:40 | ~30 s |
| 28 → 29 → *Strings of Life* | 2:18:11 | ~1 min 20 s |
| 29 → 30 → *Acid Tracks* (from its 1:20, played to 11:20) | 2:25:26 | ~20 s |
| 30 → 31 → *We Call It Acieeed* | 2:35:08 | ~17 s |
| 31 → 32 → *Rich in Paradise* | 2:37:33 | ~50 s |
| 32 → 33 → *French Kiss* | 2:41:22 | ~1 min 35 s |
| 33 → 34 → *Anthem* | 2:49:49 | ~1 min 20 s (if *French Kiss* ran to its end) |

Each transition is cut out as a clip, 20 s either side, in
`~/Music/Mixes/chaos-is-rhythmic-transitions/` on xenolaptop: listen to the real one before
practising it. Overlap lengths assume the outgoing track ran to its end; a fade-out shortens the
audible part. Full timeline: `~/Work/cosmosis/cir-mix/timeline.tsv`.

The proposals below are how to do the same moves on the new setup, where you *can* match tempo.

BPM and key are Mixxx's analysis (key in Camelot). Check the BPM by ear where it says so.

| # | Track | BPM | Key | Grid |
|---|---|---|---|---|
| 26 | Oby Onyioha — *Enjoy Your Life* | 116 | 5A | live band, drifts |
| 27 | William Onyeabor — *Better Change Your Mind* | 114 | 1A | live band, drifts |
| 28 | Mr. Fingers — *Can You Feel It* | 112 (check by ear) | 1A | drum machine |
| 29 | Rhythim Is Rhythim — *Strings of Life* | 122 | 2B | drum machine |
| 30 | Phuture — *Acid Tracks* | 120 | 3A | drum machine, 12 min |
| 31 | D Mob — *We Call It Acieeed* | 125 | 10B | drum machine |
| 32 | FPI Project — *Rich in Paradise* | 120 | 10A | drum machine |
| 33 | Lil' Louis — *French Kiss* | 124 | 11A | **tempo slows to a stop and comes back** |
| 34 | N-Joi — *Anthem* | 126 | 6A | drum machine |

## Which tool for which job

- **Vinyl (REL):** riding the pitch by hand on the live-band records (26, 27), and the
  feel of nudging. This is where the timecode earns its place.
- **X1:** hot cues to land on the first downbeat, beat loops to stretch an intro or an outro,
  and the FX knobs. SYNC is fine on the drum-machine tracks (28 onwards), never on 26–27 or 33.
- **Xone:96 filters:** the low-pass on the outgoing track is the smoothest way out of a
  long acid line.

## The transitions

**26 → 27 · Afro-boogie, two live bands.** Tempos 116 and 114, both drift. Match by ear with
the platter, not sync. Keys 5A and 1A are far apart: keep the overlap on percussion and swap
the bass in one bar.

**27 → 28 · Lagos to Chicago.** Same key (1A). The step from a band to a drum machine is the
point of this chapter: let *Can You Feel It* come in under the outro, bass off, and bring its
bass in on a one. If Mixxx's 112 BPM is wrong (half or double) fix the grid first.

**28 → 29 · Into *Strings of Life*.** About +10 BPM. The way across is a beatless start:
lay the piano of *Strings* over the pads at the end of *Can You Feel It*, where there is no
beat to clash. Pitch matters only when the drums enter, so cut to *Strings* on its first kick
rather than riding two kick drums 10 BPM apart.

**29 → 30 · Strings into *Acid Tracks*.** *Acid Tracks* opens on drums before the 303 enters.
Put hot cue 1 on its first kick, loop 8 bars on the X1 while *Strings* plays out, then drop the
303 when *Strings* ends a phrase.

**30 → 31 · *Acieeed*.** Keys clash (3A → 10B). Don't blend: filter *Acid Tracks* down with the
Xone's low-pass and cut to *Acieeed* on its shout. The vocal hides the key change.

**31 → 32 · Down 5 BPM into *Rich in Paradise*.** 10B → 10A, relative keys: blend works.
Bring *Acieeed* down to 120 over 16 bars with the pitch, or cut on a phrase.

**32 → 33 · *French Kiss*.** 10A → 11A, neighbours. Blend in on its intro, sync off: the
track slows to a stop and climbs back, and that slowdown is the moment of the set. Let it play
untouched.

**33 → 34 · Out with *Anthem*.** *French Kiss* comes back up to tempo; mix *Anthem* (126) in
after it, 11A → 6A, short overlap, swap bass on a one.

## Drill order

1. 27 → 28 on vinyl, both decks REL, no sync. Bass swap on the one.
2. 28 → 29 with the beatless overlay, X1 hot cue on the first kick of *Strings*.
3. 29 → 30 with an 8-bar loop on the X1.
4. 30 → 31 filter and cut.
5. 32 → 33 → 34, the French Kiss stretch, start to finish.
