# Flow clip QA checklist

The full checklist, merged from the Kwento: Kilabot and TikTok Shop ads workflows. `flow_qa.py` does
part A by itself; part B is your own look at the sheets; part C turns failures into fixes.

## Contents
- A. Automatic checks (what `flow_qa.py` decides)
- B. Visual review (what you decide from the sheets)
- C. Judging warnings
- D. Fixing failures — cheapest fix first
- E. Verdict and report

---

## A. Automatic checks

**Problems — the clip or video fails:**

| Check | Clips mode | Run mode (assembled final) |
|---|---|---|
| Readable video, audio track present | ✓ | ✓ |
| Orientation / exact resolution / codecs | orientation | resolution + H.264/AAC |
| Black frames in the middle of a clip | ✓ (edges are a warning) | ✓ |
| Narrated clip with little or no speech heard | ✓ | ✓ |
| Speech runs into the last 0.3 s (line cut off) | ✓ | — |
| Same file twice / two clips that look identical | ✓ | ✓ |
| Clips missing, extra, repeated or out of order in the cut | — | ✓ |
| A segment's audio doesn't match its own source clip | — | ✓ |
| Voice-over out of sync (> profile `sync_ms`, 60 ms by default) | — | ✓ |
| Video and audio lengths differ by > 0.4 s | — | ✓ |
| Content shorter than profile `final.min_content_s` | — | ✓ |
| Repeated words in the script (see below) | ✓ | ✓ |
| A word or phrase **said twice in the audio** (`audio_repeats.py`) — strong match fails; weak match fails if the profile says `audio_repeat_weak_is_problem` | ✓ | ✓ (whole final) |

Repeated words (problems): the same word twice in a row ("ring ring", "papalapit nang papalapit"); a
content word twice in one clip's line ("Walang gumagalaw. Walang tumitingin."); the same two-word phrase
in two different clips. Warning: a content word in 3+ clips. Small Tagalog/English function words
(ang, ng, sa, na, ko, the, a …) are ignored; add more with the profile's `extra_stopwords`.

**Warnings — a judgment call (section C):** frozen picture, black frames at a clip edge, audio clipping,
total silence inside a line, speech much longer than the line (a failure when the profile sets `overrun_is_problem`, with `overrun_factor` / `overrun_slack_s`), speech heard in a clip that should be
silent, no lead-in before the first word, clip length outside the profile range, fps mismatch, file over
the size cap, script/clip count mismatch.

What the script cannot hear: the exact words. There is no speech recognition, so it catches missing,
cut, swapped and padded lines by timing and energy — not a single wrong word. When the user cares about
exact wording, say so in the report and suggest they listen to the flagged clips.

## B. Visual review

Read `check/qc_sheet.png` (frames from every clip, labelled with the clip number) and, when it exists,
`check/lip_sheet.png` (4 larger frames per clip that shows people, labelled N.1–N.4). Zoom in with a
second Read of individual frames (`check/qc_NNa.png`, `check/lip_NNk.png`) when a tile is too small to
judge. Work through the profile's checklist, which `qa.json → visual_review.checklist` repeats. The core
items, for every project:

1. **Right scene.** Each clip shows what its prompt asked for. With a script, compare with
   `expected_visuals`; without one, judge whether the clip is coherent and on-brief.
2. **No text.** No letters, subtitles, captions, watermarks or stray logos. Flow loves to draw signs,
   screens and labels — look at backgrounds too.
3. **Faces.** Natural, and the same from the first frame to the last — no melting, warping, extra eyes.
4. **Hands.** Five fingers, plausible grip, nothing fused through an object.
5. **Objects.** Keep their shape, colour and size; nothing morphs, appears or vanishes.
6. **Consistency across clips.** A recurring character keeps the same face, hair and clothes.
7. **No redundant clip.** No two clips are the same shot; order matches the story.
8. **Lip check — no dubbing.** In the lip sheet, compare the mouth across N.1–N.4. While a voice-over
   plays, only the person who is actually the speaker may move their lips, in sync. An off-screen
   narrator means nobody on screen moves their mouth. Mouth opening, closing or changing shape across
   the four frames = FAIL for that clip. A mouth that stays the same shape is fine.
9. **Project rules** from the profile — e.g. for product ads, the product must match the listing photo
   in every clip it appears; a wrong-looking product is a fail.

