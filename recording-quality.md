---
layout: default
title: Recording quality by machine
---

# Does the machine change the recording? (6 Dec 2026)

**Short answer: the computer itself does not change the sound.** A `pg record` capture stays digital from start to finish. No DAC, sound card or analog cable is involved, so a MacBook Air, the xenolaptop and the xenoserver would produce identical files *if* the path through each were set up the same way.

They are not set up the same way today. Four things differ, in order of how much they matter:

1. **What the source delivers.** Lossless or 320 kbps, depending on the client.
2. **Sample-rate conversion along the path.** Each machine's audio graph runs at a fixed rate, and the audio is resampled to fit it.
3. **Bit depth when the file is written.** 16-bit or 24-bit.
4. **Dropouts.** The capture runs in real time, so a busy machine can glitch.

## 1. Source quality

| Source | Best it delivers | Notes |
|---|---|---|
| Spotify, Mac or Windows desktop | **Lossless FLAC, up to 24-bit/44.1 kHz** | Official since Sept 2025 (Premium). |
| Spotify, Linux desktop | Lossless *unofficial*, otherwise 320 kbps Ogg | Spotify says Linux "isn't compatible yet". Some Linux builds show the option anyway. Your laptop's prefs have `audio.play_bitrate_enumeration=5` (the top setting, probably Lossless) on client 1.3.4.258, but nothing here proves a lossless stream actually arrives. ([Spotify forum thread](https://community.spotify.com/t5/Desktop-Linux/Linux-Desktop-Client-Missing-Lossless-Audio-Support/td-p/7141916), [OMG Ubuntu](https://www.omgubuntu.co.uk/2025/09/spotify-lossless-available-to-all-premium-subscribers)) |
| YouTube | Opus about 130–160 kbps (format 251), or AAC 128 kbps | The same on every machine. |
| SoundCloud | 128 kbps MP3 / 64 kbps Opus without Go+; 256 kbps AAC with Go+ | Usually the weakest source of the four. |

**This is the only real quality difference between the Mac and Linux:** the Mac is the one place where Spotify Lossless is officially supported.

## 2. Resampling: where each machine is today

Spotify plays at 44.1 kHz and the library is 44.1 kHz. Any step in between that runs at a different rate costs two conversions, one up and one back down. PipeWire's and Core Audio's resamplers are very good, so the loss is far below anything you would hear. Even so, the file is no longer bit-identical to what Spotify decoded.

| Machine | Path today | Conversions |
|---|---|---|
| **xenolaptop** | PipeWire graph locked to 48 kHz (`clock.allowed-rates [48000]`). Spotify 44.1 → graph 48 → `pg_capture` sink 44.1 → `parecord` 24-bit. | **2** |
| **MacBook Air** | The Core Audio process tap delivers the output device's rate. The README notes 48 kHz Float32, so the Air's output runs at 48k. Spotify 44.1 → 48 → ffmpeg back to 44.1, **16-bit**. | **2**, plus 16-bit truncation |
| **xenoserver** | Graph locked to **96 kHz** for the Xone:96 DJ rig. **Spotify is not installed** and there is no `pg_capture` sink yet. | **2** (44.1 → 96 → 44.1) once set up |

### Fixes, so all three paths are bit-transparent

- **Linux (laptop and server):** have `pg record` force the graph rate only while it records, then hand it back:
  `pw-metadata -n settings 0 clock.force-rate 44100` before the capture, `… clock.force-rate 0` after.
  Spotify then flows at 44.1 straight into the 44.1 sink with no resampling. With both volumes at 100 % the samples pass through untouched. On the server, do not do this during a DJ session, because the Xone:96 graph would drop to 44.1 kHz too.
- **Mac:** set the output device to **44.1 kHz** in *Audio MIDI Setup* before recording, so the tap delivers 44.1 kHz. Write **24-bit** (`bits=24` in `split.py`) instead of 16, so Lossless keeps its full depth.

## 3. Bit depth

