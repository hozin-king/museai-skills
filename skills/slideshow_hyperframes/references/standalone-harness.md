# Standalone HyperFrames Slideshow Harness

## 1. Why this exists — interim workaround

A **temporary workaround** for standalone demos opened via the bare player bundle, not the blessed authoring model. The durable solution is engine-hosted: a future slideshow mode of `preview` / studio present mode will host the composition over the real engine, drive seek-timelines frame-by-frame, own the gesture frame, and read the island from the composition. When that ships, most of this collapses.

Until then, work around three facts:

1. The composition must expose a seekable `window.__timelines.root` timeline. Anything outside that seek path (Three.js loops, imperative entrance effects) must be self-driving.
2. `<hyperframes-slideshow>` reads the slideshow island from its **own innerHTML** (the wrapper element), not from the composition the player loads. The island must be duplicated into the wrapper.
3. The composition runs in the player's **iframe**; keypresses and pointer events land on the **parent page**. Wrapper-owned SFX/global audio lives in the parent, where the activation token is reliable. Normal slide media stays in the composition and is stopped by the slideshow player on slide exit.

## 2. The parent wrapper

For user-facing projects the wrapper is root `index.html` (opening the project runs the deck), raw composition at e.g. `composition/index.html`. Repo examples may call it `demo.html` — not the preferred handoff name.

```html
<!doctype html><html lang="en"><head>
    <meta charset="UTF-8" /><meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>My Deck — Slideshow Demo</title>
    <!-- Both global bundles register the custom elements; no import map needed. -->
    <script src="../../../packages/player/dist/hyperframes-player.global.js"></script>
    <script src="../../../packages/player/dist/slideshow/hyperframes-slideshow.global.js"></script>
    <style>*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
      html,body{width:100%;height:100%;overflow:hidden;background:#111}</style>
  </head><body>
    <!-- tabindex="0" is critical: the element binds keydown (ArrowLeft/Right,
         Space, Backspace) to itself and cannot receive focus without it. -->
    <hyperframes-slideshow tabindex="0"
      style="display: block; position: relative; width: 100vw; height: 100vh">
      <hyperframes-player interactive
        style="position: absolute; inset: 0" src="composition/index.html"></hyperframes-player>

      <!-- DUPLICATED ISLAND — keep in sync with the composition's island.
           Update this copy whenever slides/fragments/hotspots/sequences change. -->
      <script type="application/hyperframes-slideshow+json">
        {
          "slides": [
            { "sceneId": "scene-one", "notes": "..." },
            { "sceneId": "scene-two", "notes": "...", "fragments": [8.3, 8.6] }
          ],
          "slideSequences": [
            { "id": "branch-one", "label": "Branch label",
              "slides": [{ "sceneId": "branch-scene", "notes": "..." }] }
          ]
        }
      </script>
    </hyperframes-slideshow>
    <!-- The built-in nav capsule renders Present; do not add a wrapper button.
         Parent audio player goes here — see §6. -->
  </body>
</html>
```

`interactive` is required with clickable content or media controls; without it the player shell disables iframe pointer events and clicks read as play/pause toggles.

### Per-slide `autoplay`

`"autoplay": true` on a slide plays that slide's first `<video>` from the start when the presenter lands on it. The slideshow still holds — it never auto-advances; the presenter clicks Next when ready. Use it only when the video **is** the slide's primary content and its natural end is the cue to advance (cold-open promo, demo clip). Do not use it for background/ambient loops or footage the presenter talks over; those start on the presenter's own cue via `interactive`. One autoplay clip per slide.

```json
{ "sceneId": "cold-open", "autoplay": true, "notes": "Promo plays on enter; click Next when it ends." }
```

### Presenter media, visualizers, notes (code in detail file)

- **Media bridge:** presenter/audience syncs slide position over `BroadcastChannel("hf-slideshow:" + location.pathname)`. If the presenter will play/pause/seek/mute/rate composition media, mirror those **native media events** on the same channel; the element is the source of truth, never a custom button's state. Publish only from presenter mode — audience muted-autoplay must not flow back and mute the presenter. The channel carries no user activation into the audience window: try playback **muted first** there; if `media.play()` still rejects (while `currentTime` updates are accepted), stop chasing `timeupdate`, show an audience unlock control ("Enable audience media"), store the play intent, and retry after a click/key there.
- **Visualizers** (waveform, beat-grid, canvas, timeline): drive state from native events + `media.currentTime`, so native/custom controls, presenter sync, slide-exit cleanup, and mute share one path. No `requestAnimationFrame` in compositions for media sync (lint rejects wall-clock loops); prefer `requestVideoFrameCallback()`, falling back to `timeupdate`/seek events. Use a dedicated marker (`data-media-sync-wired`); one `data-wired` flag for both "DOM rendered" and "listeners attached" makes pre-rendered HTML skip listener setup.
- **Notes:** the shared presenter already renders an editable textarea stored in `localStorage` — add no deck-specific editor when it is available. A custom wrapper must use the detail file's exact contract: prefix `hf-slideshow:presenter-notes:v1:`, deck key from `notes-storage-key="stable-deck-id"` if the deck has a stable id else `origin+pathname|document.title|resolved player src`, per-slide key `JSON.stringify([deckKey, sequenceId, slideIndex, sceneId])`. Clearing saves `""`, never removes the value (a presenter may blank a manifest note on purpose).

