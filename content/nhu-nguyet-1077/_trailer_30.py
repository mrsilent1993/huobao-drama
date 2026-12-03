"""Trailer "Như Nguyệt 1077" bản 30 giây, dồn dập (03/12/2026, anh: "trailer phải dồn dập, nhanh, khoảng 30s").

7 clip Muse, mỗi clip vẫn tạo 10 giây nhưng trailer chỉ lấy một đoạn 4-6 giây đầu (plan: tiktok=a-b), nối nhau bằng
cắt thẳng, không hòa hình; mỗi đoạn một câu rất ngắn, hình cắt nhanh 1-1,5 giây một cú máy, trống trận suốt.
Mạch: "ba đường" → "đường thứ tư" (hạm đội) → "lên bờ!" → Ung Châu thất thủ → Nam quốc sơn hà → đêm vượt sông
(Anh Tư: tim đập to quá) → lão thần "ta chỉ còn một đường".
Chạy: python3 _trailer_30.py; dựng: python3 ../tools/tiktok.py --chi tiktok nn1077-tl30-trailer-30-giay.plan.txt x.mp4
"""
import _nguon as NG
import _tap_chinh as T
import _tap_dac_biet  # noqa: F401  (nạp cảnh HK)
from _tap_chinh import K

KEY = "tl30"
NHANH = ("FAST TRAILER CUTTING: the first part of this clip is a rapid burst of hard cuts, about one shot every 1 to 1.5 "
         "seconds, each with a sharp camera move (whip pan, snap zoom, fast push-in), driven by pounding war drums; after "
         "that the clip may continue more calmly. ")


def nhanh(*shots):
    return [(a, b, (NHANH if i == 0 else "") + t) for i, (a, b, t) in enumerate(shots)]


# 03/12 (anh gửi mẫu: trailer ra mắt "Mandate of Heaven" của Total War: Three Kingdoms): một giọng nhân vật độc thoại
# xuyên suốt (giọng Lý Thường Kiệt, ngoài hình) trên nền cảnh lớn cắt nhanh, trống dâng dần, không nhịp cười, kết chữ tựa.
# Câu 2-3 dựa theo lời sử chép của Lý Thường Kiệt: "ngồi yên đợi giặc, sao bằng đem quân ra trước chặn mũi nhọn của giặc".
T.SP["lkvo"] = ("the OFF-SCREEN VOICE-OVER of General Lý Thường Kiệt (he is not on screen while he speaks)",
                NG.E.VOICE["lk"].split(";")[0] + "; an OFF-SCREEN voice-over like the narrator of an epic game reveal "
                "trailer, slow, heavy, certain, the SAME voice in every clip; nobody on screen moves their lips",
                "", "Lý Thường Kiệt (lời dựng lại)", False)


def vo(sc, text, shots, audio, final, fn, giu, **kw):
    return dict(K(sc, "lkvo", text, nhanh(*shots), audio, final, fn, slow=False, **kw), giu=giu)


