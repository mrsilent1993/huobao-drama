"""Camera grammar for AI video prompts, English POV-history channel (updated 07/12/2026).

Built from the full 424-technique Melies library (melies.co/cinematic-techniques; 4 pages verified on the site,
420 from the GitHub mirror gordon123/learn2comfyui melies-cinematic-library). The full text is kept in
.claude/skills/melies-cinematic/references/melies-424.md; the triage for this channel is in
content-en/MELIES-424-CHO-POV.md.

Recipe per clip (Melies): [Shot size] + [Camera movement] + [Camera angle] + [Lighting]; optionally one lens or
composition phrase. `rules(desc, ...)` reads the clip's camera line, detects each axis by keyword and returns the
"done right" sentences: at most `max_rules` long rules (movement first, then light, then atmosphere) plus at most
one short lens/composition phrase. Each sentence states the technique, how it is done right, and the failure the
model usually produces instead.
"""
import re

# ───────────────────────── Camera movement ─────────────────────────
CRANE = ("Crane up, done right: the camera rises on a crane and eases slightly backward, one continuous slow ascent of "
         "about 6 seconds; keep one foreground anchor in frame at the start (a stone edge, a rope, a shoulder) so the "
         "parallax proves the height; the subject stays the same and simply becomes one figure inside a vast "
         "environment; never fake it with a tilt-up, a zoom-out or a cut to a wide shot.")
CRANE_DOWN = ("Crane down, done right: start high and wide, then one continuous, steady descent (never a dive or a "
              "swoop) with a wall or the ground sliding past as foreground parallax, settling into a human-scale frame; "
              "the world collapses from map to person; no cut, no zoom.")
CRANE_OVER = ("Crane over, done right: the arm rises and arcs forward until the camera looks nearly straight down, one "
              "continuous climb into an overhead view; the floor becomes a map; no rotation, no cut.")
JIB_UP = ("Jib up, done right: a short arm lifts the camera a few feet, giving the room or the work area back around "
          "the subject; human-scale lift, not a city-scale crane, no tilt substitute.")
JIB_DOWN = ("Jib down, done right: a short arm lowers the camera a few feet onto the subject, nearby foreground "
            "sliding up past the lens as it settles; intimate arrival, not a big drop.")
PEDESTAL = ("Pedestal up, done right: the camera rises straight up on a column with no tilt change, the eyeline "
            "climbing and the structure sliding down the frame; never replaced by a tilt.")
AERIAL = ("Aerial, done right: the camera stays high and flies slowly and level, horizon stable, the land reads like a "
          "map, people are only small specks, scale first; no snap zoom, never dive down into the scene.")
AERIAL_PULL = ("Aerial pullback, done right: the camera rises and recedes in one smooth move until the subject is a "
               "small mark in the landscape and geography takes the frame; horizon level, no zoom-out substitute.")
AERIAL_PUSH = ("Aerial push in, done right: start at high altitude and descend while moving forward, tightening from "
               "map to one place or one group; steady and slow, never a dive, never an FPV swoop.")
PULL = ("Dolly out, done right: the camera physically travels backward with true parallax, revealing things that "
        "were outside the frame; the subject shrinks inside the place; not a zoom-out, no cut.")
PUSH = ("Push in, done right: the camera physically moves closer, slow and steady over about 6 seconds, true "
        "parallax; not a zoom, no cut.")
SLOW_ZOOM = ("Slow optical zoom in, done right: camera body locked on a heavy tripod, the lens gradually tightening "
             "over about 6 seconds, background compression increasing; no physical travel, no parallax, no snap.")
TRUCK = ("Lateral dolly (trucking), done right: the camera slides sideways at a constant slow speed, parallel to the "
         "action, layered parallax with foreground passing faster than background, level horizon; no pan, no cut.")
TRACK = ("Tracking shot, done right: the camera moves alongside the moving subject on a parallel path at the same "
         "pace, holding distance and height while foreground, midground and background peel past.")
SLIDER = ("Slider move, done right: a short precise lateral travel of about one metre across the subject, subtle "
          "parallax, smooth and small; not a long dolly, not a pan.")
