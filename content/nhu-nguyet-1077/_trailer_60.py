"""Trailer "Như Nguyệt 1077" bản 60 giây (03/12/2026, anh chốt): 6 clip, mạch "ba đường / đường thứ tư".

Thay trailer cũ 1 phút 59 giây (quá dài cho TikTok, Reels, Shorts; ngai vua còn trống, sai luật mới).
Triều Tống "ba đường" → hạm đội ra khỏi sương (đường thứ tư) → tổng công thành Ung Châu → sông Như Nguyệt, Nam quốc
sơn hà → Anh Tư (nhịp cười) → lão thần "chỉ còn một đường: giảng hòa".
Dùng lại bộ dựng của _tap_chinh.py (vua xa mờ trên ngai, HARD RULES, ảnh mẫu, quân phục, phụ đề) và cảnh HK của
tập đặc biệt. Chạy: python3 _trailer_60.py
"""
import _nguon as NG
import _tap_chinh as T
import _tap_dac_biet  # noqa: F401  (nạp cảnh HK)
from _tap_chinh import K

KEY = "tl"

CLIPS = [
    K("TT", "tre", "Giao Chỉ nhỏ bé. / Họ chỉ có ba đường: / giữ thành, xin hàng, / hoặc chạy lên núi.",
      ["Medium, 85mm, slow push-in: on the left side of the map table a young war-party official in a dark-red robe taps the map three times with the handle of his brush and speaks with a confident smile, the blurred figure of the emperor on the far throne behind him.",
       "Cut to. Close, 100mm: three taps of the brush handle on the painted map, ink marks blurred; across the table the green-robed peace party exchange uneasy glances."],
      "a brush handle tapping wood three times, a chuckle, rising murmurs, a low drum",
      "the brush handle resting on the map, uneasy glances across the table",
      "Function: Hook, the Song court is sure Đại Việt has only three choices. Emotion: arrogance.",
      label="Biện Kinh · năm 1075 · dựng lại"),
    K("HK", "narr", "Nhưng họ chọn / đường thứ tư: / không chờ giặc đến cửa, / mà sang tận nhà giặc.",
      ["Aerial, 24mm, starting inside the mist: the camera sinks through the white haze and the first bows of the Lý fleet slide out of it, then dozens more in long lines.",
       "Cut to. Wide, 35mm, low over the water, slow motion: oars dip in silence as the fleet glides toward the dark walls of Khâm Châu with a few faint lanterns."],
      "a single deep drum beat, then oars dipping in silence, soft surf, low strings rising",
      "the fleet gliding toward the dark walls",
      "Function: The turn, the fourth road. Emotion: awe, surprise.", label="Biển Khâm Châu · cuối năm 1075"),
    K("UA", "narr", "Khâm Châu, Liêm Châu / thất thủ. / Ung Châu / bị vây bốn mươi hai ngày… / rồi cũng mất.",
      [(0, 3.5, "Close, 85mm, slow motion, dawn: rows of drummers strike the huge war drums at once, dust jumping off the drum skins."),
       (3.5, 7, "Cut to. Wide, 24mm, slow motion, tracking up the ramp: the dense wall of Lý rattan shields surges up the earth ramp toward the crenellations like a wave."),
       (7, 10, "Cut to. Crane rising over the parapet: the shield wall pushes over the top, the Song defenders step back and lower their spears, the sun breaks over the wall; no weapon touches a body, nobody falls.")],
      "huge war drums, a rising roar, wind, a low male choir",
      "the shield wall on top of the wall, the sun breaking behind",
      "Function: Escalation, the cities fall. Emotion: overwhelming power, no celebration of death.",
      label="Ung Châu · năm 1076", combat=True),
    K("NS", "than", "Nam quốc sơn hà / Nam đế cư. / Tiệt nhiên định phận / tại thiên thư.",
      ["Aerial, 24mm, night, very slow: on the north bank the vast Song army stands halted in a sea of torches at the edge of the river; across the dark water the long earth rampart with rows of bamboo stakes, silent.",
       "Cut to. Wide, 35mm, night, slow push-in: on the south bank behind the rampart a small old temple glows with candlelight, incense smoke drifting out of its open doors over the kneeling Lý soldiers."],
      "wind over the water, crackling torches far away, then a deep temple bell and the solemn chant",
      "the candlelit temple behind the rampart, the torches across the river",
      "Function: The wall that does not move, the poem. Emotion: awe, resolve.",
      dem=True, label="Sông Như Nguyệt · đầu năm 1077"),
    K("NB", "tu", "Đi đánh Tống / em mang ba thứ: / cái khiên, nồi hồ / và cái bụng đói. / Về nhà… / còn mỗi cái bụng đói.",
      "Medium, 50mm, golden late light on the rampart: Anh Tư sits on the earth wall with his rattan shield, counts the three things on his fingers to the camera, holds up the empty glue pot, then pats his stomach on the last words with a tired, honest grin; the squad leader passes behind without a word; only Anh Tư speaks.",
      "wind over the river, a distant drum, a stomach rumble on the last word",
      "Anh Tư patting his stomach with a tired grin",
      "Function: The soldier's-eye view and the series' humor (callbacks to the glue pot and the rice). Emotion: warmth, dry humor."),
    K("TD", "lao", "Ba đường / ta tính cho họ, / họ không đi đường nào. / Giờ thì ta… / chỉ còn một đường: / giảng hòa.",
      ["Medium, 85mm, slow push-in: on the right side of the map table an old peace-party official in a green robe lays his brush down on the map and speaks quietly, the rain behind him, the blurred figure of the emperor on the far throne.",
       "Cut to. Wide, 35mm: the whole hall in the grey rainy light, the war party with lowered heads, the blurred emperor far away; nobody moves."],
      "rain on the roof tiles, a brush laid on paper, one distant bell",
      "the silent hall in the rain, the blurred emperor far away",
      "Function: Ending, the three roads come back. Emotion: sober respect.",
      label="Biện Kinh · năm 1077 · dựng lại"),
]