Full code: `standalone-presenter-media.md`.

## 3. Playhead-driven scene visibility

A `root` GSAP timeline on the composition's own clock drives scenes: the controller reads `window.__timelines.root.time()` in `onUpdate` and shows only the active scene. Scene backgrounds are `transparent` if a Three.js canvas sits behind them; body/html + inline `background` set the fill.

**Converted source pages:** preserve the original's design, motion language, interaction/media behavior, and presentation affordances. Port widgets exactly where practical — custom canvas players, waveform/timeline decorations, expanding rings, playheads, hover states, wiring are source material, not polish. Audit atypical movement (scroll-scrubbed cameras, parallax, pinned/horizontal sections, snapping, translated/scaled world layers, zoom-to-element): extract scroll's progress stops, easing, and camera/focus states and re-host them on slideshow navigation via timeline positions, fragments, or harness hooks. Never recreate literal page-scroll in a slide; translate it into camera travel/zoom between focus areas. A mechanic recurring across decks belongs in the player or this harness, not a copied one-off.

**Navigation camera transitions:** navigation seeks straight to each hold frame, bypassing in-timeline interpolation, so correct camera positions still jump. Add a standalone transition for manual changes only (direct-open/presenter UI; never for rendered video, which must be correct on a single-frame seek): `#world` gets `transform-origin: 0 0` and a 760 ms `cubic-bezier(0.22, 1, 0.36, 1)` transform transition, disabled via `hf-camera-static` during measurement, load, resize, and validation seeks; animate only on a slide-index change with playhead jump > 1.2 s when the wrapper set `iframe.contentWindow.__hfCameraTransitionsEnabled = true`. Code: `standalone-camera-threejs.md`.

**Fonts:** resolve source font variables before validation. Lint accepts concrete generic stacks (`system-ui, sans-serif`, `ui-monospace, monospace`) or real `@font-face` declarations pointing at local files; it does not accept `font-family: var(--f-body)` / `var(--f-mono)` as render-safe.

```html
<!-- In the composition -->
<style>
  .scene-frame { position:absolute; top:0; left:0; width:1920px; height:1080px;
    overflow:hidden; opacity:0; visibility:hidden; pointer-events:none; }
    /* opacity:0 alone still blocks clicks; inactive scenes must not swallow events */
</style>
<!-- First scene's elements carry their final non-hidden state
     (content-visible-at-rest); controller calls updateVisibility(0) on load.
     With Three.js behind: background:transparent, canvas + body supply fill. -->
<div id="scene-cover" class="scene-frame clip" data-composition-id="cover"
     data-start="0" data-duration="9" style="background: transparent"><!-- ... --></div>
<div id="scene-problem" class="scene-frame clip" data-composition-id="problem"
     data-start="9" data-duration="9" style="background: transparent"><!-- ... --></div>
<script>
  window.__timelines = window.__timelines || {};
  var tl = gsap.timeline({ paused: true });
  tl.to({}, { duration: 108 }); // full duration = seekable range; use your total
  window.__timelines["root"] = tl;
</script>
<script>
  (function () {
    var scenes = [ { id:"scene-cover", start:0, end:9 },   // every scene,
                   { id:"scene-problem", start:9, end:18 } ]; // incl. branch
    var lastActiveId = null;
    function updateVisibility(t) {
      scenes.forEach(function (s) {
        var el = document.getElementById(s.id); if (!el) return;
        var active = t >= s.start && t < s.end;
        el.style.opacity = active ? "1" : "0";
        el.style.visibility = active ? "visible" : "hidden";
        el.style.pointerEvents = active ? "auto" : "none";
        if (active && lastActiveId !== s.id) { lastActiveId = s.id; fireEntrance(el); }
      }); // fragment reveals here — see §4
    }
    window.__hfSetTime = updateVisibility;
    updateVisibility(0); // first slide immediately, no blank on load
    var root = window.__timelines["root"];
    if (root) root.eventCallback("onUpdate", function () { updateVisibility(root.time()); });
  })();
</script>
```

## 4. Imperative entrances and fragments