FOLLOW = ("Follow shot, done right: the camera trails behind the subject at a fixed distance, the back of the head or "
          "the load in the near frame, the world opening ahead; steady, human walking pace.")
STEADI = ("Steadicam, done right: the camera floats forward at a real human gait through the place, smooth, no "
          "footfall shake, no handheld tremor, no weightless drift; foreground, midground and background each have "
          "their own small action at the same time, never extras who only stand there.")
PAN = ("Slow pan, done right: the camera rotates on a locked tripod around its vertical axis, horizon level, a "
       "continuous horizontal reveal from a fixed point; no travel, no whip.")
TILT = ("Slow tilt up, done right: the camera rotates upward from a fixed tripod, climbing from the ground detail to "
        "the towering structure; the viewpoint height does not change; no zoom, no cut.")
ARC = ("Quarter arc, done right: the camera travels a curve of about 90 degrees around the subject, always facing it, "
       "the background sliding; never a full 360 orbit.")
STATIC = ("Locked-off, done right: heavy tripod, zero camera movement, composition and the action inside the frame "
          "do all the work; a living picture, not a frozen still.")
HYPERLAPSE = ("Hyperlapse, done right: time compressed while the camera advances through the place in steps that "
              "read as one glide; workers, clouds and shadows race, buildings stay rigid, no morphing.")
TIMELAPSE = ("Time-lapse, done right: the camera and the geography stay fixed, only light, cloud shadows and the "
             "flowing lines of tiny people move; one honest sun path; no camera shake, no morphing buildings.")
TIMELAPSE_HUMAN = ("Human time-lapse, done right: one person holds still and sharp in real time while the crowd "
                   "around them is interval-sampled into a smooth flow; the light stays stable.")
SLOWMO = ("Slow motion, done right: a physically plausible action played slower, with hanging dust, falling grain or "
          "water drops and delayed cloth readable; bodies keep their anatomy; never for fighting.")

# ───────────────────────── Shot size / angle ─────────────────────────
ESTABLISH = ("Establishing wide, done right: place, time of day and who is where read in one frame before anything "
             "else; only a small living motion (smoke, water, wind, distant workers); no touring, not a postcard.")
ELS = ("Extreme long shot, done right: the landscape is the subject and any person is a speck that marks the scale; "
       "deep focus, infinite depth.")
INSERT = ("Insert, done right: a tight, real-scale close view of the one object that matters, sharp, everything "
          "else soft; the object keeps its shape, nothing morphs.")
ECU = ("Extreme close-up, done right: a single feature or texture fills the frame (a hand, a tool edge, a grain of "
       "stone); the camera is locked, only a tiny movement happens.")
CUTAWAY = ("Cutaway, done right: a related detail in the same world (a jar, a rope, a bird, a listener), not a "
           "close-up on the main subject; it gives context in one look.")
HANDS = ("First-person, done right: eye-height camera as the viewer's own body, only their forearms and hands enter "
         "the bottom of the frame doing one simple task, period-correct skin, sleeves and tools; the head turns "
         "slowly; never a shaky GoPro look, never a full body.")
POV = ("Point of view, done right: the world exactly as the viewer would see it at eye height, no back of a head, no "
       "shoulder of the looker in frame.")
LOW = ("Low angle, done right: camera only slightly below eye height, tilted up, verticals converging, sky in frame, "
       "the structure or figure monumental; never a worm's-eye view of feet or nostrils.")
HIGH = ("High angle, done right: the camera looks down obliquely from above eye level, more ground enters, the "
        "figures diminished under the scale of the place; not a straight-down view.")
TOPDOWN = ("Top-down, done right: camera looking straight down at 90 degrees, locked or drifting very slowly, the "
           "pattern of people, tools and materials reads like a diagram, shadows as drawing; no rotation.")
SCALE = ("Scale reveal, done right: start on a human-size detail, then the camera travels in one continuous move so "
         "the giant structure behind it is revealed; keep one person in frame as the size reference.")

# ───────────────────────── Lens / composition (short phrases, max one) ─────────────────────────
LENS_WIDE = "24mm wide lens, environmental: body and architecture share the frame, moderate stretch."
LENS_35 = "35mm lens, natural perspective with a little more world than the eye."
LENS_85 = "85mm lens, compressed background, rapid falloff, the subject isolated."
LENS_TELE = ("Telephoto compression from far away (200mm): distant planes stacked against the subject, heat "
             "shimmer near the ground, distances collapsed.")