CLIPS = [
    vo("TT", "Họ bảo ta / chỉ có ba đường.",
       [(0, 1.3, "Extreme close-up, 100mm: a brush handle taps the painted map three times, ink marks blurred."),
        (1.3, 2.8, "Cut to. Medium, 85mm, fast push-in: the young war-party official in a dark-red robe smiles with contempt, his mouth closed."),
        (2.8, 4.2, "Cut to. Wide, 24mm, slow: the whole golden hall, and far behind the gauze curtain the emperor on the golden throne, small, blurred, out of focus."),
        (4.2, 10, "Cut to. Slow push-in on the map, the officials murmuring silently.")],
       "three taps on wood, a low drone, a single war drum hit on the last cut", "the hall and the blurred emperor far away",
       "Function: Hook, the enemy's contempt. Emotion: cold, ominous.", (0, 4.2), label="Lời Lý Thường Kiệt · dựng lại"),
    vo("HK", "Ngồi yên đợi giặc… / sao bằng / đem quân ra trước",
       [(0, 1.6, "Aerial, 24mm, fast dive through the white sea mist."),
        (1.6, 3.3, "Cut to. Low over the water, 35mm, snap zoom: the first bow of the Lý fleet bursts out of the mist."),
        (3.3, 5, "Cut to. Aerial, fast pull back: dozens of war boats in long lines racing toward the dark walls of Khâm Châu."),
        (5, 10, "Cut to. The fleet glides on toward the walls.")],
       "drums starting, oars, surf, strings rising", "the fleet racing toward the dark walls",
       "Function: The turn, the fourth road. Emotion: resolve, momentum.", (0, 5)),
    vo("KC", "chặn mũi nhọn / của giặc.",
       [(0, 1.3, "Wide, 24mm, fast crane: hundreds of Lý soldiers leap from the boats into the chest-deep surf one after another."),
        (1.3, 2.7, "Cut to. Low tracking, 35mm: a wall of rattan shields over heads wading fast toward the open brick gate at grey dawn."),
        (2.7, 3.8, "Cut to. Close, 85mm: bare feet hit the wet sand running."),
        (3.8, 10, "Cut to. The soldiers flood through the open gate.")],
       "splashing, running feet, drums faster", "the shields flooding toward the gate",
       "Function: Momentum. Emotion: tension.", (0, 3.8)),
    vo("UA", "Thành họ cao… / ta đắp đất cao hơn.",
       [(0, 1.3, "Close, 85mm: rows of drummers strike the huge war drums at once, dust jumping off the skins."),
        (1.3, 2.9, "Cut to. Aerial, top-down, fast: thousands of men passing earth sacks hand to hand, the ramp rising against the wall."),
        (2.9, 4.5, "Cut to. Wide, 24mm, fast tracking up the ramp: the wall of Lý rattan shields surges over the crenellations, the defenders step back and lower their spears; no weapon touches a body, nobody falls."),
        (4.5, 10, "Cut to. The sun breaking over the wall, smoke drifting.")],
       "huge war drums, a rising roar, a low choir", "the shield wall on top of the wall at sunrise",
       "Function: Escalation. Emotion: overwhelming power, no celebration of death.", (0, 4.5), combat=True),
    vo("NS", "Giặc muốn qua sông… / phải qua chúng ta.",
       [(0, 1.5, "Aerial, 24mm, night, fast push: on the north bank the vast Song army halted in a sea of torches at the edge of the river."),
        (1.5, 3, "Cut to. Low, 35mm, night: rows of sharpened bamboo stakes on the dark rampart, the torches reflected in the black water."),
        (3, 4.5, "Cut to. Night, fast lateral: a long line of Lý shields and crossbows behind the rampart, silent, waiting."),
        (4.5, 10, "Cut to. Slow aerial over the river and the two banks in the night.")],
       "drums suddenly stopping, wind over the water, crackling torches far away", "the two armies facing each other across the river",
       "Function: The wall that does not move. Emotion: tension, resolve.", (0, 4.5), dem=True),
    dict(K("NS", "than", "Nam quốc sơn hà / Nam đế cư.",
           nhanh((0, 2, "Night, slow push-in: a small old temple on the south bank glowing with candlelight, incense smoke drifting out of its doors."),
                 (2, 3.4, "Cut to. Close, 85mm, night: kneeling Lý soldiers lift their heads, candlelight on their faces."),
                 (3.4, 4.6, "Cut to. Aerial, night, fast rise: the whole river line, torches on one bank, candlelight on the other."),
                 (4.6, 10, "Cut to. Slow aerial over the river in the night.")),
           "a deep temple bell, the solemn chant, drums building again underneath", "the candlelit temple behind the rampart",
           "Function: The poem, the turning point. Emotion: awe.", dem=True, slow=False), giu=(0, 4.6)),
    vo("NB", "Đất này… / có chủ.",
       [(0, 1.5, "Wide, 24mm, dawn mist: General Lý Thường Kiệt, a broad-shouldered man near sixty in a dark robe over armor, seen ONLY from behind, stands alone on top of the rampart facing the river."),
        (1.5, 3, "Cut to. Low angle from behind him, 35mm, slow push: beyond him the misty river and the halted Song camp on the far bank; behind him the Lý line rises to its feet."),
        (3, 5.5, "Cut to. Aerial, slow rise: the whole rampart line in the dawn mist, the river below; the music hits and holds."),
        (5.5, 10, "Cut to. Stillness, mist drifting over the water.")],
       "one huge final drum hit, the choir holding a chord, then wind", "the rampart line in the dawn mist from above",
       "Function: Ending and title. Emotion: certainty, awe.", (0, 6), dem=True),
]

