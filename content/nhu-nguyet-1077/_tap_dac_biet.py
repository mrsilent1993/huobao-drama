"""Như Nguyệt 1077, tập đặc biệt: Công thành Khâm Châu, Liêm Châu (03/12/2026, anh đặt).

6 clip, khoảng 58 giây, thuần cảnh lớn: đổ bộ Khâm Châu trong sương → cổng thành → thủy bộ cùng tiến → đêm công thành
Liêm Châu → rạng sáng trên mặt thành. Dùng lại bộ dựng của _tap_chinh.py (luật vua, HARD RULES, ảnh mẫu, phụ đề).
Chạy: python3 _tap_dac_biet.py
"""
import _nguon as NG
import _tap_chinh as T
from _tap_chinh import K

KEY = "db1"

T.SC.update({
    "HK": NG.S("Biển Khâm Châu rạng sáng, hạm đội áp sát",
               "SCENE HK: grey dawn over a calm sea thick with low mist; a great fleet of Lý wooden war boats with rowers "
               "and matting sails glides out of the mist in long lines toward a dark coast, where the brick walls of the "
               "port town of Khâm Châu show a few faint lanterns; no one on the walls has seen them yet.",
               "Epic aerial cinematic shot at grey dawn of a great fleet of wooden war boats with rowers and matting sails "
               "gliding out of thick low sea mist in long lines toward a dark coast with the brick walls of a walled port "
               "town and a few faint lanterns",
               "oars dipping in silence, soft surf, a deep low drone, a distant gull"),
    "DL": NG.S("Thủy bộ cùng tiến sang Liêm Châu",
               "SCENE DL: daytime on the Song coast, golden dusty light; a long column of Lý foot soldiers with rattan "
               "shields and spears marches along a coastal road between green hills and the sea, while a line of Lý war "
               "boats sails parallel to them just offshore.",
               "Epic aerial cinematic shot in golden dusty daylight of a long column of foot soldiers with rattan shields "
               "and spears marching along a coastal road between green hills and the sea, a line of wooden war boats "
               "with matting sails sailing parallel just offshore",
               "marching feet, war drums, wind, oars"),
    "LC": NG.S("Đêm công thành Liêm Châu",
               "SCENE LC (keep IDENTICAL in every clip of this scene): night at the brick walls of Liêm Châu lit by "
               "hundreds of torches; on the wall Song defenders in red-brown padded coats and a few in dark iron lamellar "
               "hold crossbows and spears behind the parapet; below, a wall of Lý rattan shields pushes a heavy wooden "
               "ram on wheels toward the great gate while bamboo ladders rise against the wall.",
               "Epic cinematic night shot of tall brick city walls lit by hundreds of torches, defenders in padded coats "
               "behind the parapet, below a wall of round rattan shields pushing a wooden ram on wheels toward a great "
               "gate, bamboo ladders rising against the wall",
               "drums, shouting, the ram's dull thuds, crackling torches, a low choir"),
    "LD": NG.S("Rạng sáng trên mặt thành Liêm Châu, Anh Tư",
               "SCENE LD: sunrise on top of the brick wall of Liêm Châu after the night; the torches are out and smoking "
               "softly; exhausted Lý soldiers sit along the parapet with their shields; beyond the wall the sea shines "
               "gold; nobody is hurt; Anh Tư sits on the parapet catching his breath.",
               "Cinematic sunrise shot on top of a brick city wall, smoking burnt-out torches, exhausted soldiers sitting "
               "along the parapet with round rattan shields, the sea shining gold beyond, {FACE}, sitting on the parapet "
               "catching his breath",
               "morning wind, gulls, distant surf, the bamboo flute motif"),
})
T.DEM |= {"HK", "LC", "LD"}