10. **Actions land.** A slap, throw, strike or hand-off visibly makes contact at its peak: the hand meets
    the face, the object leaves the hand from the vessel the prompt named. A gesture that stops short or
    passes by = FAIL for a clip whose point is that action.
11. **Prop continuity.** Every prop the clip uses is in place from the first frame, there is one of it, and
    its contents come from it (liquid from the glass, not from a hand). After a cut, it is in the same hand
    and state.
12. **Blocking.** Within a scene, characters keep their screen sides, eyelines meet across reverse shots,
    and exits continue in the same direction. A background that shifts mid-shot (trees, walls moving)
    counts as continuity, not style.
13. **Performance.** The visible behaviour matches the beat (held-in anger, shock, grief); a flat neutral
    face on a key line is a warning, and the edit or a voice pass may fix it.

**Review at three speeds.** Watch each clip at normal speed for story and natural motion, at half speed for
motion and continuity, and frame by frame through the key moments (contact, the cut points, any prop
hand-off). Frame sheets alone miss a slap that never lands.

**Severity decides the action.** Critical (wrong subject, broken key action, a second copy of a character,
major face drift) → fix in the edit if the bad part can be cut out, otherwise regenerate. Moderate
(distracting motion, wardrobe mismatch, a background shift) → fix in the edit. Minor (a small imperfection
that doesn't hurt the shot's job) → pass and note it.

Be honest about what frames can't show: motion between samples (a one-frame glitch, unnatural walking).
If something looks borderline, call it out as "check by watching" rather than passing it silently.

## C. Judging warnings

| Warning | Pass when | Otherwise |
|---|---|---|
| Frozen picture ≥ 2.5 s | it is a deliberate still shot (a product hero, a static wide) | trim or regenerate |
| Black frames at a clip edge | they will be trimmed in the edit | trim before assembling |
| Silence inside the line | the script has a deliberate pause there | a word was dropped → regenerate |
| Speech much longer than the line | the line is slow on purpose | Flow repeated or added words → regenerate |
| Speech in a clip that should be silent | it is ambient sound, not words | regenerate without voices |
| No lead-in before the first word | the first word sounds complete | regenerate with a half-second pause |
| Audio clipping | barely over, sounds clean | lower the gain when assembling |
| File over the size cap | — | re-encode at a lower bitrate |
| Clip length outside range | — | usually harmless; check the edit still fits |

Record how you judged each warning in the report.

## D. Fixing failures — cheapest fix first

Regenerating in Flow costs credits, so try free fixes first:

1. **Re-cut (free):** out of sync, audio doesn't match its clip, clips out of order, missing/extra clip
   in the cut → fix the cut list and re-assemble.
2. **Re-download (free):** same file twice, identical-looking clips → a download mix-up; fetch the right
   clip from the Flow project (identify it by its spoken line).
3. **Trim (free):** black/frozen frames, a glitch or a bad frame at a clip edge → trim it out, as long
   as no spoken word is cut and the video stays long enough.
4. **Rewrite the line (cheap):** repeated words → rewrite that clip's line with the same meaning and
   word count, then regenerate only that clip.
5. **Regenerate (costs credits):** line cut off or missing, garbled face or hands, morphing object or
   product, text in the picture, wrong scene, dubbing, a glitch in the middle of a clip → regenerate
   only that clip, with the prompt changed to prevent the failure, written as what should be there
   (a blank wall instead of a sign, "lips pressed together, eyes on the cup", the Style card pasted again,
   a shorter line for a cut-off line, a simpler hand action). Avoid negative wording such as "no text"
   or "no talking": generators often do the opposite.
   The same weakness is usually in other prompts too — fix the rule everywhere before generating more.

**Edit-only profiles** (`"fix_policy": "edit_only"`, e.g. kwento-kilabot — the owner does not want clips or videos
regenerated): skip step 5 and the "regenerate" cells of section C. Fix by editing, and name the edit in the report:

