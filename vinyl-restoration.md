---
layout: default
title: Vinyl restoration — Lemonsweet
---

# Vinyl restoration: Bagarre, *Lemonsweet*

Started 16 December 2026. Two goals: clean and protect the record, then digitize it and see how far Bitwig and AI tools can improve the sound.

> **How far to trust this page.** Lines marked *(unchecked)* come from general knowledge, not from a source read that day. Prices are from 16 December 2026.

## The record

Bagarre, *Circus*, Carnaby TXS 3258, Spain 1982, white-label promo. "Lemonsweet" opens side 1 and the Disco-Versión closes side 2.

| Part | What the photos show |
|---|---|
| Vinyl | Dust and light marks on both sides. No obvious deep scratch, but photos miss a lot. |
| Labels | Light foxing, small nick on side 2 |
| Cover | Creased right edge on the front; surface loss and worn edges on the back |
| Inner sleeve | Badly torn |

The library already holds the Disco-Version as a SoundCloud capture: 6:20, -22.7 LUFS. It is the reference to beat.

## Part 1: the physical record

Cleaning removes dust, grease and static, so it can reduce crackle. It cannot repair a scratch or a worn groove. That damage is work for Part 2.

### What to buy

| Item | Why | Price |
|---|---|---|
| Carbon fibre brush | Dry dust, before every play | about €10–20 *(unchecked)* |
| Anti-static inner sleeves, polyethylene or rice paper style | Replace the torn one; never PVC | about €10–20 a pack *(unchecked)* |
| Outer sleeves, polyethylene | Protect the cover | about €10–20 a pack *(unchecked)* |
| Stylus brush | A dirty stylus sounds like a dirty record | about €5–15 *(unchecked)* |
| [Knosti Disco-Antistat Generation II Plus](https://www.thomann.es/knosti_antistat_generation_ii_plus.htm) | Hand-cranked wet bath with a label seal and drying rack; 1 litre of fluid included | €82 at Thomann, in stock |

Start with the first four. Buy the Knosti if more records need washing. For this one record, a shop that washes records may be cheaper.

### Cleaning, in order

1. Brush off loose dust with the record turning, before anything wet.
2. Wash in the bath following its instructions, with the label sealed.
3. Let it dry fully, upright in the rack. Do not play it wet.
4. Put it in a new inner sleeve. Keep the torn original behind the cover; it belongs to the record.
5. Clean the stylus, then listen.

**Avoid:** household cleaners, kitchen paper, tap water as the last rinse, heat, and any liquid on the labels *(partly unchecked)*. Store it upright, away from sun and radiators.

### Find out what the damage is

Listen once after cleaning and write down times.

| What you hear | Likely cause | What helps |
|---|---|---|
| Random light crackle | Dust, static | Cleaning |
| A tick once per turn (every 1.8 s at 33 rpm) | Scratch | Software, click by click |
| Distortion on loud parts, every play | Worn groove | Little; a cleaner copy is better |
| Skip or loop | Deep scratch or stuck dirt | Clean first; then check tracking force and anti-skate |

## Part 2: digitize

Technics into a **phono** channel of the Xone:96, then USB to the laptop or the mini. The laptop sees the mixer as a 12-channel input at up to 96 kHz.

1. Record in Bitwig at **96 kHz, 24-bit or higher**. Clicks stay shorter and easier to separate at a high rate.
2. Set EQ flat and filters off. Keep peaks around -6 dBFS.
3. Check with a test recording whether the USB feed sits before or after gain, EQ and fader. The manual could not be read when this was written.
4. Record all of side 2 in one take, with a few seconds of silent groove before the music. That noise is useful as a noise profile.
5. Make two takes. Dust clicks may move between takes; scratches stay, so a clean moment in one can patch the other.
6. Keep the raw file untouched. Every experiment starts from a copy.

`pg record` is for Spotify only, so this capture is made by hand.

## Part 3: improve it

Order: clicks, then crackle, then steady noise, then EQ and level. Compare with the raw file at matched loudness after every step, because louder always seems better.

| Route | Tools | Good for |
|---|---|---|
| **Free baseline** | Audacity; ffmpeg `adeclick`, `afftdn` | Hearing how much is easy to fix |
| **By hand in Bitwig** | Cut out a click and crossfade, EQ+, Spectrum, dynamics | Learning Bitwig, and the few big clicks |
| **Paid repair** | iZotope RX 12 on the mini: Elements $99 has De-click; De-crackle needs Standard, $399 | Only if the free route falls short |
| **Stems** | demucs on the laptop or LALAL.ai | Treating drums, bass and voice apart; rebuilding a weak part |

### Generative AI: what is realistic

- **Restoration models are narrow.** [BABE-2](https://arxiv.org/html/2403.18636v2) ([code](https://github.com/eloimoliner/BABE2)) recreates missing treble in old recordings. It was tested on solo piano from 1910–1930 and on Caruso and Melba, not on disco.
- **[Apollo](https://arxiv.org/abs/2409.08514) solves another problem:** damage from low-bitrate compression. It may suit the SoundCloud capture better than the vinyl.
- **These models invent sound.** The BABE-2 authors say it can make up consonants. The result is a new version, not a recovered original.
- **The creative use is more promising:** split the stems, replay or replace a damaged part, and make an edit. Keep it apart from the faithful restoration.

### First Bitwig session

1. New project at 96 kHz, saved in the shared folder below.
2. Track 1: raw take, locked. Track 2: working copy. Track 3: the SoundCloud capture as reference.
3. Put a marker on each bad click, and fix the ten worst by hand.
4. Run a copy through `adeclick` and put it on track 4.
5. Compare all four at matched loudness. Write down which wins, and why.

## Working on both machines

| What | Where | How it travels |
|---|---|---|
| Notes and plan | this repo | git: push, then pull |
| Audio, photos, Bitwig project | `~/Music/Library/restoration/bagarre-circus/` | Syncthing, already shared by laptop and mini |

Subfolders: `photos`, `raw`, `bitwig`, `renders`. Audio never goes into git: the repo is public and the files are large.

- **One machine at a time.** Close the project and let Syncthing finish before opening it on the other, or it makes conflict copies.
- **Collect and save** in Bitwig, so the project carries its own audio.
- **Use Bitwig's own devices** where possible. A plug-in on one machine is missing on the other.
- **Match versions.** On 16 December the laptop had 6.1.10 and the mini 6.1.7. Update the mini first.

## Checklist

- [ ] Buy brush, inner and outer sleeves, stylus brush
- [ ] Decide: Knosti or a shop wash
- [ ] Clean, re-sleeve, listen, note the damage with times
- [ ] Update Bitwig on the mini
- [ ] Record two takes of side 2, raw
- [ ] Free baseline against Bitwig by hand
- [ ] Decide whether RX is worth paying for
- [ ] Try stems, then one AI experiment
- [ ] `pg ingest` the winner as a new file beside the SoundCloud capture

## Sources

- [Thomann: Knosti Generation II Plus](https://www.thomann.es/knosti_antistat_generation_ii_plus.htm)
- [BABE-2 paper](https://arxiv.org/html/2403.18636v2) and [Apollo paper](https://arxiv.org/abs/2409.08514)
- From search summaries, pages not read in full: [CEDAR on restoration order](https://cedaraudio.com/article/000001/audio-restoration), [RX 12 editions](https://themusic.tech/company/izotope-rx), [RX De-crackle by edition](https://soundforgepro.com/izotope-rx-mouth-de-click/), [The Vinyl Press on care](https://thevinylpress.com/cleaning-and-archival-standards-of-care/)