DEEP = "Deep focus: near action and the far structure both sharp, no rack, no split-diopter seam."
SHALLOW = "Shallow focus: near plane sharp, background dissolved into soft round discs, not a cut-out mask."
MACRO = "Macro lens: a centimetre of the world fills the frame, real texture, nothing morphs."
LEADING = "Leading lines (ramps, ropes, rows, a river) drive the eye to the subject."
LAYERS = "Three-plane composition: foreground, midground and deep background all carry information."
FOREGROUND = "A strong foreground object between lens and subject adds depth and scale."
FRAME_IN = "Frame within frame: a doorway, arch or gap encloses the subject as a second rectangle."
NEGATIVE = "Vast negative space around a small subject, absence as weight."
PATTERN = "Repeating pattern (rows of blocks, workers, oars, columns); one break in the pattern draws the eye."
ONE_POINT = "One-point perspective: parallel lines meet at a vanishing point on the axis."
THIRDS = "Rule of thirds: subject on a third, horizon on a third, lead room in the direction of movement."

# ───────────────────────── Light (exactly one) ─────────────────────────
GOLDEN = ("Golden hour: sun just above the horizon, warm amber light raking sideways, long directional shadows, soft "
          "horizontal flare; never a high midday sun, never an orange-tinted noon.")
BLUE = ("Blue hour: sun below the horizon, deep cobalt sky still glowing, warm torches and fires already lit against "
        "it, every shape readable; no visible sun disk, never a pitch-black sky.")
HARSH = ("Hard desert sun: high small source, short razor-edged shadows, bright bleached stone, heat shimmer near the "
         "ground; exposure holds the highlights, skin keeps its colour; no soft wrap.")
BACKLIT = ("Backlight, done right: the sun or fire behind the subject, a thin natural rim on hair, shoulders and dust, "
           "faces staying darker; the source is placed, not a glow from nowhere.")
WINDOW = ("Window light as the only key: a large directional source through a named opening, falloff into the room, "
          "painterly interior; no hidden movie lamp.")
CANDLE = ("Candle or oil-lamp light: a small warm flame about 1800K, rapid falloff, faces near the flame carved, "
          "corners dark, natural flicker; no electric fill.")
LOWKEY = ("Low-key firelight: most of the frame in deep designed shadow, one warm pool of light from a named flame, "
          "high contrast, faces modelled, eyes alive with a small catchlight; not underexposure.")
SILHOUETTE = ("Silhouette, done right: the figure dark against a brighter sky or fire, limbs separated so the outline "
              "reads, no face detail needed.")
DAPPLED = ("Dappled light: sun through real leaves or a reed awning overhead, irregular patches of light moving "
           "gently on faces and clothes; a real cover overhead.")
RAYS = ("Volumetric light only where there is a real source and real haze: every shaft is attached to a door, a gap, "
        "a torch or the sun, and bodies interrupt it; no floating glowing stripes.")
SIDE = ("Side light, done right: the key at about 90 degrees to the camera, half of each form lit and half in shadow, "
        "texture of stone, skin and cloth raked; name which side the sun is on.")
PRACTICAL = ("Practical light, done right: the lamp, torch, oven or fire that lights the subject is visible in frame and "
             "is the key; mixed warm flames against a cooler sky; no hidden movie lights.")
AVAILABLE = ("Available light only: the sun and sky at this hour, no added units, the location's real contrast.")

# ───────────────────────── Atmosphere (only with a visible cause) ─────────────────────────
FAR_CROWD = ("Crowds far away are softened by dust, haze and distance: figures read as small soft silhouettes, "
             "nothing sharp far away, no faces in the crowd.")
HAZE = ("Atmospheric haze: two or three receding planes, each farther one paler and cooler, depth as weather; the "
        "near subject stays contrasty.")
DUST = ("Dust only from a visible cause (dragged sledges, feet, wind over sand), lit from the side or behind so the "
        "volume shows; faces stay clean.")
