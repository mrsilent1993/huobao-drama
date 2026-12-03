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


CLIPS = [
    dict(K("TT", "tre", "Giao Chỉ nhỏ bé. / Chỉ có ba đường.",
           nhanh((0, 1.3, "Extreme close-up, 100mm: a brush handle slams down on the painted map three times, ink marks blurred."),
                 (1.3, 2.8, "Cut to. Medium, 85mm, fast push-in: the young war-party official in a dark-red robe speaks with a confident smile."),
                 (2.8, 4.2, "Cut to. Wide, 24mm, whip pan: the whole hall, and far behind the gauze curtain the emperor on the golden throne, small, blurred, out of focus."),
                 (4.2, 10, "Cut to. Slow push-in on the map, the officials murmuring.")),
           "three hard taps on wood, a chuckle, a war drum hit on each cut", "the hall and the blurred emperor far away",
           "Function: Hook, three roads. Emotion: arrogance.", slow=False, label="Biện Kinh · 1075"), giu=(0, 4.2)),
    dict(K("HK", "narr", "Họ chọn / đường thứ tư.",
           nhanh((0, 1.5, "Aerial, 24mm, fast dive through the white sea mist."),
                 (1.5, 2.8, "Cut to. Low over the water, 35mm, snap zoom: the first bow of the Lý fleet bursts out of the mist."),
                 (2.8, 4, "Cut to. Aerial, fast pull back: dozens of war boats in long lines racing toward the dark walls of Khâm Châu."),
                 (4, 10, "Cut to. The fleet glides on toward the walls.")),
           "a single huge drum hit, oars, surf, rising strings", "the fleet racing toward the dark walls",
           "Function: The turn. Emotion: surprise, power.", slow=False, label="Khâm Châu · 1075"), giu=(0, 4)),
    dict(K("KC", "cai", "Lên bờ! / Không ai được la!",
           nhanh((0, 1.3, "Medium, 50mm, handheld at water level: the squad leader jumps from the bow into the chest-deep surf and gives the order in a hard low voice."),
                 (1.3, 2.7, "Cut to. Wide, 24mm, fast crane: hundreds of soldiers leap from the boats into the surf one after another."),
                 (2.7, 4, "Cut to. Low tracking, 35mm: a wall of rattan shields over heads wading fast toward the open brick gate at grey dawn."),
                 (4, 10, "Cut to. The soldiers reach the beach and run toward the gate.")),
           "splashing, a hard low voice, drums", "the shields wading toward the gate",
           "Function: Momentum. Emotion: tension."), giu=(0, 4)),
    dict(K("UA", "narr", "Ung Châu: / bốn mươi hai ngày… / thất thủ.",
           nhanh((0, 1.3, "Close, 85mm: rows of drummers strike the huge war drums at once, dust jumping off the skins."),
                 (1.3, 2.8, "Cut to. Wide, 24mm, fast tracking up the earth ramp: the wall of Lý rattan shields surges toward the crenellations like a wave."),
                 (2.8, 4.5, "Cut to. Crane rising over the parapet: the shield wall pushes over the top, the Song defenders step back and lower their spears, the sun breaks over the wall; no weapon touches a body, nobody falls."),
                 (4.5, 10, "Cut to. The sun rising behind the wall, smoke drifting.")),
           "huge war drums, a rising roar, a low choir", "the shield wall on top of the wall at sunrise",
           "Function: Escalation. Emotion: overwhelming power, no celebration of death.", slow=False,
           label="Ung Châu · 1076", combat=True), giu=(0, 4.5)),
    dict(K("NS", "than", "Nam quốc sơn hà / Nam đế cư.",
           nhanh((0, 1.5, "Aerial, 24mm, night, fast push: on the north bank the vast Song army halted in a sea of torches at the edge of the river."),
                 (1.5, 3, "Cut to. Low, 35mm, night: rows of sharpened bamboo stakes on the dark rampart, the torches reflected in the water."),
                 (3, 4.5, "Cut to. Night, fast push-in: a small old temple on the south bank glowing with candlelight, incense smoke drifting out of its doors."),
                 (4.5, 10, "Cut to. Slow aerial over the river and the two banks in the night.")),
           "a deep temple bell, wind over the water, the solemn chant, drums underneath", "the candlelit temple behind the rampart",
           "Function: The wall that does not move. Emotion: awe, resolve.", dem=True, slow=False,
           label="Sông Như Nguyệt · 1077"), giu=(0, 4.5)),
    dict(K("VS", "tu", "Tim em đập to quá… / bên kia chắc nghe thấy.",
           nhanh((0, 1.3, "Wide, 24mm, night: dozens of small Lý boats crossing the misty river silently toward the dark north bank."),
                 (1.3, 4.6, "Cut to. Close, 50mm, night: in one boat Anh Tư crouches behind his shield, hand pressed on his chest, and whispers to the camera, eyes wide; only Anh Tư speaks."),
                 (4.6, 10, "Cut to. The boats slide into the reeds of the north bank.")),
           "a heartbeat thumping louder and louder, muffled oars, the river", "Anh Tư whispering behind his shield",
           "Function: The soldier's-eye view, one breath of humor. Emotion: tension, dry humor.", slow=False,
           label="Đêm vượt sông"), giu=(0, 4.6)),
    dict(K("TD", "lao", "Họ không đi đường nào… / Ta chỉ còn một đường.",
           nhanh((0, 1.2, "Close, 100mm: rain streams down the roof tiles of the palace hall."),
                 (1.2, 4.6, "Cut to. Medium, 85mm, slow push-in: the old peace-party official in a green robe lays his brush on the map and speaks quietly, the blurred emperor far behind him on the throne."),
                 (4.6, 10, "Cut to. Wide: the silent hall in the grey rain, nobody moves.")),
           "rain, a brush laid on paper, one distant bell, then silence", "the old official and the blurred emperor in the rain",
           "Function: Ending, the three roads come back. Emotion: sober respect.", slow=False, label="Biện Kinh · 1077"),
         giu=(0, 6)),
]

