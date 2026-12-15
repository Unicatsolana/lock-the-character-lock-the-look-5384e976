# Candidates — Lock the Character, Lock the Look

Gate: 1-1000 characters. Paid cutoff stated before building:
top 1 of about 15,664 entries.

40 candidates with distinct structures were drafted: numbered
pipeline, sound-early, QC-gate-first, shot-first, continuity-led,
checklist, identity-card, audio-lock, finish-led, template-led,
crossed with module variants and a distinct specificity
mechanism each. All stayed within 1000 characters. Scoring
followed judge order: character consistency, sound and lip-sync,
visual quality, reusability, clarity.

Top 12 entered a pairwise round-robin tournament, 66 pairs.
Winner C40 scored 97.6 and won 11/11 pairs. Runner-up C38
scored 89.0. The winner anchors one original character, Pip:
round face, amber eyes, teal bob with star clip on the left,
freckles left, mustard top, red scarf, head-to-body 1 to 3.5.
Reference sheet locks 4 views, 7 expressions, 4 poses. LoRA or
adapter trains on 25 crops, character reference weight 0.8.
Shot template slots anchors, action, place, camera, lighting,
flat 2D style, plus a negative list covering changed face,
hair, outfit, six fingers, text, morph, flicker. Continuity
holds seed, reference, adapter weight, wardrobe, props,
background; cuts land on action with matched eyeline, last
frame seeds the next shot, one change per re-roll. Sound locks
one voice profile, dialogue recorded once at -14 LUFS, lip-sync
phonemes, 0.3 second pauses, ambience and ducked music levels,
contact SFX. QC compares each shot against the sheet on face,
clip, outfit, palette, proportions, plus voice A/B sample;
failure re-rolls with seed plus one and reference raised.
Deflicker, inpaint, frame interpolation, upscale last, export
settings, and a four-line troubleshooting fix list close it.

Benchmark, concept level: Milo animation formula final ranked
320 of 3,573, score 0.604812, still 319 places from paid in a
field four times smaller. This winner packs more locked
defaults and explicit verification with fallback per character
of budget, fresh text throughout.

Honest distance: weak for paid. Top 1 of 15,664 needs winrate
about 0.95 or higher. Estimated winrate 0.60-0.75 gives rank
hundreds to low thousands, roughly 300-3,000 places from paid.
Best tournament entry goes in before the 19:00 WIB deadline
with the gap recorded.