NG.EPS[KEY] = NG.ep(KEY, "", "trailer-30-giay", "Đất này có chủ (trailer 30 giây)",
                    "1075-1077, Đại Việt and Song", "", "", [], [],
                    ["**Sử chép (A):** cuối năm 1075 quân Lý chiếm Khâm Châu, Liêm Châu, vây Ung Châu 42 ngày; đầu năm 1077 "
                     "quân Tống dừng ở sông Như Nguyệt; quân Lý vượt sông đánh trại; hai bên giảng hòa.",
                     "**Truyền thuyết:** bài thơ *Nam quốc sơn hà* vang trong đền bên sông (tương truyền).",
                     "**Hư cấu (dựng lại):** lời quan lại triều Tống (không tên), cai đội, Anh Tư. Không nêu số quân, "
                     "không nêu số thương vong, không quay người chết."],
                    NG.dang("Như Nguyệt 1077, trailer",
                            "Họ bảo Đại Việt chỉ có ba đường. Họ chọn đường thứ tư 🌊⚔️ Khâm Châu, Ung Châu, sông Như "
                            "Nguyệt, Nam quốc sơn hà… 10 ngày, 20 tập.",
                            "Nếu là bạn, bạn chọn đường nào?",
                            "Loạt Như Nguyệt 1077: 10 tập lớn lúc 19h, 10 tập nhỏ lúc 12h ⚔️ Xem tập 1 \"Ngồi yên đợi giặc?\" 👇",
                            ["(Về ba đường) \"Câu ba đường là lời dựng lại, thể hiện việc triều Tống coi nhẹ Đại Việt.\"",
                             "(Về bài thơ) \"Nam quốc sơn hà gắn với trận Như Nguyệt theo truyền thuyết; nguồn gốc còn bàn.\""],
                            "như nguyệt 1077, lý thường kiệt, nam quốc sơn hà, trailer", icon="🎬",
                            alt=["Ba đường / hay đường thứ tư?"]))
NG.EPS[KEY].update(loai="trailer", so_tieu_de=False, dat_xem_db="trailer 30 giây kiểu trailer ra mắt game chiến lược, đăng ngày 0, ghim đầu trang · 7 clip")

T.EPS[KEY] = dict(
    clips=[dict(c, chuyen=None) for c in CLIPS], chuyen_chung="cat",
    hook="Như Nguyệt 1077", end="Như Nguyệt 1077 / 19h mỗi tối →",
    era="1075-1077, Đại Việt and Song",
    mo_ta=NG.EPS[KEY]["dang"]["mo_ta"], ghim=NG.EPS[KEY]["dang"]["ghim"],
    mach=["**30 giây, kiểu trailer ra mắt Total War (mẫu anh gửi):** một giọng độc thoại xuyên suốt là giọng Lý Thường Kiệt ngoài hình (lời dựng lại; câu 2-3 theo lời sử chép \"ngồi yên đợi giặc, sao bằng đem quân ra trước chặn mũi nhọn của giặc\"), cảnh lớn cắt nhanh 1-1,5 giây một cú máy, trống dâng dần, không nhịp cười, kết chữ tựa.",
          "\"Họ bảo ta chỉ có ba đường\" (triều Tống, vua xa mờ) → \"ngồi yên đợi giặc… sao bằng đem quân ra trước\" (hạm đội ra khỏi sương) → \"chặn mũi nhọn của giặc\" (đổ bộ) → \"thành họ cao… ta đắp đất cao hơn\" (Ung Châu) → \"giặc muốn qua sông… phải qua chúng ta\" (trống tắt, hai bờ nhìn nhau).",
          "Giọng đọc thơ \"Nam quốc sơn hà / Nam đế cư\" (đền bên sông) → rạng sáng, Lý Thường Kiệt (chỉ từ phía sau) đứng trên lũy: \"đất này… có chủ\", trống cuối, chữ kết. Mỗi clip Muse vẫn tạo 10 giây, trailer chỉ lấy đoạn đầu (`tiktok=a-b`, dựng bằng `--chi tiktok`)."],
)
T.EPS[KEY]["clips"][-1]["chuyen"] = "fadeblack:0.5"

if __name__ == "__main__":
    T.build(KEY)