MOTES = ("Dust motes hanging in a shaft of light, slow discrete particles, a dark surround; not a fog fill.")
SANDSTORM = ("Wind-driven sand: the sun a dull coin, figures as silhouettes, grit in the highlights, horizon erased; "
             "name the wind direction.")
MIST = ("Mist: light, two or three paler layers drifting slowly, the subject always clear and readable; never a "
        "white wall that hides it.")
FOG = ("Fog: visibility of a few dozen metres, lamps becoming soft globes, figures appearing late out of it.")
SMOKE = ("Smoke only from a visible source (fire, torch, oven, kiln), lit from the side or behind so the volume shows, "
         "drifting in one direction; faces stay clean.")
STEAM = ("Steam: white vapour rising from a named hot pot, bread oven or cooked food into cooler air, backlit so it "
         "shows, thinning as it rises.")
EMBERS = ("Embers: a few glowing orange sparks drifting up from the named fire against a dark surround, short "
          "trajectories, never a blizzard of sparks.")
RAIN = ("Rain, done right: drops backlit so they read as silver streaks, ground wet and reflecting the light, "
        "drops the right size.")
SNOW = ("Snow: large flakes in backlight, accumulation on shoulders and ground, tracks where people walked, muffled.")
WATER = ("Water, done right: real current and wake around the hull, reflections that move with the boat and the "
         "light, no glassy frozen surface.")

# ───────────────────────── Colour (one, appended once per episode) ─────────────────────────
GRADE = {
    "natural": "Natural grade: faithful skin, restrained saturation, the location's real colour, no stylised split.",
    "amber": "Warm amber grade: honey mids, candle and fire glow, nostalgia without an orange cast on skin.",
    "filmic": "Filmic faded grade: slightly lifted blacks, rolled-off highlights, print emulation, fine 35mm grain.",
}

_MOVE = [
    ((r"steadicam",), STEADI),
    ((r"first-person", r"your (own )?hands"), HANDS),
    ((r"crane over",), CRANE_OVER),
    ((r"crane down", r"cranes down"), CRANE_DOWN),
    ((r"crane up", r"crane move", r"slow crane", r"camera rises", r"pull-?back and ris"), CRANE),
    ((r"jib up",), JIB_UP),
    ((r"jib down",), JIB_DOWN),
    ((r"pedestal",), PEDESTAL),
    ((r"aerial pull-?back", r"aerial pull"), AERIAL_PULL),
    ((r"aerial push",), AERIAL_PUSH),
    ((r"aerial", r"drone", r"bird'?s-eye"), AERIAL),
    ((r"hyperlapse",), HYPERLAPSE),
    ((r"human time-?lapse",), TIMELAPSE_HUMAN),
    ((r"top-down", r"straight down"), TOPDOWN),
    ((r"scale reveal",), SCALE),
    ((r"dolly out", r"pull-?back", r"pulls back"), PULL),
    ((r"dolly in", r"push-?in", r"push in", r"pushes in"), PUSH),
    ((r"slow zoom",), SLOW_ZOOM),
    ((r"truck", r"lateral dolly", r"slides sideways"), TRUCK),
    ((r"tracking", r"tracks alongside"), TRACK),
    ((r"slider",), SLIDER),
    ((r"follow(s|ing)? (shot|behind)",), FOLLOW),
    ((r"quarter arc", r"\barc (left|right)"), ARC),
    ((r"slow pan", r"\bpans? (left|right)"), PAN),
    ((r"tilt up", r"tilts up"), TILT),
    ((r"locked-off", r"static"), STATIC),
]
RACK = ("Rack focus, done right: locked camera, no zoom; focus pulls over about two seconds from one named plane to the "
        "other, one plane going soft as the other comes sharp; nothing morphs.")
OTS = ("Over-the-shoulder, done right: the near shoulder and head soft in the foreground, the far face sharp and "
       "speaking, the 180-degree line held.")
MCU = ("Medium close-up, done right: chest up, the speaker's face and one hand readable, background soft but "
       "recognisable as the place; the speaker looks into the lens when talking to the viewer.")