- **Repeated word/phrase in the audio** → cut the span `repeat_s`–`repeat_end_s` (from `qa.json → audio_repeats`) out of the clip, picture and sound together; if it sits at the clip's end, trim the end instead.
- **Bad picture for part of a clip** (text, garbled face/hands, wrong scene, moving mouth) → cover that span with clean picture from another clip while the narration keeps playing; cut it if it carries no words.
- **Dropped or cut-off line, whole clip unusable, no clean footage anywhere** → cannot be fixed by editing: report it as *unfixable without regeneration* and let the project decide (the owner's rule for Kwento: Kilabot is to log it failed and not post).

Re-run `flow_qa.py` after every fix. Stop after 2 fix rounds and report what still fails.

## E. Verdict and report

- **PASS** only when the automatic checks passed, every warning was judged acceptable, and the visual
  review found nothing. **FAIL** otherwise — a clip that failed QC is never described as ready.
- Fill in the "Visual review" line of `qa_report.md` (pass/fail and notes per clip) so the file is a
  complete record.
- Tell the user: overall verdict; each failing clip with what is wrong and the cheapest fix; warnings and
  how you judged them; what couldn't be checked (exact words, motion between frames).

---

## F. Edited ads and on-camera creator (UGC) videos

Added from the owner's corrections on a UGC ad. Use with the `ugc-ad` profile, or with any
profile when the video has a person speaking to camera and on-screen captions.

**F1. Voice must finish before the transition.** The last spoken word of every scene ends before the
cover, swipe or cut starts, with a short tail (about 0.2 s). Measure speech end per scene against the
transition start; speech under a transition is a FAIL. Fix by lengthening the scene or trimming the
transition, never by cutting the voice.

**F2. Exact wording.** The spoken line must match the approved line word for word, including small
words (e.g. "for monthly rental", not "monthly rental"). The script cannot hear words, so the report
must list a LISTEN LIST: scene, timestamp and the approved line for every price, phone number, brand
or product name, and every line that was fixed in an earlier round. Tell the owner to listen at those
timestamps. A dropped or wrong word cannot be edited in: regenerate the clip with the line spelled out.

**F3. Numbers and prices.** Prices and numbers are spoken as words, in the exact full form the owner specifies (see F3b), one clear take per price, and the on-screen text shows the same figure. A garbled or
rushed number is a FAIL and gets its own clip (one price per clip).

**F3b. Price pronunciation — read it exactly as the owner says it.** Prices are spoken in the full form the
owner specifies, never a shortened form that Flow or the checker guesses. Use the exact spoken forms in the profile's `price_pronunciation` (full cardinal numbers, e.g. one thousand nine hundred fifty); the unit ("pesos", "per day") follows the number. Shortened or clipped forms (for example "nineteen
fifty" for 1,950) fail, and so do garbled or rushed numbers. Never "correct" a price into a form the owner did not give;
if unsure how the owner wants a number said, ask. For each price on the listen list write the exact expected
spoken form (e.g. "1,950 -> one thousand nine hundred fifty pesos per day") and have the owner check it by ear,
because the script cannot hear it. On a fail, regenerate with the full spoken form written out in the prompt and
a line such as "She says each number in full, slowly and clearly, one word at a time."

**F4. Coined and brand words.** Invented or mixed words (e.g. "Unlimileage") are mispronounced by
generated voices. Flag any coined word in the script; the spoken form must be plain words ("unlimited
mileage"). On-screen text may keep the brand spelling.

**F5. Stutters and repeats.** Look for a word or phrase said twice, restarts and false starts
("monthly rent-- monthly rental"). Speech gaps inside one line (a pause of 0.25 s or more mid-line) are
suspects and go on the listen list. Fix by an audio-only cut at silence points when the picture is
unaffected (scene length shortens by the cut; the video is not cut); otherwise regenerate.

**F6. Captions and logo.** Caption text must be readable over the footage: orange or coloured text over
a similar-coloured outfit or background fails; use a solid pill with white text. Captions never overlap
the logo, the face or each other. The logo stays in palette.

**F7. Last frame.** The end card holds clean to the final frame: no stray swipe, panel or half-faded
element on the last frames.

**F8. Facts and identity.** Business details (names, prices, phone number, contact lines) match the
approved brief exactly and are never altered. The creator keeps the same face, hair and clothes as the
reference photo in every clip. Cut-away product shots show the right car/product for the line.

**F9. Fix ladder for edited ads.** Audio-only cut (free) → re-time the scene (free) → re-download the
right clip (free) → regenerate one clip with an amended prompt (credits). Never patch a missing word.
