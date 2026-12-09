"""Ngữ pháp máy quay cho Muse (07/12/2026).

Rút từ các trang kỹ thuật ở melies.co/cinematic-techniques (Crane Up, Aerial, Steadicam, Long Take, Fog/Mist/Smoke,
Blue Hour, Golden Hour, Volumetric Light, Rack Focus, Low Angle), viết lại cho cảnh Đại Việt.

Cách dùng: `luat(mo_ta_may, dem=..., chien=...)` đọc mô tả máy quay của clip, nhận diện chuyển động / ánh sáng /
không khí theo từ khóa và trả về các câu "làm cho đúng" kèm lỗi cần cấm. Không phải sửa từng clip bằng tay.
Mỗi câu chỉ thêm một lần cho mỗi clip.
"""
import re

# ── Chuyển động máy ──
CRANE = ("Crane move, done right: a real physical rise with a slight backward boom, one continuous slow ascent of about "
         "6 seconds; keep one foreground anchor in frame at the start (a bamboo stake, the rampart edge, a shoulder) so "
         "the parallax proves the height; the main figure stays the same person and simply grows smaller; never fake it "
         "with a tilt-up, a zoom-out or a cut to a wide shot. This overrides any handheld note.")
PULL = ("Pull-back, done right: the camera physically travels backward with foreground parallax, revealing things that "
        "were outside the frame; not a zoom-out, no cut.")
AERIAL = ("Aerial, done right: the camera stays high and flies slowly and level, horizon stable, the land reads like a "
          "map, people are only small specks, scale first; no snap zoom, never dive down into the scene. This overrides any handheld note.")
STEADI = ("Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human "
          "gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, "
          "the midground and the background each have their own small action happening at the same time, never "
          "extras who only stand there.")
RACK = ("Rack focus, done right: locked camera, no zoom; focus pulls over about two seconds from one named plane to the "
        "other, one plane going soft as the other comes sharp; nothing morphs.")
CRANE_DOWN = ("Crane down, done right: start high and wide, then one continuous, steady descent (never a dive or a "
              "swoop) with the wall or ground sliding past as foreground parallax, settling into a human-scale frame on "
              "the person; the world collapses from map to face; no cut, no zoom. This overrides any handheld note.")
TIMELAPSE = ("Time-lapse, done right: the camera and the geography stay fixed, only light, cloud shadows and the "
             "flowing lines of tiny people move; no camera shake, no morphing buildings. This overrides any handheld note.")
LOW = ("Low angle, done right: camera only slightly below eye height, tilted up, sky in frame, the figure monumental; "
       "never a worm's-eye view of boots or nostrils.")

# ── Ánh sáng ──
BLUE = ("Night light: blue hour, deep cobalt sky still glowing near the horizon, warm torches and fires already lit "
        "against it, so every shape stays readable; no sun disk, never a pitch-black sky.")
GOLDEN = ("Golden hour: low sun, warm amber light raking sideways, long shadows, soft horizontal flare; never a high "
          "midday sun, never an orange-tinted noon.")
RAYS = ("Light beams only where there is a real source and real haze: every shaft comes from a door, a gap, a torch or "
        "the sun, and bodies interrupt it; no floating glowing stripes.")

# ── Không khí ──
MIST = ("Mist: light, two or three paler layers drifting slowly, the main figure always clear and readable; never a "
        "white wall that hides him.")
SMOKE = ("Smoke only from a visible source (fire, torch, kitchen, burning store), lit from the side or behind so the "
         "volume shows; faces stay clean; far crowds appear late and soft through it.")
FOG_CROWD = ("Crowds far away are hidden by smoke, mist and distance: figures appear late out of the haze as soft "
             "silhouettes, torches bloom into round glows, nothing sharp far away.")

# ── Bổ sung 07/12 từ bản đủ 424 kỹ thuật (melies) ──
PUSH = ("Push-in, done right: the camera physically moves closer, slow and steady over about 6 seconds, true "
        "parallax; not a zoom, no cut.")
FOLLOW = ("Follow shot, done right: the camera trails behind him at a fixed distance, the back of his head in the near "
          "frame, the world opening ahead; steady, human walking pace.")
OTS = ("Over-the-shoulder, done right: the near shoulder and head soft in the foreground, the far face sharp, the "
       "180-degree line held.")
ESTABLISH = ("Establishing wide, done right: place, time of day and who is where read in one frame; only a small "
             "living motion (smoke, water, wind); no touring, not a postcard.")
INSERT = ("Insert, done right: a tight, real-scale close view of the one object that matters, sharp, everything "
          "else soft; the object keeps its shape, nothing morphs.")
EATING = ("Eating beat, done right: the bite is the punchline, the food clearly nameable in the last frame, the "
          "chewing natural, no morphing food, no food appearing from nowhere.")
RAPID = ("Comic snap zoom: a fast optical punch-in on the face in under a second, then a hard hold; camera body "
         "does not travel.")
SILHOUETTE = ("Silhouette, done right: the figure dark against a brighter sky or fire, limbs separated so the outline "
              "reads, no face detail needed.")