NG.EPS[KEY] = NG.ep(KEY, "", "trailer-60-giay", "Ba đường hay đường thứ tư?",
                    "1075-1077, Đại Việt and Song", "", "", [], [],
                    ["**Sử chép (A):** cuối năm 1075 quân Lý chiếm Khâm Châu, Liêm Châu, vây Ung Châu 42 ngày; đầu năm 1077 "
                     "quân Tống dừng ở sông Như Nguyệt; hai bên giảng hòa, quân Tống rút về.",
                     "**Truyền thuyết:** bài thơ *Nam quốc sơn hà* vang trong đền bên sông (tương truyền).",
                     "**Hư cấu (dựng lại):** lời quan lại triều Tống (nhân vật không tên), Anh Tư. Video không nêu số quân, "
                     "không nêu số thương vong, không quay người chết."],
                    NG.dang("Như Nguyệt 1077, trailer",
                            "Triều Tống tin Đại Việt chỉ có ba đường: giữ thành, xin hàng, hoặc chạy lên núi. Họ chọn đường "
                            "thứ tư 🌊 Khâm Châu, Liêm Châu, Ung Châu… rồi sông Như Nguyệt và bài thơ Nam quốc sơn hà. Còn "
                            "Anh Tư: đi mang ba thứ, về còn mỗi cái bụng đói.",
                            "Nếu là bạn, bạn chọn đường nào?",
                            "Loạt Như Nguyệt 1077: 10 tập lớn lúc 19h, 10 tập nhỏ lúc 12h ⚔️ Xem tập 1 \"Ngồi yên đợi giặc?\" 👇",
                            ["(Về ba đường) \"Câu ba đường là lời dựng lại, thể hiện việc triều Tống coi nhẹ Đại Việt.\"",
                             "(Về bài thơ) \"Nam quốc sơn hà gắn với trận Như Nguyệt theo truyền thuyết; nguồn gốc còn bàn.\""],
                            "như nguyệt 1077, lý thường kiệt, nam quốc sơn hà, trailer", icon="🎬",
                            alt=["Ba đường / hay đường thứ tư?", "Họ chỉ có ba đường… / họ chọn đường thứ tư"]))
NG.EPS[KEY].update(loai="trailer", so_tieu_de=False,
                   dat_xem_db="trailer 60 giây, đăng trước tập 1 · 6 clip")

T.EPS[KEY] = dict(
    clips=[dict(c, chuyen=None) for c in CLIPS],
    hook="Ba đường / hay đường thứ tư?", end="Như Nguyệt 1077 / 19h mỗi tối →",
    era="1075-1077, Đại Việt and Song",
    mo_ta=NG.EPS[KEY]["dang"]["mo_ta"], ghim=NG.EPS[KEY]["dang"]["ghim"],
    mach=["**60 giây, mạch \"ba đường\":** quan trẻ triều Tống gõ bản đồ ba lần: \"họ chỉ có ba đường\" (gieo; vua xa mờ trên ngai) → hạm đội ra khỏi sương: \"họ chọn đường thứ tư, sang tận nhà giặc\" (đảo chiều).",
          "Tổng công thành Ung Châu rạng sáng (quay chậm, không ai ngã) → đêm sông Như Nguyệt: đại quân Tống dừng trước hàng cọc tre, đền bên sông, giọng đọc \"Nam quốc sơn hà\".",
          "Nhịp cười: Anh Tư \"mang ba thứ: khiên, nồi hồ, bụng đói… về còn mỗi bụng đói\" (gọi lại chữ \"ba\" và các tập) → lão thần: \"ba đường ta tính cho họ, họ không đi đường nào; giờ ta chỉ còn một đường: giảng hòa\" (callback clip 1)."],
)
T.EPS[KEY]["clips"][-1]["chuyen"] = "fadeblack:0.5"

if __name__ == "__main__":
    T.build(KEY)