- Linux writes 24-bit already (`capture_linux.BITS = 24`).
- The Mac path writes 16-bit, and ffmpeg converts float to s16 without dither. For a 320 kbps lossy source this changes nothing audible. For Lossless 24-bit it throws away detail you paid for, so switch it to 24.

## 4. Dropouts

`pg record` captures in real time with 50 ms of buffer (`parecord --latency-msec=50`). A gap or click happens only if the machine cannot keep up.

- **xenoserver** is the best place to record: it is idle, plugged in, and nothing else is running there.
- **xenolaptop** is the riskiest. On 5 Dec mixxx-dev was taking more than a full core around the clock, and Python bursts filled whole minutes. Close other heavy work while recording here.
- **MacBook Air** is fine, but it has to stay awake and the tap breaks if Spotify switches to a Connect device (see `recording.md`).

## YouTube and SoundCloud: download instead of recording

Recording a browser tab decodes the stream, resamples it (Chromium outputs at 48 kHz), applies the tab's volume and the system's, and then stores lossy audio in a lossless file. None of that adds quality.

`yt-dlp -f bestaudio` saves the original stream bit for bit: Opus 251 from YouTube, or the MP3/Opus from SoundCloud. Convert it to FLAC/44.1 once, for the library. That copy is equal to or better than any recording of it, on any machine, and it is faster than real time.

Both platforms' terms forbid downloading, just as Spotify's forbid recording. That is a policy question, not a quality one.

## How to check what you actually got

A spectrogram shows where the high frequencies stop:
`ffmpeg -i track.flac -lavfi showspectrumpic=s=1200x600 spec.png`

| Cutoff | What it means |
|---|---|
| Energy up to about 22 kHz | Lossless |
| Hard shelf near 19–20 kHz | Spotify 320 Ogg, or YouTube Opus |
| Shelf near 16 kHz | 128 kbps MP3 (SoundCloud free) |

To check whether the Linux client really streams Lossless, record one track twice: once with the Lossless setting and once with "Very high". Then compare the two spectrograms. If they match, both were 320 kbps.

## Recommendation

1. **Spotify:** record on the **xenoserver** for unattended runs, once Spotify, the `pg_capture` sink and the force-rate step are set up there. Use the **Mac** only for tracks you want truly Lossless (with the 44.1 kHz and 24-bit fixes), until a spectrogram proves that Linux Lossless works.
2. **YouTube / SoundCloud:** don't record them at all; use `yt-dlp` on any machine.
3. Add the `clock.force-rate` step to `capture_linux.py`. This is a small change and it makes the laptop path bit-transparent too. It is not done yet; say the word.

---

# Why the rate gets converted twice, and how to make one chain from recording to the mix

## Why twice

PipeWire and Core Audio both run one clock for the whole audio graph, the way a mixing desk has one master clock. Every stream that comes in at a different rate is converted at the door.

