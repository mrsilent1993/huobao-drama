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
          "map, people are only small specks, scale first; no snap zoom, never dive down into the scene.")
STEADI = ("Walk-and-talk, done right: Steadicam floating backward in front of him, the operator walking at a real human "
          "gait: smooth, no footfall shake, no handheld tremor, no weightless drift. Keep depth alive: the foreground, "
          "the midground and the background each have their own small action happening at the same time, never "
          "extras who only stand there.")
RACK = ("Rack focus, done right: locked camera, no zoom; focus pulls over about two seconds from the named foreground "
        "object onto the face, one plane going soft as the other comes sharp; nothing morphs.")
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


def _co(t, *tu):
    return any(re.search(w, t) for w in tu)


def luat(mo_ta, dem=False, chien=False):
    """Trả về chuỗi các luật hợp với clip. mo_ta: mô tả máy quay/timeline; dem: cảnh đêm; chien: cảnh trận (an toàn)."""
    t = mo_ta.lower()
    out = []
    if _co(t, r"walk-and-talk", r"steadicam"):
        out.append(STEADI)
    if _co(t, r"crane", r"camera rises", r"pull-?back and ris", r"rises (slowly|fast|very)", r"pulls back and rises"):
        out.append(CRANE)
    elif _co(t, r"pull-?back", r"pulls back"):
        out.append(PULL)
    if _co(t, r"aerial", r"drone", r"bird'?s-eye"):
        out.append(AERIAL)
    if _co(t, r"rack focus", r"focus (pulls|shifts|racks)"):
        out.append(RACK)
    if _co(t, r"low angle", r"from below"):
        out.append(LOW)
    if _co(t, r"golden", r"sunrise", r"sunset", r"dawn"):
        out.append(GOLDEN)
    elif dem and chien:
        out.append(BLUE)
    if _co(t, r"shaft", r"god ray", r"beam"):
        out.append(RAYS)
    if _co(t, r"\bmist", r"misty"):
        out.append(MIST)
    if _co(t, r"smoke", r"burn", r"\bfires?\b"):
        out.append(SMOKE)
    if chien:
        out.append(FOG_CROWD)
    return " ".join(out)


def steadi(s):
    """Đổi 'smooth handheld' trong câu walk-and-talk cũ thành Steadicam (Muse hay ra rung tay giả)."""
    return s.replace("smooth handheld", "Steadicam, operator walking, no footfall shake")
