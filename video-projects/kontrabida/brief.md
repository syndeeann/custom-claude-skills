# KONTRABIDA — Bawat Sampal, May Dahilan: director's brief

- **Project:** kontrabida
- **Goal:** sample episodes for Shopee Drama's AI drama creator program (paid production contract). Judged on production quality, storyline and hook.
- **Deliverable:** 3 episodes, vertical 9:16, 30-90 s each (target 85-89 s), MP4 1080x1920, plus one high-resolution cover image, in a public Google Drive folder.
- **Audience:** Filipino viewers of microdramas on Shopee, Facebook Reels and TikTok.
- **Language:** Taglish dialogue. Burned-in captions added in the edit.
- **Style:** photoreal live action (owner: "every angle scene looks real"). Premium teleserye look: cinema camera, real skin, motivated light.
- **Story source:** the Claude Doc "KONTRABIDA" (approved premise, 2026-12-15). Production scripts: `script/001-003`.
- **Profile:** storyteller `shopee-drama`.

## Owner's standing rules (win over defaults)
1. Google Flow, model **Omni 1.2 Flash**, **1 output per generation**, every time.
2. Every image and clip is generated with its correct reference images attached (listed per clip in the prompt file).
3. **Character approval gate:** the owner approves every character reference before any clip is generated.
4. Generation is driven in the owner's own Google Chrome (Claude in Chrome), credit cost confirmed before the first generation and before each batch.
5. Nothing is posted or submitted until the owner has watched the finals and said yes.

## Model and generation plan
- **Model facts (checked 2026-12-15):** Omni 1.2 Flash makes 3-15 s clips in 1 s steps, 9:16 supported, native synced dialogue and multi-speaker audio, reference images (characters, products, style) and audio cues ([Google blog](https://blog.google/innovation-and-ai/technology/developers-tools/introducing-gemini-omni-1-2-flash/), [Let's Data Science](https://letsdatascience.com/news/google-launches-gemini-omni-12-flash-with-15-second-video-ch-678ef595)). Omni 1.1 retired in Flow on 5 Dec 2026.
- **Per clip:** reference-to-video (ingredients) with the character and location references. Clip length set per script (4-8 s).
- **Dialogue:** on-camera lines are generated natively in Flow, one speaker per clip where possible, listeners with lips closed. Each character has a fixed voice description (Look anchors) pasted into every clip where they speak.
- **Inner voice (REWIND scenes):** recorded separately in one consistent AI voice per character and laid in the edit; the speaker's lips stay closed on screen.
- **REWIND effect:** built in the edit (freeze, tape-rewind glitch, reverse 0.5 s of the previous clip, stamp). The same effect every episode.
- **Text:** none generated. Titles, "⏪ REWIND", money figures, the bank statement numbers and captions are overlays in the edit.

## Director's rules for every scene
- Frame 1 of each episode is the strongest image. No establishing shots.
- A new beat every 5-8 s; the audience always knows something a character doesn't (dramatic irony = anticipation).
- Cut on action and on looks: every cut answers or raises a question.
- Close-ups for secrets, wides for humiliation (the crowd sees it), over-the-shoulder for power.
- Vary angle and lens between neighbouring clips.
- Each episode ends on a held cliffhanger image of 4-6 s.

## Gates
1. Scripts (this step) → 2. Look bible and character references, owner approves characters → 3. Final QA → owner approval.

## Decisions log
- 2026-12-15: style photoreal; Omni 1.2 Flash; 1 output per generation; character approval before clips.
- 2026-12-15: Ep 3 flashback changed from "Liza swapped the glass" to "Liza only pretended to sip, recording Miguel with a brooch mic", so it matches the Ep 1 REWIND exactly.
- 2026-12-15: the marked glass is a gold-rim bridal glass (owner: a red ribbon was too obvious); the only gold-rimmed glass among plain crystal ones.
- 2026-12-15: prompts ready: 47 picture clips (255 s) + 6 voice passes (34 s) = 289 s, about 867 credits for one take each at Omni 1.2 Flash (15 credits per 5 s). Inner-voice/off-screen lines generated as separate voice passes so on-screen lips stay closed. Waiting for the owner's OK before generating.
- 2026-12-15 (owner): fix policy = edit first. Any clip issue is fixed in the edit (Jaiman/Etel: trim, reorder, SFX, grade, crop); regenerate only when it truly can't be fixed in the edit.