Seek-timeline tweens never fire without the engine, so fire imperative `gsap.from()` on scene activation (GSAP's own ticker, playhead-independent). Fragments reveal on first playhead-crossing of their hold-time; bunch hold-times within 300–500 ms of scene start so ArrowRight presses feel snappy. Fragment items start `opacity: 0` in CSS; entrances do not touch them before crossing.

```js
function fireEntrance(sceneEl) {
  var els = sceneEl.querySelectorAll("[data-anim]"); // eyebrows, headlines, cards
  if (els.length) gsap.from(els, { opacity:0, y:28, duration:0.4, stagger:0.07,
    ease:"power2.out", overwrite:true }); // overwrite: rapid slide changes
}
var fragments = [ { time:9.3, id:"prob-item1", revealed:false },  // absolute
                  { time:9.6, id:"prob-item2", revealed:false } ]; // timeline secs
function revealFragment(id) {
  var el = document.getElementById(id);
  if (el) gsap.fromTo(el, { opacity:0, x:-24 },
    { opacity:1, x:0, duration:0.35, ease:"power2.out", overwrite:true });
}
// Inside updateVisibility(t):
fragments.forEach(function (f) {
  if (!f.revealed && t >= f.time) { f.revealed = true; revealFragment(f.id); }
});
// On that scene's re-entry, reset (check before lastActiveId is updated):
if (active && lastActiveId !== s.id && s.id === "scene-problem")
  fragments.forEach(function (f) { f.revealed = false;
    var el = document.getElementById(f.id);
    if (el) gsap.set(el, { opacity:0, clearProps:"transform" }); });
```

## 5. Scenes bootstrap postMessage

`<hyperframes-slideshow>` needs each scene's range to map `sceneId` to a playhead position; the composition (not the wrapper) posts it after load. Include **every** scene, main-line and branch (branch last, absent from the island's main `slides`) — an omitted scene cannot be seeked to, so its hotspot lands blank.

```js
(function () {
  var FPS = 30, totalSeconds = 108; // match composition data-duration
  var scenes = [ { id:"cover", start:0, duration:9 },      // id = data-composition-id
                 { id:"problem", start:9, duration:9 },
                 { id:"solution", start:18, duration:9 },
                 { id:"market-sizing", start:99, duration:9 } ]; // branch
  function postTimeline() { parent.postMessage({ source:"hf-preview", type:"timeline",
    durationInFrames: totalSeconds * FPS, scenes: scenes }, "*"); }
  if (document.readyState === "complete") setTimeout(postTimeline, 300);
  else window.addEventListener("load", function () { setTimeout(postTimeline, 300); });
})(); // ~300 ms delay lets the parent frame settle
```

## 6. Audio/SFX — parent-owned, built-in mute

Wrapper SFX lives in the parent: browsers enforce user activation for `AudioContext`/`play()`, an unclicked iframe is often autoplay-blocked, and keypresses land on the parent. Slide media stays in the composition — the player stops it on slide/sequence changes via `hyperframes-player.stopMedia()` (iframe `<video>`/`<audio>`, runtime WebAudio, parent proxies); same-slide fragments do not stop it, global parent audio (`audio-src`) is left alone. Do not hand-roll per-slide cleanup.

Copied `<video>`/`<audio>` with a `src` must be timed: `data-start`, `data-duration`, `controls playsinline preload="metadata"`, `data-has-audio="true"` only when audible (muted loops omit it); never `preload="none"`. Iframe media is in the iframe's DOM realm — parent code must not use its own `el instanceof HTMLMediaElement` (fails, leaves videos audible); use `el.ownerDocument.defaultView.HTMLMediaElement` or a tag/duck-type guard before `muted`/`pause()`.

**Mute:** the `sound` attribute on `<hyperframes-slideshow>` renders a speaker button as the leftmost nav-capsule item (ghost-button styling); without it, no control. Never add a composition mute button (old `#sfx-mute` removed). The component tracks `muted` (default `false`, getter exposed), reflects `data-hf-muted` on the host, mutes child player media + top-level page media, and dispatches `CustomEvent("hf-sound", { detail:{muted}, bubbles:true, composed:true })` per toggle — browser-check every composition media element reports `muted: true` after clicking. `new Audio(...)` clips are not in the DOM, so mirror the event onto each clip and gate playback:

```js
var muted = false, slideshow = document.querySelector("hyperframes-slideshow");
if (slideshow) slideshow.addEventListener("hf-sound", function (e) {
  muted = e.detail && e.detail.muted === true;
  Object.keys(clips).forEach(function (n) { clips[n].muted = muted; });
}); // message handler: if (muted) return;
```

**Cues:** the composition posts unconditionally, never tracking mute; the parent gates. Names: `advance` (next main-line), `back` (return from branch), `branch-enter`, `fragment`.

```js
function playSfx(name) { try { parent.postMessage({ type:"hf-sfx", name:name }, "*"); } catch (e) {} }
```