NG.EPS[KEY] = NG.ep(KEY, "", "trailer-30-giay", "Ba đường hay đường thứ tư? (30 giây)",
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
NG.EPS[KEY].update(loai="trailer", so_tieu_de=False, dat_xem_db="trailer 30 giây dồn dập, đăng ngày 0, ghim đầu trang · 7 clip")

T.EPS[KEY] = dict(
    clips=[dict(c, chuyen=None) for c in CLIPS], chuyen_chung="cat",
    hook="Ba đường / hay đường thứ tư?", end="Như Nguyệt 1077 / 19h mỗi tối →",
    era="1075-1077, Đại Việt and Song",
    mo_ta=NG.EPS[KEY]["dang"]["mo_ta"], ghim=NG.EPS[KEY]["dang"]["ghim"],
    mach=["**30 giây, dồn dập:** 7 đoạn 4-6 giây cắt thẳng, mỗi cú máy 1-1,5 giây, trống trận suốt; mỗi clip Muse vẫn tạo 10 giây, trailer chỉ lấy đoạn đầu (plan `tiktok=a-b`, dựng bằng `--chi tiktok`).",
          "\"Giao Chỉ nhỏ bé, chỉ có ba đường\" (vua xa mờ) → \"họ chọn đường thứ tư\" (hạm đội ra khỏi sương) → cai: \"lên bờ! không ai được la!\" → \"Ung Châu: bốn mươi hai ngày… thất thủ\" → \"Nam quốc sơn hà / Nam đế cư\".",
          "Đêm vượt sông, Anh Tư thì thầm: \"tim em đập to quá… bên kia chắc nghe thấy\" (một nhịp cười) → lão thần trong mưa: \"họ không đi đường nào… ta chỉ còn một đường\", tối dần, chữ kết."],
)
T.EPS[KEY]["clips"][-1]["chuyen"] = "fadeblack:0.5"

if __name__ == "__main__":
    T.build(KEY)
