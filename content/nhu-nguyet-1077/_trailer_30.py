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


CHAM = ("BUILD-UP PACING: one long, slow, majestic shot (or two), heavy and patient like the calm before a storm; the music "
        "and drums build underneath; no fast cutting yet. ")


def vo(sc, text, shots, audio, final, fn, giu, nhanh_=True, who="lkvo", **kw):
    shots = nhanh(*shots) if nhanh_ else [(a, b, (CHAM if i == 0 else "") + t) for i, (a, b, t) in enumerate(shots)]
    return dict(K(sc, who, text, shots, audio, final, fn, slow=False, **kw), giu=giu)


# 03/12: anh gửi 3 ảnh đoạn 1:21-2:00 của trailer mẫu: đại quân tập võ đồng loạt dưới nắng vàng bụi (nhìn từ trên cao,
# bóng đổ dài) → tướng đứng xem sau đám cỏ cao, tiền cảnh lính nhòe → tướng đi dọc hàng giáo lúc hoàng hôn, núi đá phía
# sau → chuẩn bị xung trận; có giọng đọc, nhạc trống hào hùng, một cảnh dồn lên rồi mới bùng nổ.
T.SC.update({
    "LV": NG.S("Bãi luyện quân nhà Lý, nắng vàng bụi",
               "SCENE LV (keep IDENTICAL in every clip of this scene): a wide beaten-earth training ground of the Lý army in "
               "1075, framed by a low wooden fence, green limestone hills in the golden haze behind; hundreds of Lý foot "
               "soldiers in short brown and indigo cotton jackets, barefoot, topknots, stand in perfectly straight rows and "
               "drill spear stances in unison, long spears all at the same angle; low golden sun, dust hanging in the air, "
               "long hard shadows on the ground.",
               "Epic high-angle cinematic shot of a wide beaten-earth training ground framed by a low wooden fence, hundreds "
               "of foot soldiers in perfectly straight rows in the same lunging spear stance, long spears all at the same "
               "angle, low golden sun, dust in the air, long hard shadows, green limestone hills in the haze behind",
               "a war drum on every movement, a hundred voices shouting one syllable at once, wind"),
    "HQ": NG.S("Đại quân dàn trận lúc hoàng hôn, núi đá vôi",
               "SCENE HQ (keep IDENTICAL in every clip of this scene): dusk on a grassy plain before towering limestone "
               "karst mountains in blue haze, a lone pine on the left; blocks of Lý spearmen with round rattan shields stand "
               "in silent ranks, spears upright like a forest; tall wild grass in the foreground; warm low sun from the "
               "left, cool blue shadows; a Lý officer (fictional, not a real general) in a dark leather lamellar vest over an "
               "indigo jacket, no helmet, walks slowly along the front of the ranks.",
               "Epic cinematic dusk shot of a grassy plain before towering limestone karst mountains in blue haze, a lone pine "
               "tree, blocks of spearmen with round rattan shields standing in silent ranks with spears upright like a "
               "forest, tall wild grass in the foreground, an officer in a dark leather lamellar vest walking along the front",
               "wind in the grass, a slow deep drum, a horse snorting far away"),
})