The parent player preloads clips (`advance` 0.45; others 0.4; `preload="auto"`), unlocks on first parent keydown/pointerdown/click by priming each (play muted, pause, reset, restore volume), and per `hf-sfx` — if unmuted and unlocked — resets `currentTime` to 0 and plays. Full code: `standalone-audio-sfx.md`.

**Sourcing:** `npx hyperframes media-use resolve --type sfx --intent "<whoosh | click | transition>" --project .` (Openverse CC0/CC BY, bundled offline; CC BY credits in `CREDITS.md` beside the files); copy to local `sfx/` next to the wrapper, reference relatively. Never fetch at render time (determinism forbids runtime network); pre-download and commit.

## 7. Three.js (optional)

Ambient 3D behind slides: **own rAF loop**, never the seek timeline; **one persistent canvas**, updated in place per scene; **guarded renderer** — try/catch once, silence `console.error` during creation, restore in `finally`; on failure hide the canvas, expose no-op stubs, start no loop (WebGL may be unavailable in software-GL/CI); canvas fixed `z-index:0`, `pointer-events:none`, frames `z-index:1` with `background:transparent`, radial scrim on the text container (not the frame) for legibility; **`window.__threeApplyMood(sceneKey)`** hook for the controller to switch colors/sub-objects/clear color per scene. Full setup + scrim CSS: `standalone-camera-threejs.md`.

## 8. Foot-gun checklist

| Failure (symptom) | Fix |
| --- | --- |
| Island not duplicated in wrapper — no slideshow chrome, counter, or prev/next | Copy the island `<script>` verbatim into `<hyperframes-slideshow>` in the wrapper (§2) |
| Wrapper SFX in the iframe — click/transition sounds silent | SFX + unlock in the parent; post `{type:'hf-sfx',name}` from the composition (§6) |
| No self-clock in composition — scenes stacked / wrong slide at load | Root timeline + `onUpdate` visibility controller (§3) |
| Content `opacity:0` with no engine — blank slides, `[data-anim]` invisible at rest | `updateVisibility(0)` synchronously on load (§3) |
| Keydown bound without focus — ArrowLeft/Right dead | `tabindex="0"` on `<hyperframes-slideshow>` (§2) |
| Opaque scene background — Three.js canvas never visible | `background: transparent` on `.scene-frame`; fill on the scrim (§7) |
| WebGL creation spams headless console — error noise, rAF starts anyway | Silence `console.error` during creation, restore in `finally`, guard loop on `renderer !== null` (§7) |
| Branch scene missing from manifest — hotspot navigates to a blank slide | Every scene, main + branch, in the `postTimeline()` `scenes` array (§5) |
| Bright 3D/content in nav-capsule zone — element bleeds behind/beside the nav pill | Keep the bottom-right ~360×140 px clear; background-matching gradient overlay on bright-corner slides |
| Visualizer on its own timer — canvas/playhead drifts from video and native controls | Drive from media events + `media.currentTime`, no independent clock (§2) |
| One `data-wired` flag, two meanings — pre-rendered timeline HTML skips media listeners | Separate markers: `data-timeline-rendered`, `data-media-sync-wired` (§2) |
| Presenter media not bridged — audience follows slides, not play/pause/seek/mute | Mirror native media events over the deck `BroadcastChannel` (§2) |
| Remote play blocked in audience window — audience time jumps, video never plays | Muted playback first; on rejection show unlock button, stop chasing `timeupdate` (§2) |
| Audience muted autoplay publishes back — presenter audio starts, then mutes/cuts out | Publish media events only from presenter mode (§2) |
| Copied media lacks timing — lint errors; preview/render diverge | `data-start`/`data-duration`, `data-has-audio="true"` when audible, no `preload="none"` (§6) |
| Source font CSS variables kept — StaticGuard font-family contract errors | Concrete render-safe stacks or local `@font-face` (§3) |
| Converted scroll/camera source jumps — focal points right, manual navigation snaps | Standalone camera transition; off for measurement/load/resize/validation (§3) |

## Detail Files

All in this folder (`references/` under the skill root):

- `standalone-presenter-media.md` — full media-bridge code (BroadcastChannel sync, muted-first audience playback, unlock retry), visualizer wiring, exact notes `localStorage` contract. Open with `muse.read` for interactive-media sync, a custom visualizer, or a wrapper without shared presenter chrome.
- `standalone-camera-threejs.md` — navigation-camera transition code; complete Three.js backdrop (guarded renderer, mood hook, rAF loop, scrim CSS). Open with `muse.read` when converting a scroll/camera source or adding 3D behind slides.
- `standalone-audio-sfx.md` — full parent SFX player (preload/volumes, unlock priming, mute gating, `hf-sfx` handler). Open with `muse.read` when wiring wrapper-owned sounds.