CLIPS = [
    K("HK", "narr", "Cuối năm 1075, / trong sương sớm, / chiến thuyền Lý / áp sát Khâm Châu. / Bên kia, không ai ngờ / giặc đến từ biển.",
      ["Aerial, 24mm, starting inside the mist: the camera sinks through the white haze and the first bows of the fleet slide out of it below, then dozens more in long lines.",
       "Cut to. Wide, 35mm, low over the water: the fleet glides silently toward the dark coast, the faint lanterns of the walled town ahead."],
      "oars dipping in silence, soft surf, a deep low drone", "the fleet gliding toward the dark walls",
      "Function: Opening spectacle, the surprise from the sea. Emotion: awe, tension.", label="Khâm Châu · cuối năm 1075"),
    K("KC", "cai", "Lên bờ! / Khiên trên đầu, / không ai được la! / Đến cổng thành / trước khi trời sáng!",
      ["Medium, 50mm, handheld at water level: the squad leader jumps from the bow into the chest-deep surf, turns and gives the order in a hard low voice to the men behind him.",
       "Cut to. Wide, 24mm, slow crane rising: hundreds of soldiers leap from the boats into the surf one after another and wade ashore in silence with rattan shields over their heads toward the dark walls."],
      "splashing, hulls hissing on sand, a hard low voice, surf", "the wave of soldiers wading ashore toward the walls",
      "Function: The landing, discipline in silence. Emotion: tension, momentum."),
    K("KC", "narr", "Quân Tống / không kịp đóng cổng. / Khi trời vừa sáng, / Khâm Châu / đã đổi chủ.",
      ["Handheld, 35mm, through the open brick gate: Lý soldiers flood into the street; the half-asleep Song guards in padded coats stand up, see the shields and spears filling the street and slowly put down their spears.",
       "Cut to. Wide, 24mm, from above the gate at sunrise: the first light falls on the street full of Lý shields; townspeople peek out of doorways; nobody is hurt."],
      "running feet on stone, a dropped spear clattering, then silence and a rising choir", "the street full of Lý shields at sunrise",
      "Function: Swift victory without bloodshed. Emotion: surprise, awe."),
    K("DL", "narr", "Không dừng lại, / thuyền đi ngoài biển, / bộ binh đi ven bờ, / cùng tiến về Liêm Châu.",
      ["Aerial, 24mm, fast tracking along the coast: the long column of foot soldiers marches on the coastal road in golden dust.",
       "Cut to. Aerial, 35mm, rising and turning: the war boats sail parallel offshore, sails full, the column and the fleet moving as one toward the next walled town on the horizon."],
      "war drums driving, marching feet, wind in the sails", "the column and the fleet moving as one",
      "Function: Momentum between the two sieges. Emotion: power.", geo=True),
    K("LC", "qt", "Giữ cổng! / Viện binh chưa tới / thì một tấc tường / cũng không được bỏ!",
      ["Medium, 85mm telephoto, on the wall: a Song officer in dark lamellar, sweat and soot on his face, shouts the order along the parapet to his men, steady and brave; the defenders brace their crossbows.",
       "Cut to. Wide, 24mm, slow motion, from below: the wall of Lý rattan shields pushes the heavy ram to the gate, the gate shudders with a dull thud, bamboo ladders rise against the wall in the torchlight."],
      "drums, the ram's dull thud, shouting, crackling torches", "the gate shuddering under the ram in the torchlight",
      "Function: The night assault; the defenders shown as brave men. Emotion: intensity, respect.",
      label="Liêm Châu · mấy ngày sau", combat=True),
    K("LD", "tu", "Hai thành / trong mấy ngày. / Ai hỏi em đánh thế nào, / em chỉ nhớ: / chạy theo cai đội… / và không được la.",
      "Medium, 50mm, sunrise on the wall: Anh Tư sits on the parapet, soot on his face, catching his breath, and speaks to the camera with a tired, honest smile; on the last words the squad leader walks past behind him and claps him once on the shoulder without a word; only Anh Tư speaks.",
      "morning wind, gulls, distant surf, the bamboo flute motif", "Anh Tư on the parapet, the sea shining gold behind",
      "Function: Ending, the soldier's-eye view, callback to the landing order. Emotion: relief, dry humor."),
]