LOWKEY = ("Low-key firelight: most of the frame in deep designed shadow, one warm pool of light from a named flame, "
          "fast falloff, faces modelled, eyes alive with a small catchlight; not underexposure.")
CANDLE = ("Small-flame light, where a lamp or candle is the key: about 1800K, rapid falloff, corners dark, natural "
          "flicker; no electric fill.")
STEAM = ("Steam: white vapour rising from a named hot pot or cooked food into cold air, backlit so it shows, thinning "
         "as it rises.")
EMBERS = ("Embers: a few glowing orange sparks drifting up from the named fire against a dark surround, short "
          "trajectories, never a blizzard of sparks.")
RAIN = ("Rain, done right: drops backlit so they read as silver streaks, ground wet and reflecting the light, "
        "drops the right size.")
LOCKED = ("Locked-off shot, done right: the camera is perfectly still as if on a heavy tripod, no drift, no breathing, "
          "no zoom; only the people, the water and the light move.")
DAPPLED = ("Dappled light: sun through real leaves overhead, irregular leaf-shaped patches moving gently on faces "
           "and clothes.")


def _co(t, *tu):
    return any(re.search(w, t) for w in tu)


def luat(mo_ta, dem=False, chien=False, toi_da=4):
    """Trả về chuỗi các luật hợp với clip. mo_ta: mô tả máy/timeline; dem: cảnh đêm; chien: cảnh trận (an toàn).
    Mỗi clip tối đa `toi_da` luật (một chuyển động chính, rồi ánh sáng, rồi không khí) để prompt không phình."""
    t = mo_ta.lower()
    may, sang, khi = [], [], []
    # chuyển động / cỡ cảnh: lấy cái đầu tiên khớp làm chuyển động chính
    for ok, r in [
        (_co(t, r"walk-and-talk", r"steadicam"), STEADI),
        (_co(t, r"crane down", r"cranes down"), CRANE_DOWN),
        (_co(t, r"crane up", r"crane rising", r"crane move", r"slow crane", r"camera rises", r"pull-?back and ris", r"rises (slowly|fast|very)", r"pulls back and rises"), CRANE),
        (_co(t, r"aerial", r"drone", r"bird'?s-eye"), AERIAL),
        (_co(t, r"pull-?back", r"pulls back"), PULL),
        (_co(t, r"dolly in", r"push-?in", r"pushes in", r"slowly closer"), PUSH),
        (_co(t, r"follow(s|ing)? (shot|behind|him)", r"from behind, following"), FOLLOW),
        (_co(t, r"over-the-shoulder", r"over the shoulder"), OTS),
        (_co(t, r"snap zoom", r"crash zoom", r"zooms in fast"), RAPID),
        (_co(t, r"rack focus", r"focus (pulls|shifts|racks)"), RACK),
        (_co(t, r"low angle", r"from below"), LOW),
        (_co(t, r"establishing", r"extreme long shot"), ESTABLISH),
        (_co(t, r"camera locked", r"locked camera", r"^static", r"\bstatic,"), LOCKED),
    ]:
        if ok and len(may) < 2 and not (r is PULL and CRANE in may) and not (r is LOCKED and _co(t, r"time-lapse", r"timelapse")):
            may.append(r)
    if _co(t, r"time-lapse", r"timelapse"):
        may.append(TIMELAPSE)
    if _co(t, r"\binsert\b", r"macro", r"extreme close-up of"):
        may.append(INSERT)
    if _co(t, r"\b(eats|bites|chews|takes a bite)\b"):
        may.append(EATING)
    # ánh sáng: một loại
    for ok, r in [
        (_co(t, r"golden", r"sunrise", r"sunset") or (_co(t, r"dawn") and not _co(t, r"cold dawn", r"blue dawn", r"grey dawn")), GOLDEN),
        (_co(t, r"oil lamp", r"candle"), CANDLE),
        (_co(t, r"low-key", r"one pool of light", r"firelight"), LOWKEY),
        (dem and chien, BLUE),
        (_co(t, r"silhouette"), SILHOUETTE),
        (_co(t, r"dappled", r"through the leaves"), DAPPLED),
        (_co(t, r"shaft", r"god ray", r"\bbeams?\b"), RAYS),
    ]:
        if ok:
            sang.append(r)
            break
    # không khí
    for ok, r in [
        (chien, FOG_CROWD),
        (_co(t, r"\brain\b", r"raining"), RAIN),
        (_co(t, r"steam", r"steaming"), STEAM),
        (_co(t, r"\bmist", r"misty"), MIST),
        (_co(t, r"smoke", r"burn"), SMOKE),
        (_co(t, r"\bembers?\b", r"sparks"), EMBERS),
    ]:
        if ok:
            khi.append(r)
    out = (may + sang + khi)[:toi_da]
    return " ".join(out)


def steadi(s):
    """Đổi 'smooth handheld' trong câu walk-and-talk cũ thành Steadicam (Muse hay ra rung tay giả)."""
    return s.replace("smooth handheld", "Steadicam, operator walking, no footfall shake")
