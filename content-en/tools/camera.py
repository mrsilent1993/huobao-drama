"""Camera grammar for Muse, English-market POV channel (07/12/2026).

Ported from content/tools/may_quay.py (branch claude/focused-hypatia-lm855k), which distilled the 424 techniques
of melies.co/cinematic-techniques. Changes for this channel: no named host character, so every rule speaks of
"the subject" / "the figure"; comic rules (snap zoom, eating punchline) removed; added lateral truck, top-down,
hands-POV and scale-reveal rules for the second-person "you are there" format.

Usage: `rules(camera_desc, night=False, far_crowd=False, max_rules=4)` reads the clip's camera description,
detects movement / light / atmosphere by keyword and returns the matching "done right" sentences.
One movement first, then one light, then atmosphere; at most `max_rules` sentences so the prompt stays lean.
"""
import re

# ── Camera movement ──
CRANE = ("Crane move, done right: a real physical rise with a slight backward boom, one continuous slow ascent of about "
         "6 seconds; keep one foreground anchor in frame at the start (a stone edge, a rope, a shoulder) so the "
         "parallax proves the height; the subject stays the same and simply grows smaller; never fake it with a "
         "tilt-up, a zoom-out or a cut to a wide shot. This overrides any handheld note.")
CRANE_DOWN = ("Crane down, done right: start high and wide, then one continuous, steady descent (never a dive or a "
              "swoop) with a wall or the ground sliding past as foreground parallax, settling into a human-scale frame; "
              "the world collapses from map to person; no cut, no zoom. This overrides any handheld note.")
PULL = ("Pull-back, done right: the camera physically travels backward with foreground parallax, revealing things that "
        "were outside the frame; not a zoom-out, no cut.")
AERIAL = ("Aerial, done right: the camera stays high and flies slowly and level, horizon stable, the land reads like a "
          "map, people are only small specks, scale first; no snap zoom, never dive down into the scene. "
          "This overrides any handheld note.")
PUSH = ("Push-in, done right: the camera physically moves closer, slow and steady over about 6 seconds, true "
        "parallax; not a zoom, no cut.")
TRUCK = ("Lateral truck, done right: the camera slides sideways at a constant slow speed, parallel to the action, "
         "foreground passing faster than background; level horizon, no pan, no cut.")
FOLLOW = ("Follow shot, done right: the camera trails behind the subject at a fixed distance, the back of the head or "
          "the load in the near frame, the world opening ahead; steady, human walking pace.")
STEADI = ("Steadicam walk, done right: the camera floats forward at a real human gait through the place, smooth, no "
          "footfall shake, no handheld tremor, no weightless drift; foreground, midground and background each have "
          "their own small action at the same time, never extras who only stand there.")
HANDS = ("First-person view, done right: eye-height camera, only the viewer's own forearms and hands enter the "
         "bottom of the frame doing one simple task, period-correct skin, sleeves and tools; the head turns slowly, "
         "never a shaky GoPro look, never a full body.")
TOPDOWN = ("Top-down, done right: camera looking straight down, locked or drifting very slowly, the pattern of people, "
           "tools and materials reads like a diagram; no rotation.")
RACK = ("Rack focus, done right: locked camera, no zoom; focus pulls over about two seconds from one named plane to the "
        "other, one plane going soft as the other comes sharp; nothing morphs.")
LOW = ("Low angle, done right: camera only slightly below eye height, tilted up, sky in frame, the structure or figure "
       "monumental; never a worm's-eye view of feet or nostrils.")
ESTABLISH = ("Establishing wide, done right: place, time of day and who is where read in one frame; only a small "
             "living motion (smoke, water, wind, distant workers); no touring, not a postcard.")
TIMELAPSE = ("Time-lapse, done right: the camera and the geography stay fixed, only light, cloud shadows and the "
             "flowing lines of tiny people move; no camera shake, no morphing buildings. This overrides any handheld note.")
INSERT = ("Insert, done right: a tight, real-scale close view of the one object that matters, sharp, everything "
          "else soft; the object keeps its shape, nothing morphs.")
SCALE = ("Scale reveal, done right: start on a human-size detail, then let the camera travel so the giant structure "
         "behind it is revealed in one continuous move; keep one person in frame as the size reference.")

# ── Light (one per clip) ──
GOLDEN = ("Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high "
          "midday sun, never an orange-tinted noon.")
BLUE = ("Night light: blue hour, deep cobalt sky still glowing near the horizon, warm torches and fires already lit "
        "against it, so every shape stays readable; no sun disk, never a pitch-black sky.")
HARSH = ("Hard desert sun: high sun, short dark shadows, bright bleached stone, heat shimmer near the ground; exposure "
         "holds the highlights, skin keeps its colour.")
CANDLE = ("Small-flame light, where a lamp or candle is the key: about 1800K, rapid falloff, corners dark, natural "
          "flicker; no electric fill.")