NG.EPS[KEY] = NG.ep(KEY, "", "dac-biet-cong-thanh-kham-chau-liem-chau", "Công thành Khâm Châu, Liêm Châu",
                    "late 1075, the Lý army on the Song coast", "", "", [], [],
                    ["**Sử chép (A):** cuối năm 1075 thủy quân Lý đổ bộ, chiếm Khâm Châu, vài ngày sau chiếm Liêm Châu, rồi cùng "
                     "bộ binh tiến về Ung Châu (*Đại Việt sử ký toàn thư*, *Việt sử lược*; *Tống sử* cũng chép).",
                     "**Sử chép (B):** quân Tống ở Khâm Châu không ngờ bị đánh từ biển nên thành mất gần như không kịp chống cự.",
                     "**Hư cấu (dựng lại):** cách đánh cụ thể ở Liêm Châu (đêm, đâm cổng, thang tre), lời quan quân Tống, cai đội, "
                     "Anh Tư. Video không nêu số quân, không nêu số thương vong, không quay người chết."],
                    NG.dang("Công thành Khâm Châu, Liêm Châu",
                            "Cuối năm 1075, trong sương sớm, chiến thuyền Lý áp sát Khâm Châu. Quân Tống không kịp đóng cổng 🌊 "
                            "Không dừng lại, thủy bộ cùng tiến, đêm công thành Liêm Châu dưới ánh đuốc. Còn Anh Tư: hai thành "
                            "trong mấy ngày, nhớ mỗi một việc… chạy theo cai đội và không được la.",
                            "Bạn có biết vì sao quân Lý đánh sang đất Tống trước không?",
                            "Tập đặc biệt của loạt Như Nguyệt 1077 ⚔️ Xem tập 1 \"Ngồi yên đợi giặc?\" để biết vì sao quân Lý sang đây 👇",
                            ["(Về trận) \"Cuối năm 1075 quân Lý chiếm Khâm Châu rồi Liêm Châu; sử Việt và Tống sử đều chép.\"",
                             "(Về số quân) \"Các nguồn ghi khác nhau nên video không nêu con số.\"",
                             "(Về cảnh đánh đêm) \"Cảnh công thành Liêm Châu là dựng lại; sử chỉ chép thành bị chiếm.\""],
                            "khâm châu, liêm châu, công thành, 1075, thủy quân nhà lý", icon="🏯",
                            alt=["Khâm Châu, Liêm Châu / mất trong mấy ngày", "Đổ bộ trong sương / không ai được la"]))
NG.EPS[KEY].update(loai="tập đặc biệt", so_tieu_de=False,
                   dat_xem_db="tập đặc biệt, đăng tùy chọn (gợi ý: tối ngày 2, sau tập Khâm Châu, Liêm Châu) · 6 clip")

T.EPS[KEY] = dict(
    clips=[dict(c, chuyen=None) for c in CLIPS],
    hook="Hai thành Tống / thất thủ / trong mấy ngày", end="Follow để xem / loạt Như Nguyệt 1077 →",
    era="late 1075, the Lý army on the Song coast",
    mo_ta=NG.EPS[KEY]["dang"]["mo_ta"], ghim=NG.EPS[KEY]["dang"]["ghim"],
    mach=["**Thuần cảnh lớn, quay chậm phần lớn:** hạm đội ra khỏi sương áp sát Khâm Châu (dẫn chuyện) → cai đội: \"lên bờ, khiên trên đầu, không ai được la\" (gieo) → cổng Khâm Châu mở, lính Tống buông giáo, không ai bị thương.",
          "Thủy bộ cùng tiến dọc bờ biển (cảnh trên cao) → đêm công thành Liêm Châu: quan quân Tống \"một tấc tường cũng không được bỏ\" (đối phương dũng cảm, dựng thông cảm), khiên tre đẩy xe đâm cổng, thang tre dựng lên.",
          "Kết rạng sáng trên mặt thành: Anh Tư \"hai thành trong mấy ngày… em chỉ nhớ: chạy theo cai đội, và không được la\" (callback lệnh ở clip 2); cai đội vỗ vai."],
)
T.EPS[KEY]["clips"][-1]["chuyen"] = "fadeblack:0.5"

if __name__ == "__main__":
    T.build(KEY)
