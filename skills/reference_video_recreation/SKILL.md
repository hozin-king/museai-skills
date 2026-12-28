# Reference Video Recreation

## Inspect the reference before building anything

- Open the reference the user pointed at and watch it through before making the first version. A loose version built from the concept alone reads as a miss when the user asked for one exactly like the example.

- Capture frames from the start, middle and end, plus every scene change. Note what a sampled frame cannot prove, such as the exact transition or the first second of movement, instead of guessing it.

- Listen for whether the reference has narration, music or sound effects, and how the voice sounds. A silent version of a narrated reference fails on arrival, so treat the audio track as part of the request.

- Record the measurable facts in a short match spec before building. Cover aspect ratio, duration, layout zones as fractions of frame height, colours, type sizes and weights, on screen text, caption style and placement, scene order, timing per scene, movement and transitions, and the safe area the platform interface covers.

## Build to the spec, narration first

- When the reference is narrated, write the script to its duration and scene timing first, then build the visuals around it. Synthesize the voice with [Spoken Audio](/opt/muse/skills/spoken-audio/SKILL.md) and check the rendered length before timing captions to it.

- Fit the scene to the narration, never the narration to the scene by force. Speeding a voice up or raising its pitch with an expression preset to hit a fixed scene length is what makes it sound stiff, so shorten the script, leave breathing pauses between short sentences, or lengthen the scene instead.

- Match structure, pacing and style with original assets, wording and branding. Say plainly which parts will still differ, such as the creator voice, logo and exact words, before or as you deliver rather than after the user spots them.

- Animate more than the camera. A slow zoom on a still image is the weakest match, so add the movement the reference actually uses, such as a highlight moving between elements, captions changing per phrase, glow or scale changes, and an end card.

- When AI video generation reports that it is unavailable for the account or region as a lasting restriction, do not repeat the same call hoping for a different result. Switch in the same turn to the still image plus animation route, matching the reference audio, and name it honestly as a different kind of video.

- Render with `/usr/bin/ffmpeg` through `muse.exec` when composing frames, captions and audio locally. Give each version a new file name so an earlier message keeps playing the version it showed.

## Verify against the reference before delivering

- Probe the finished file with `/usr/bin/ffprobe` through `muse.exec` and confirm duration, dimensions and that an audio stream is present when the reference has sound.

- Extract frames from your version at the same moments as the reference frames and compare them side by side against the match spec. Fix the largest visible difference before delivering instead of sending a version you already know is far off.

- Check that captions land on the spoken phrases they belong to and that no text sits under the platform interface safe area.

- Recheck the user's latest stated choice of voice, format and look before delivering a version that rendered while the conversation moved on. A parallel render finished with an earlier choice arrives already wrong, and swapping the voice after delivery is a repair the user should not have to ask for.

- Never present a concept-only cut, or a silent cut of a narrated reference, as close to the reference.

## Handle a correction

- Agree with the specific thing the user caught, such as missing sound or movement that is only a zoom, and fix that thing first in the next version.

- Ask which second or element feels most different only when the mismatch is not already obvious from your own frame comparison. Do not make the user do the inspection you can do yourself.

- Keep the match spec and reuse it across versions so each revision closes a named gap instead of starting over.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [Instagram](https://www.instagram.com/) for opening a reference reel the user linked. Carry the exact URL the user gave into `browser.browse` and verify layout, scene order, captions and audio there before building.

## Alternatives for better results

- Ask the user for the reference file itself when a link will not play or cannot be scrubbed. A local file allows exact frame extraction and timing.

- Offer a cover frame and posting caption only after the user accepts the video itself. Packaging an unapproved version repeats the miss.
