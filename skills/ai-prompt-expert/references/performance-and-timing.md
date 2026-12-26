# Performance, timing and continuity

Read this before writing prompts for any clip where a person acts, speaks with feeling, handles a prop or
hits something. It covers what a tone label can't do: getting a performance, an action that lands, and
shots that cut together.

## 1. Direct behaviour, not emotion words

A label such as "angry", "sad", "emotional" or "dramatic" gives the generator nothing to film, so it
defaults to a neutral face and a flat read. Write the performance as a chain:

**emotion (for you) → the visible behaviour → when it happens → how it is framed.**

| Feeling | What the camera can see |
|---|---|
| Held-in anger | jaw set, slow controlled breath through the nose, hands still or gripping, voice low and level |
| Contempt | chin slightly raised, eyes travel down then up, a small exhale, a beat of silence before the line |
| Shock | movement interrupted, eyes widen, breath catches, a half-second freeze |
| Hurt or grief | gaze drops, shoulders draw in, lips press together, the voice thins on the last word |
| Fear hidden behind control | stillness, eyes flick to the door once, the hand tightens on an object |
| Resolve | a slow inhale, eyes lift and hold, the line is said quietly and evenly |

Rules:
- **One dominant performance action per clip.** One gesture or change, not several competing ones.
- **Time the reaction.** Say where the pause sits ("holds her gaze for a beat before speaking", "the
  breath catches on 'anak'"). A line that starts instantly reads as recited.
- **Voice is behaviour too.** On a speaking clip, describe the delivery physically: pitch (low, rising),
  volume (barely above a whisper, a sharp raised voice), pace (slow and measured, clipped), texture (a
  crack, a tremble, a held breath before the last word).
- **Match the beat.** The performance must fit the scene's place in the story: a villain mask in public,
  the truth in private.

## 2. A beat map for clips with a key action

Any clip whose point is a physical action (a slap, a throw, a strike, a fall, a hand-off) gets a timed
beat map inside the prompt, in four parts:

- **Start** (the pose before anything moves, and where every prop already is),
- **Build** (the wind-up or reach),
- **Peak** (the contact: what touches what, and the visible reaction of the object or body),
- **Settle** (where everything ends up, and the stillness after).

Write it with seconds, e.g. `0–1.5 s: …; 1.5–2 s: …; at 2 s the palm meets her cheek, her head turns
with the force and hair swings across her face; 2–4 s: …`. Timed spans aren't "then" sequences: they
describe one continuous take. Name the contact plainly, as a hit to be seen rather than implied, and give
the camera a reason to see it (framing that includes both the hand and the face at the moment of contact).

Motion intensity: say which level the clip is. **Subtle** (a glance, a breath), **moderate** (a walk, a
reach) or **high** (a strike, a run). Only one high-energy action per clip; everything else stays still.
Too many simultaneous movements read as noise and warp.

## 3. Props are where continuity breaks

- **A prop that will be used is in frame, in the right hand, from the first frame**: "she already holds
  a full wine glass by the stem in her right hand". A prop that appears mid-clip, or a liquid with no
  vessel, is the most common failure (wine pouring from a bare hand).
- **Say what the prop does and how its contents move**: "the wine leaves the rim of the glass in one arc".
- **One of each**: one glass, one envelope, one key. Say so when two would be plausible.
- Props that change state (a glass that shatters, a cheque torn in half) need the before state in the
  prompt and the after state checked in QA.

## 4. Reference roles

When a clip has several ingredients, give each one a job and limit it to that job: the character
reference sets the face and body only; the outfit reference sets the clothes only; the place reference
sets the room layout and light only; the prop reference sets that object only. A reference left without a
role leaks into everything (a place photo with a person in it adds a second person).

## 5. Screen direction and eyelines

Before writing a scene's clips, fix its blocking once and keep it for every clip of that scene:
- who stands screen-left and who screen-right, and where the camera sits (never crossing the line
  between the two characters unless a clip shows the move);
- where each character looks: if A looks screen-right at B, B looks screen-left at A in the reverse
  shot;
- which way a character exits, and the same direction in the next shot.

Put the blocking in the prompt as plain positions ("Celia on the left of frame facing right, Liza on the
right facing left") and add it to the clip's Review line so QA can check it.

## 6. Camera movement

One camera movement per clip, written as **type + direction + speed + where it stops**: "a slow push-in
toward Celia that stops at a medium close-up". Static is a valid choice, and usually the right one for
dialogue. Choose the move for what it does to the story: push-in for emphasis or a realisation, pull-out
to reveal context, tracking to follow a walk.

## 7. Precise words

Replace words a model can't picture:

| Vague | Precise |
|---|---|
| cinematic | the shot size, lens look, depth of field and light source |
| dramatic | low-key light from one side, deep shadow behind, a slow push-in |
| emotional, intense | the visible behaviour from section 1 |
| naturally | the steps: two measured steps, a weight shift, a pause |
| beautiful | the light quality and the textures that make it so |

If you can't picture the instruction yourself, the model won't either.

## 8. Every shot has a job

For each clip, the Review line should say what the shot does for the story: establish the place, show the
action, show the reaction, reveal information. A scene usually needs all three of establish, action and
reaction: an action with no reaction shot leaves its meaning unfelt.