CLIPS = [
    vo("LV", "Ngồi yên đợi giặc…",
       [(0, 10, "High angle, 24mm, very slow crane down and sideways: hundreds of Lý soldiers in straight rows thrust their spears in perfect unison, step, turn and thrust again, each movement on one drum beat with one shout; their long shadows sweep across the golden dust together.")],
       "a war drum on every movement, a hundred voices shouting one syllable at once, heroic strings starting low",
       "the rows of soldiers frozen in the same spear stance, long shadows", "Function: Build-up, discipline. Emotion: awe, calm power.",
       (0, 7), nhanh_=False, label="Đại Việt · năm 1075"),
    vo("HQ", "sao bằng / đem quân ra trước",
       [(0, 10, "Telephoto, 200mm, very shallow depth of field, through the tall wild grass: in the out-of-focus foreground the heads of soldiers in the ranks; in sharp focus behind them two Lý officers (fictional, no helmets, dark leather lamellar vests) stand among the grass and watch the army in grave silence, the low sun on their faces.")],
       "wind in the grass, a slow deep drum, the music rising", "the two officers watching in the low sun",
       "Function: Build-up, the commanders. Emotion: gravity, resolve.", (0, 5), nhanh_=False),
    vo("HQ", "chặn mũi nhọn / của giặc.",
       [(0, 10, "Low angle, 35mm, slow tracking beside him: the Lý officer walks slowly along the front of the silent ranks of spearmen at dusk, the towering limestone karst mountains in blue haze behind, spears upright like a forest; he does not speak.")],
       "footsteps in the grass, the drum getting faster, the choir entering", "the officer before the ranks and the mountains",
       "Function: Build-up peak. Emotion: tension rising.", (0, 5), nhanh_=False),
    vo("HQ", "Giáo… / hạ!",
       [(0, 1.6, "Medium, 50mm: the squad leader turns to the ranks and roars the order."),
        (1.6, 3.5, "Cut to. Wide, 24mm, low: the whole front of the army lowers its spears at once in one wave, a forest of points tipping forward toward the camera."),
        (3.5, 10, "Cut to. The ranks hold, spears levelled, breathing.")],
       "a roar, a hundred spears clattering down at once, the music hits", "the levelled spears pointing at the camera",
       "Function: The trigger. Emotion: explosion begins.", (0, 3.5), who="cai"),
    vo("HQ", "Đất này…",
       [(0, 1, "Close, 85mm: rows of drummers strike huge war drums at once."),
        (1, 2, "Cut to. Wide, 24mm, low: the ranks break into a run across the plain, dust exploding up."),
        (2, 3, "Cut to. Aerial, fast: the whole army pours across the grass toward the mountains like a flood."),
        (3, 10, "Cut to. The army running on in the dust.")],
       "the drums at full speed, a huge roar, the choir at full strength", "the army pouring across the plain",
       "Function: Explosion. Emotion: overwhelming power.", (0, 3)),
    vo("UA", "có chủ.",
       [(0, 1, "Wide, 24mm, fast tracking up the earth ramp at dawn: the wall of Lý rattan shields surges toward the crenellations."),
        (1, 2, "Cut to. Close, 50mm: bare feet driving up the earth ramp, dust flying."),
        (2, 3.2, "Cut to. Crane rising over the parapet: the shield wall pours over the top, the defenders step back and lower their spears; no weapon touches a body, nobody falls."),
        (3.2, 10, "Cut to. The sun breaking over the wall.")],
       "drums, a roar, the choir", "the shield wall on top of the wall at sunrise",
       "Function: Explosion, the walls fall. Emotion: overwhelming power, no celebration of death.", (0, 3.2), combat=True),
    dict(K("HQ", "than", "Nam quốc sơn hà / Nam đế cư.",
           [(0, 10, "Aerial, 24mm, slow rise: the whole Lý army stands still again in endless ranks on the plain at dusk before the limestone mountains, spears upright, dust settling in the last golden light.")],
           "the music cutting to silence, then a deep temple bell and the solemn chant, one final drum", "the whole army before the mountains at dusk",
           "Function: Ending and title. Emotion: awe, certainty.", slow=False), giu=(0, 5.5)),
]
# dồn nén: giọng vào muộn hơn, để cảnh đứng một nhịp trước đã
for _c in CLIPS[:3]:
    _c["line"] = (round(_c["line"][0] + 1.6, 1), round(_c["line"][1] + 1.6, 1))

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
NG.EPS[KEY].update(loai="trailer", so_tieu_de=False, dat_xem_db="trailer 30 giây dồn nén rồi bùng nổ (theo trailer mẫu), đăng ngày 0, ghim đầu trang · 7 clip")

T.EPS[KEY] = dict(
    clips=[dict(c, chuyen=None) for c in CLIPS], chuyen_chung="cat",
    hook="Như Nguyệt 1077", end="Như Nguyệt 1077 / 19h mỗi tối →",
    era="1075-1077, Đại Việt and Song",
    mo_ta=NG.EPS[KEY]["dang"]["mo_ta"], ghim=NG.EPS[KEY]["dang"]["ghim"],
    mach=["**30 giây, theo đoạn 1:21-2:00 của trailer mẫu anh gửi (dồn nén rồi bùng nổ):** giọng Lý Thường Kiệt ngoài hình đọc liền một câu theo lời sử chép \"ngồi yên đợi giặc, sao bằng đem quân ra trước chặn mũi nhọn của giặc\", nhạc trống hào hùng dâng dần.",
          "Dồn nén (3 cảnh dài, chậm): đại quân tập giáo đồng loạt trên bãi luyện nắng vàng bụi, bóng đổ dài (quay từ trên cao) → hai quan võ nhìn qua đám cỏ cao, tiền cảnh lính nhòe → một quan võ đi dọc hàng giáo lúc hoàng hôn, núi đá vôi phía sau.",
          "Bùng nổ (cắt 1 giây một cú máy): cai đội hô \"giáo… hạ!\", cả rừng giáo hạ xuống → trống, đại quân lao đi trong bụi: \"đất này…\" → tường khiên tràn lên thành Ung Châu: \"có chủ\" → nhạc tắt, toàn quân đứng lặng trước núi, giọng đọc \"Nam quốc sơn hà / Nam đế cư\", chữ kết."],
)
T.EPS[KEY]["clips"][-1]["chuyen"] = "fadeblack:0.5"

if __name__ == "__main__":
    T.build(KEY)