_FRAME = [
    ((r"over-the-shoulder", r"over the shoulder"), OTS),
    ((r"medium close-up",), MCU),
    ((r"low angle", r"from below"), LOW),
    ((r"high angle",), HIGH),
    ((r"point of view", r"\bpov\b"), POV),
    ((r"establishing",), ESTABLISH),
    ((r"extreme long shot",), ELS),
    ((r"cutaway",), CUTAWAY),
    ((r"extreme close-up",), ECU),
    ((r"\binsert\b",), INSERT),
]
_LIGHT = [
    ((r"golden", r"sunrise", r"sunset", r"dawn"), GOLDEN),
    ((r"blue hour", r"twilight"), BLUE),
    ((r"midday", r"noon", r"harsh sun", r"desert sun", r"hard sun"), HARSH),
    ((r"backlit", r"backlight", r"rim light"), BACKLIT),
    ((r"side light", r"sidelight"), SIDE),
    ((r"practical", r"lit by the (torch|lamp|oven|fire)"), PRACTICAL),
    ((r"window light",), WINDOW),
    ((r"oil lamp", r"candle"), CANDLE),
    ((r"low-key", r"firelight"), LOWKEY),
    ((r"silhouette",), SILHOUETTE),
    ((r"dappled", r"through the leaves", r"awning"), DAPPLED),
    ((r"shaft", r"god ray", r"volumetric", r"\bbeams?\b"), RAYS),
    ((r"available light",), AVAILABLE),
]
_AIR = [
    ((r"sandstorm", r"wind-driven sand"), SANDSTORM),
    ((r"\bdust motes", r"particles"), MOTES),
    ((r"\bdust",), DUST),
    ((r"\bhaze", r"hazy"), HAZE),
    ((r"\brain\b", r"raining"), RAIN),
    ((r"\bsnow",), SNOW),
    ((r"steam",), STEAM),
    ((r"\bfog",), FOG),
    ((r"\bmist",), MIST),
    ((r"smoke",), SMOKE),
    ((r"ember", r"sparks"), EMBERS),
    ((r"\bboat", r"river", r"\bhull"), WATER),
]
_SHORT = [
    ((r"24mm", r"wide lens"), LENS_WIDE),
    ((r"35mm",), LENS_35),
    ((r"85mm",), LENS_85),
    ((r"telephoto", r"200mm", r"135mm"), LENS_TELE),
    ((r"macro",), MACRO),
    ((r"deep focus",), DEEP),
    ((r"shallow focus", r"bokeh"), SHALLOW),
    ((r"leading lines",), LEADING),
    ((r"three planes", r"layered"), LAYERS),
    ((r"foreground (object|anchor|frame)",), FOREGROUND),
    ((r"frame within frame", r"through (a|the) (doorway|arch|gap)"), FRAME_IN),
    ((r"negative space",), NEGATIVE),
    ((r"pattern", r"rows of"), PATTERN),
    ((r"one-point", r"vanishing point"), ONE_POINT),
    ((r"rule of thirds", r"on a third"), THIRDS),
]


def _has(t, pats):
    return any(re.search(p, t) for p in pats)


def _first(t, table):
    for pats, r in table:
        if _has(t, pats):
            return r
    return None


def rules(desc, night=False, far_crowd=False, max_rules=4):
    """Return the rule sentences that fit one clip. desc: the clip's camera line (English)."""
    t = desc.lower()
    out = []
    mv = _first(t, _MOVE)
    if mv:
        out.append(mv)
    if _has(t, (r"rack focus", r"focus (pulls|shifts|racks)")):
        out.append(RACK)
    if _has(t, (r"(?<!human )time-?lapse",)) and TIMELAPSE_HUMAN not in out and HYPERLAPSE not in out:
        out.append(TIMELAPSE)
    if _has(t, (r"slow motion", r"slow-motion")):
        out.append(SLOWMO)
    fr = _first(t, _FRAME)
    if fr and len(out) < 2:
        out.append(fr)
    lt = BLUE if night and not _first(t, _LIGHT) else _first(t, _LIGHT)
    if lt:
        out.append(lt)
    if far_crowd:
        out.append(FAR_CROWD)
    air = _first(t, _AIR)
    if air:
        out.append(air)
    out = out[:max_rules]
    short = _first(t, _SHORT)
    if short:
        out.append(short)
    return " ".join(out)