LOWKEY = ("Low-key firelight: most of the frame in deep designed shadow, one warm pool of light from a named flame, "
          "fast falloff, faces modelled, eyes alive with a small catchlight; not underexposure.")
SILHOUETTE = ("Silhouette, done right: the figure dark against a brighter sky or fire, limbs separated so the outline "
              "reads, no face detail needed.")
DAPPLED = ("Dappled light: sun through real leaves or a reed awning overhead, irregular patches moving gently on "
           "faces and clothes.")
RAYS = ("Light beams only where there is a real source and real haze: every shaft comes from a door, a gap, a torch or "
        "the sun, and bodies interrupt it; no floating glowing stripes.")

# ── Atmosphere ──
FAR_CROWD = ("Crowds far away are softened by dust, haze and distance: figures read as small soft silhouettes, "
             "nothing sharp far away, no faces in the crowd.")
DUST = ("Dust only from a visible cause (dragged sledges, feet, wind over sand), lit from the side or behind so the "
        "volume shows; faces stay clean.")
MIST = ("Mist: light, two or three paler layers drifting slowly, the subject always clear and readable; never a "
        "white wall that hides it.")
SMOKE = ("Smoke only from a visible source (fire, torch, oven, kiln), lit from the side or behind so the volume shows; "
         "faces stay clean.")
STEAM = ("Steam: white vapour rising from a named hot pot, bread oven or cooked food, backlit so it shows, thinning "
         "as it rises.")
EMBERS = ("Embers: a few glowing orange sparks drifting up from the named fire against a dark surround, short "
          "trajectories, never a blizzard of sparks.")
RAIN = ("Rain, done right: drops backlit so they read as silver streaks, ground wet and reflecting the light, "
        "drops the right size.")
WATER = ("Water, done right: real river current and wake around the hull, reflections that move with the boat, "
         "no glassy frozen surface.")


def _has(t, *words):
    return any(re.search(w, t) for w in words)


def rules(desc, night=False, far_crowd=False, max_rules=4):
    """Return the rule sentences that fit one clip. desc: camera/timeline description (English)."""
    t = desc.lower()
    move, light, air = [], [], []
    for ok, r in [
        (_has(t, r"steadicam"), STEADI),
        (_has(t, r"first-person", r"\bpov hands", r"your hands", r"own hands"), HANDS),
        (_has(t, r"crane down", r"cranes down"), CRANE_DOWN),
        (_has(t, r"crane up", r"crane move", r"slow crane", r"camera rises", r"rises (slowly|fast|very)",
              r"pull-?back and ris"), CRANE),
        (_has(t, r"aerial", r"drone", r"bird'?s-eye"), AERIAL),
        (_has(t, r"top-down", r"overhead looking straight down"), TOPDOWN),
        (_has(t, r"scale reveal"), SCALE),
        (_has(t, r"pull-?back", r"pulls back"), PULL),
        (_has(t, r"dolly in", r"push-?in", r"pushes in", r"slowly closer"), PUSH),
        (_has(t, r"truck", r"slides sideways", r"lateral"), TRUCK),
        (_has(t, r"follow(s|ing)? (shot|behind)"), FOLLOW),
        (_has(t, r"rack focus", r"focus (pulls|shifts|racks)"), RACK),
        (_has(t, r"low angle", r"from below"), LOW),
        (_has(t, r"establishing", r"extreme long shot"), ESTABLISH),
    ]:
        if ok and len(move) < 2 and not (r is PULL and CRANE in move):
            move.append(r)
    if _has(t, r"time-?lapse"):
        move.append(TIMELAPSE)
    if _has(t, r"\binsert\b", r"macro", r"extreme close-up of"):
        move.append(INSERT)
    for ok, r in [
        (_has(t, r"golden", r"sunrise", r"sunset", r"dawn"), GOLDEN),
        (night, BLUE),
        (_has(t, r"midday", r"noon", r"harsh sun", r"desert sun"), HARSH),
        (_has(t, r"oil lamp", r"candle"), CANDLE),
        (_has(t, r"low-key", r"firelight"), LOWKEY),
        (_has(t, r"silhouette"), SILHOUETTE),
        (_has(t, r"dappled", r"through the leaves", r"awning"), DAPPLED),
        (_has(t, r"shaft", r"god ray", r"\bbeams?\b"), RAYS),
    ]:
        if ok:
            light.append(r)
            break
    for ok, r in [
        (far_crowd, FAR_CROWD),
        (_has(t, r"\bdust"), DUST),
        (_has(t, r"\brain\b", r"raining"), RAIN),
        (_has(t, r"steam"), STEAM),
        (_has(t, r"\bmist"), MIST),
        (_has(t, r"smoke"), SMOKE),
        (_has(t, r"ember", r"sparks"), EMBERS),
        (_has(t, r"\bboat", r"river", r"\bhull"), WATER),
    ]:
        if ok:
            air.append(r)
    return " ".join((move + light + air)[:max_rules])