- **xenolaptop.** The graph is pinned to 48 kHz (`clock.allowed-rates [48000]`, Omarchy's default). Spotify's stream comes in at 44.1 kHz.
  - **Conversion 1:** Spotify's 44.1 kHz stream is resampled to 48 kHz as it enters the graph.
  - The `pg_capture` sink is labelled 44.1 kHz, but inside the graph it runs at the graph's 48 kHz like every other node.
  - **Conversion 2:** `parecord` asks for 44.1 kHz, so its stream is resampled from 48 back to 44.1.
- **MacBook Air.** Core Audio mixes at the output device's rate (48 kHz). The process tap hands over that 48 kHz mix, which is conversion 1, and ffmpeg converts it back to 44.1, which is conversion 2.
- **xenoserver.** The same thing happens at 96 kHz, because the graph is pinned there for the Xone:96 (`51-xeno-audio.conf`).

## Where the mix reproduces the track: Mixxx is the bigger step

I checked this in the Mixxx source (`~/.local/src/mixxx-main/src/engine/enginebuffer.cpp`).

- Mixxx plays every track at **(track rate ÷ engine rate) × tempo**.
- With **keylock off**, which is how all your decks are set (`keylock 0`), that ratio goes through Mixxx's own **linear interpolation** (`EngineBufferScaleLinear`). This is far cruder than PipeWire's or Core Audio's resamplers. It softens the top end a little and adds small aliasing products.
- The engine runs at **48 kHz on the laptop** (both Mixxx installs, through PipeWire-JACK) and at **96 kHz on the server**. A 44.1 kHz track is therefore linearly interpolated *even at 0 % pitch*.
- With keylock on, the keylock engine does the stretching instead. Yours is set to `0`, which is SoundTouch, the lower-quality choice. Rubber Band is the better one.

So today the chain is:

| Step | Laptop | Server |
|---|---|---|
| Recording | 44.1 → 48 → 44.1 (good resampler) | not set up |
| Library file | 44.1 / 24-bit FLAC | the same |
| Mixxx engine | 44.1 → 48, **linear** | 44.1 → 96, **linear** |
| Out to the Xone | 48, no further conversion | 96, no further conversion |

The two clean conversions in the recording matter far less than the one linear conversion in Mixxx.

## One rate end to end: 44.1 kHz

Almost every source is 44.1 kHz: Spotify (Lossless too), CD rips and most stores. If the whole DJ path runs at 44.1, a track at 0 % pitch passes from the recording to the Xone **without a single conversion**. A linear interpolator stepping at exactly 1.0 lands on the original samples. Converting only happens when you actually move the pitch, and that kind of change is unavoidable with any method.

1. **Recording.** `pg record` forces the graph to 44.1 only while it records (`pw-metadata -n settings 0 clock.force-rate 44100`, then `0` afterwards). The result is a bit-exact copy of Spotify's output, on the laptop and on the server.
2. **Library.** Keep 44.1 kHz / 24-bit FLAC, as the Linux path already writes. On the Mac: set the output to 44.1 in Audio MIDI Setup and write 24-bit.
3. **Mixxx.** Set the sample rate to **44100** in Preferences → Sound Hardware, in both installs and on both machines.
4. **PipeWire.** Let the graph follow Mixxx: `default.clock.allowed-rates = [ 44100 48000 96000 ]` on both machines. Or, simpler for gigs: `gig-mode on` also sets `clock.force-rate 44100`, and `gig-mode off` clears it. Desktop audio, such as the browser at 48 kHz, is then resampled once by PipeWire, at high quality.
5. **Keylock.** If you use it, switch the keylock engine to **Rubber Band (finer)**. With keylock off nothing changes, because vinyl-style pitch is always linear in Mixxx.

**Open checks before changing anything:**
- The Xone:96 must offer 44.1 kHz over USB. I believe it does, but I have not checked it on the device.
- The DVS timecode (Traktor MK2) has to track at 44.1 kHz. That is standard, but test it once.
- The server's 96 kHz pin was a deliberate choice for the Xone, so changing it is your call.

## Correction (6 Dec): a low engine rate hurts as soon as you pitch

The 44.1 kHz plan above is right for **recording** and wrong for the **Mixxx engine**. When you beatmatch you nearly always move the pitch, and then Mixxx's linear interpolation runs at any engine rate. Two effects follow, computed for a 44.1 kHz track:

- **Top-end droop, at every engine rate:** about −0.4 dB at 5 kHz, −1.5 dB at 10 kHz, −3.4 dB at 15 kHz and −6.3 dB at 20 kHz. These are worst-case values, for a sample position halfway between two samples.
- **Aliasing, which depends on the engine rate:** linear interpolation leaves mirror images of the music above 22 kHz. A 10 kHz tone leaves one at 34.1 kHz.
  - At a **48 kHz** engine, that image folds back down to **13.9 kHz**, which is audible and not part of the music.
  - At **96 kHz** it stays at 34.1 kHz, which you can't hear.
  - At **44.1 kHz** the images fold straight into the audible band.

Higher engine rates have two more advantages:
- Effects like distortion and resonant filters alias less.
- With the same buffer size in frames, latency is half as long, which matters for DVS scratching.

**Revised plan:**
1. **Recording: 44.1 kHz, bit-exact** (`clock.force-rate 44100` while `pg record` runs). The file should equal the source.
2. **Mixxx engine: 96 kHz** on both machines. The server already runs at 96 kHz. The laptop's 48 kHz is the worst of the three options, because it gets the droop and the audible aliasing together. Its Mixxx can run at 96 kHz once the PipeWire graph allows 96000 and the Xone offers it. The Xone already runs at 96 kHz on the server.
3. **The droop at 0 % pitch remains.** Mixxx has no better non-keylock resampler. Fixing that would take a patch to Mixxx: a band-limited (sinc) scaler in place of `EngineBufferScaleLinear`.

## Traktor compared (research, 6 Dec)

**Traktor, keylock off (normal DJ pitch).** Native Instruments does not document which resampler Traktor uses. I found no published measurement of it either, so there is no evidence that Traktor is cleaner than Mixxx here. NI's own support article only covers keylock modes. ([NI: does Traktor change the sound](https://support.native-instruments.com/support/solutions/articles/69000879514-does-traktor-change-the-sound-of-my-tracks-))

**Traktor, keylock on.** Traktor uses zplane **élastique** (version 3 since Traktor 3.3). It is a commercial time-stretcher and generally rated above SoundTouch, which is Mixxx's keylock default in your config. Users on NI's forum still report smeared vocals and kicks since that switch, and the old Eco/HiQ choice is gone. ([NI forum: keylock quality](https://community.native-instruments.com/discussion/2423/traktor-pro-3-x-x-key-lock-audio-quality), [NI forum: fix the time-stretching](https://community.native-instruments.com/discussion/3920/fix-the-time-stretching-audio-algo-quality))

**Mixxx's side.**
- The dull sound when 44.1 kHz tracks play at 96 kHz is a known and confirmed issue. The developers call it "a known issue of our linear resampling". It is open as GitHub issue #10646 ([launchpad 1959055](https://bugs.launchpad.net/bugs/1959055)).
- The long-standing request for sinc interpolation with keylock off is issue #9328 ([launchpad 1775164](https://bugs.launchpad.net/bugs/1775164)).
- A **GSoC 2025 project built a libsamplerate sinc resampler** for this path, with three quality settings ([Mixxx blog](https://mixxx.org/news/2025-08-04-gsoc-2025-report-armaan-chowfin/)). Its PR #15005 was still **unmerged**. Your local `mixxx-main` build (commit c1413b1) contains only the linear, SoundTouch and Rubber Band scalers.
- Recording resampling (PR #15081) was merged.

**Bottom line.**
- With keylock **off**, nothing shows Traktor is better. Neither program publishes its method, and only Mixxx's is known to be linear.
- With keylock **on**, Traktor's élastique probably beats Mixxx's SoundTouch default. Mixxx's Rubber Band (finer) setting closes most of that gap, but that is not measured.
- Traktor runs only on macOS and Windows, so on the xenolaptop and the xenoserver it isn't an option.

**How to settle it with a test instead of opinions.** Play a 44.1 kHz sine sweep (20 Hz–20 kHz) at +3 % pitch and record the master output digitally.
- On Linux, use Mixxx's recorder.
- For Traktor on the Mac, use its own mix recorder.
- Then look at the spectrograms. Aliasing shows up as falling lines mirrored against the rising sweep, and droop shows up as a fading top end.
- Run it at 48 and 96 kHz in each program, with keylock off and on. It takes about half an hour and gives a definite answer.

**Mixxx path forward.** Build PR #15005 into `mixxx-dev` and compare it with the same sweep test. If it holds up, it fixes the linear-interpolation problem at its source.

## Traktor vs Pioneer (CDJ-3000 / rekordbox), research 6 Dec

**Pioneer CDJ-3000, the club standard.**
- Pioneer says the internal processing is "unified to 96 kHz/32-bit floating" for every format. Your 44.1 kHz FLACs are upsampled to 96 kHz before any pitch change, Master Tempo or EQ is applied ([Pioneer DJ announcement](https://www.pioneerdj.com/en-us/news/2020/cdj-3000-professional-dj-multi-player/), [DJ TechTools](https://djtechtools.com/2020/09/09/this-is-pioneer-djs-cdj-3000/)). That is the same idea as running Mixxx at 96 kHz. The difference is that Pioneer's upsampler is presumably a proper filter, though they don't say which one.
- Pioneer credits the 96 kHz engine with better Master Tempo and key shift. That is the maker's claim; I found no independent measurement ([MusicRadar review](https://musicradar.com/reviews/pioneer-dj-cdj-3000-review), [Digital DJ Tips](https://www.digitaldjtips.com/2020/09/pioneer-dj-cdj-3000-media-player-news/)).
- The CDJ-3000 plays up to 96 kHz/24-bit WAV, AIFF, FLAC and ALAC. MP3 and AAC are limited to 44.1/48 kHz.

**rekordbox (software).** Its keylock is called Master Tempo. No algorithm is published and no current blind test exists. Forum opinion splits:
- Some say Traktor's time-stretch is "generally regarded as better" than rekordbox's.
- Others say Traktor's keylock was unacceptable on techno but rekordbox was fine.

([NI forum thread](https://community.native-instruments.com/discussion/41727/why-does-my-keylock-sound-so-bad), [Digital DJ Tips head-to-head](https://www.digitaldjtips.com/2019/03/head-to-head-traktor-pro-3-vs-rekordbox-dj/))

**Comparison.**

| | Traktor Pro 4 | Pioneer CDJ-3000 | rekordbox (laptop) | Mixxx (yours) |
|---|---|---|---|---|
| Engine rate | your interface's rate | fixed 96 kHz, 32-bit float | your interface's rate | your setting (48 on the laptop, 96 on the server) |
| Pitch, keylock off | undocumented | undocumented, inside the 96 kHz engine | undocumented | linear interpolation (known to dull the sound) |
| Keylock | zplane élastique 3 | Master Tempo, undocumented | Master Tempo, undocumented | SoundTouch (your setting) or Rubber Band |
| Independent measurement | none found | none found | none found | the dulling is confirmed by its developers |
| Linux | no | n/a (hardware) | no | yes |

**What this means for you.**
- In the club, your files play on CDJ-3000s at 96 kHz with Pioneer's processing. Whatever you prepare at home, the booth does its own conversion.
- The cleanest chain from your side is the one already planned: a bit-exact 44.1 kHz / 24-bit FLAC in the library (no extra conversion when recording), plus a 96 kHz engine at home.
- Nothing published shows Traktor or rekordbox to be audibly cleaner than a well-set Mixxx. The sweep test, run on a CDJ-3000 as well (USB in, record the mixer's digital out), would settle it.

## His DDJ-FLX10 vs the club CDJ-3000 (6 Dec)

- The **DDJ-FLX10** is a controller. rekordbox or Serato on the computer does all the playback, pitching and keylock, and the FLX10 only supplies the sound card. Spec sources list that card as **24-bit/44.1 kHz** ([MusicRadar review](https://musicradar.com/reviews/pioneer-ddj-flx10-review)).
- With the FLX10, a pitched track is therefore processed at **44.1 kHz** by the software's undocumented resampler. At that rate, any artefacts from a cheap pitch method fall straight into the audible band.
- The **CDJ-3000** does the same job inside its own **96 kHz / 32-bit float** engine.
- At 0 % pitch both play the file untouched. When you beatmatch, the CDJ-3000 has more headroom on paper. Neither maker publishes its method, so only a recorded A/B test of the same track at, say, +3 % would show an audible difference.
