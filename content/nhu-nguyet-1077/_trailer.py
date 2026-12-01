#!/usr/bin/env python3
"""Trailer "Như Nguyệt 1077" (làm lại lần 3, 30/11) theo skill cinematic-director-video (smixs/visual-skills, CC BY 4.0:
dàn dựng trước, cú pháp sau), giữ phần khóa tông màu và âm thanh từng nhịp của skill shortfilm-prompt và khoảnh khắc
nguyên nhân → kết quả của skill Seedance. 8 clip Muse, khoảng 79 giây.

Năm điểm neo (dramaturgy §13):
- Cảm xúc: sự kiên định của người giữ nhà trước sức ép.
- Hình ảnh lặp lại: CÂY CỌC TRE. Clip 4 cắm cọc → clip 5 bị đe dọa → clip 6 nứt → clip 7 được buộc lại → clip 8 bàn tay
  Anh Tư đặt lên nó.
- Âm thanh lặp lại: tiếng BÚA SẮT nện đe bên Tống (clip 1, 5) đối lại tiếng VỒ GỖ gõ cọc tre bên Lý (clip 4, 7, 8).
- Điểm gãy: đêm vượt sông, cọc tre nứt (clip 6), cắt đen, im lặng.
- Hình cuối: bàn tay Anh Tư đặt trên cây cọc nứt đã buộc dây, dòng sông trong sương.
Địa hình cố định: phía Tống luôn ở xa / phía trên khung hình; lũy nhà Lý luôn ở tiền cảnh, phía dưới khung hình.
Chạy: python3 _trailer.py → nn1077-trailer.md + nn1077-trailer.plan.txt + Word + zip prompt txt
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "bach-dang-1288"))

from _tap3 import FACE, V_TU, SO_RULE  # noqa: E402
from _tap8 import V_NARR  # noqa: E402
from series import loi_muse, tieng_viet  # noqa: E402

BASE = "nn1077-trailer"

MULTI = ("Important direction: this must be a clearly edited multi-shot sequence with visible hard cuts between the "
         "shots listed below. Do not generate a single continuous take. Each shot has a different camera angle and "
         "framing. The tone is an epic historical war trailer.")
SINGLE = "Important direction: one continuous take, no cuts, slow and quiet."
STYLE = ("Visual style, locked for every clip (bản 4): the cinematic reveal-trailer look of a big-budget historical "
         "strategy game, but photorealistic live-action with real actors, real fire and mud: night, dusk or dawn; deep black "
         "shadows; warm torchlight against cold blue moonlight; thick smoke, floating embers, god rays; silhouettes against "
         "fire; shallow depth of field; rich film grain; warm-orange and teal grade; IMAX anamorphic look, 24mm wides, 50mm "
         "and 85mm closer shots, 100mm macro inserts. Handheld shot. Throughout, maintain an extremely subtle, breath-like "
         "camera float to enhance presence.")
STYLE_DAY = ("Visual style for this DAYTIME clip (bản 5, 02/12): the daylight reveal-trailer look of a big-budget "
             "historical strategy game, but photorealistic live-action: warm golden-beige dusty light, soft haze and heat "
             "shimmer, low contrast, desaturated earth tones with dull red-brown accents; long telephoto lenses (200-400mm) "
             "that compress massed formations into a wall of men; very shallow depth of field, the background a soft blur "
             "of ranks; slow lateral tracking and slow push-ins; rich film grain, IMAX anamorphic look. Handheld shot. "
             "Throughout, maintain an extremely subtle, breath-like camera float to enhance presence.")
DAY = {"B", "D", "E", "H"}  # cảnh ngày theo kiểu trailer ban ngày; còn lại giữ kiểu đêm ánh đuốc (bản 4)

SLOW = ("SLOW MOTION: the whole clip is shot at a high frame rate and played about four times slower: embers drift, "
        "smoke curls, sparks and water drops hang in the air, cloth and hair move heavily; the narration stays at normal "
        "speed over the slow images.")
GEO = ("Geography, kept in every shot: the Song side is always far away or at the top of the frame; the Lý earth rampart "
       "with bamboo stakes is always in the foreground at the bottom of the frame; the river runs across the frame "
       "between them.")
GUARD = ("LÝ ARMY 1075-1077: topknot or short hair, black-lacquered teeth, bare feet, short brown and indigo cotton jackets and knee-length trousers; mostly NO armor (a few officers: dark leather lamellar vest, bronze arm and shin guards); long spears, single-edged sabres, crossbows, round rattan shields. NO metal helmets, NO plate armor on Lý soldiers. "
         "SONG ARMY 1076-1077: knee-length padded cloth coats in dull red-brown, brown and grey with a sash, wide-brimmed hats or soft cloth caps; only a few heavy infantry in dark iron lamellar with neck-guard helmets; large crossbows, long spears; wooden TRACTION trebuchets pulled by men on ropes, NO counterweight. NO plate armor, NO queue, NO Mongol fur hats, NO writing on clothes. "
         "The young Lý king never appears; General Lý Thường Kiệt "
         "is seen ONLY from behind. No text, no subtitles, no logos, NO FLAGS OR BANNERS, no blood, no gore, no dead "
         "bodies, nobody killed on screen, no children, no game-engine look, no plastic skin, no posing for the camera, "
         "no sword fencing, no weapon touching a body.")
NARR = V_NARR + "; a grave legend-teller who leaves long silences between phrases, the SAME narrator voice in every clip"
CHANT = ("a deep, echoing, solemn male voice reciting slowly like a temple chant, OFF-SCREEN; nobody on screen moves "
         "their lips")
N = "the NARRATOR (off-screen voice-over)"

CLIPS = [
    dict(k="A", name="Phương Bắc mài gươm", label="Năm 1075", who=N, voice=NARR, multi=True,
         line=(1.0, 9.4, "Năm 1075… phương Bắc mài gươm. Họ nhìn xuống phương Nam."),
         subs=[(1.0, 4.8, "Năm 1075… / phương Bắc mài gươm."), (5.6, 9.4, "Họ nhìn xuống / phương Nam.")],
         img=("Night in a mountain valley, hundreds of forges and torches of a vast Song army camp stretching to the "
              "horizon, granaries piled with grain sacks, steel-blue shadows and warm torchlight, film grain, realistic, "
              "vertical 9:16."),
         story=("Hook. On the Song side of the border, a whole valley is forging weapons for a war in the south. Function: "
                "Establish the threat. Emotion: cold dread through scale."),
         shots=[(0.0, 3.5, "Macro insert, 100mm, static: a hammer strikes a red-hot spearhead on an iron anvil; one shower of "
                           "orange sparks; the smith's scarred knuckles whiten on the tongs; his breath steams in the cold air."),
                (3.5, 10.0, "Cut to. Wide, 24mm, slow crane up and back, motivated by the reveal: the forge is one of "
                            "hundreds; torches fill the valley to the horizon; granaries piled with grain sacks under "
                            "thatch; rows of soldiers asleep in their padded coats; the whole camp spreads toward the bottom of the "
                            "frame, toward the south.")],
         audio="near silence, cold wind, ONE metallic hammer clang on the anvil (the iron motif), then a very low sub-bass hum",
         final="the valley full of torches, spreading toward the bottom of the frame"),
    dict(k="B", name="Ông đi trước một bước", label="", chuyen="cat", who=N, voice=NARR, multi=True,
         line=(0.8, 9.2, "Có một người… không đợi giặc đến cửa. Ông đi trước… một bước."),
         subs=[(0.8, 5.0, "Có một người… / không đợi giặc đến cửa."), (5.8, 9.2, "Ông đi trước… / một bước.")],
         img=("Grey dawn on a choppy sea, from behind a broad general in a frayed dark cloak over scratched armor at the "
              "prow of a wooden war boat, hundreds of boats with patched matting sails behind in the mist, realistic, "
              "vertical 9:16."),
         story=("A general does not wait for the enemy; he sails first. Function: Power. Emotion: resolve. Character: "
                "General Lý Thường Kiệt, a broad-shouldered man near sixty in a frayed dark cloak over scratched armor, "
                "seen ONLY from behind, his face never visible."),
         shots=[(0.0, 5.0, "Medium, 50mm, from directly behind the general at the prow: sea spray soaks the frayed hem of "
                           "his cloak; his gloved hand tightens on the rope rail until the knuckles pale; he does not turn."),
                (5.0, 10.0, "Cut to. Wide, 24mm, low over the waves, camera rising, motivated by what he is looking "
                            "at behind him: hundreds of 15 m war boats with patched matting sails come out of the mist in "
                            "long lines, all heading toward the top of the frame, north; oars dip together.")],
         audio="waves slapping the hull, hundreds of oars dipping in one rhythm, low strings enter softly",
         final="the general from behind, the fleet filling the sea behind him"),
    dict(k="C", name="Bốn mươi hai ngày", label="Ung Châu", chuyen="cat", who=N, voice=NARR, multi=True,
         line=(1.0, 8.6, "Bốn mươi hai ngày… một tòa thành đứng vững… rồi đổ."),
         subs=[(1.0, 3.6, "Bốn mươi hai ngày…"), (4.0, 6.6, "một tòa thành đứng vững…"), (7.2, 8.6, "rồi đổ.")],
         img=("Night at the foot of a 10 m grey brick city wall, a roof of frayed rattan shields below, torches, an earth "
              "ramp of sacks rising against the wall, smoke, realistic, vertical 9:16."),
         story=("A 42-day siege of a walled Song city, Ung Châu, ends when the earth ramp reaches the top. Function: "
                "Pressure then Impact. Emotion: grinding endurance. No one is shown hurt."),
         shots=[(0.0, 4.0, "Low angle, 24mm, at the foot of the 10 m brick wall, five times a man's height: stones and "
                           "arrows fall; a tight roof of frayed rattan shields shudders with dull thuds and dust rains "
                           "through the gaps; under it one soldier's jaw locks, his shoulder braced against the shield."),
                (4.0, 7.0, "Cut to. Insert, 85mm: dirt-caked hands pass an earth sack up a human chain; the sack lands "
                           "on the ramp; in a dissolve the ramp is higher, night after night."),
                (7.0, 8.6, "Cut to. Wide, 24mm: a line of torches crests the top of the wall.")],
         audio="dull thuds on rattan, shovels, a rising sub-bass; ONE deep impact exactly on the last words; then silence",
         final="black (hard cut to black at 8.6 seconds)"),
    dict(k="D", name="Chọn một dòng sông", label="Sông Như Nguyệt", chuyen="cat", who=N, voice=NARR, multi=False,
         line=(1.2, 7.4, "Rồi ông trở về… và chọn một dòng sông."),
         subs=[(1.2, 3.8, "Rồi ông trở về…"), (4.4, 7.4, "và chọn một dòng sông.")],
         img=("Dawn mist over a winding brown river about 100 m wide through a green plain, on the near bank lines of "
              "muddy men driving sharpened bamboo stakes into a new earth rampart, steel-blue light, realistic, vertical "
              "9:16."),
         story=("The pause before the storm: back home, men silently build a line of bamboo stakes along one river. "
                "Function: Establish the anchor object, the bamboo stake. Emotion: quiet resolve."),
         shots=[(0.0, 10.0, "One slow continuous drone glide, 24mm, low over the misty brown river about 100 m wide, then "
                            "turning along the near bank, motivated by the sound of the mallets: long lines of men, muddy to "
                            "the knees, drive sharpened bamboo stakes taller than a man into a new 3 m earth rampart; in the "
                            "foreground one man swings a wooden mallet, exhales a cloud of breath, and sets the next stake "
                            "with both hands; the rampart follows every bend of the river into the mist.")],
         audio="almost silent: water, birds, the dull wooden KNOCK of a mallet on bamboo (the bamboo motif), three times; "
               "a lonely bamboo flute plays a few notes",
         final="the line of bamboo stakes following the river into the mist"),
    dict(k="E", name="Như mây đen", label="", chuyen="cat", who=N, voice=NARR, multi=True,
         line=(1.0, 7.0, "Họ kéo đến… như mây đen. Bên kia sông."),
         subs=[(1.0, 4.4, "Họ kéo đến… / như mây đen."), (5.4, 7.0, "Bên kia sông.")],
         img=("Golden dusty daylight on the north bank of a river, telephoto shot: in the foreground, in profile, an unnamed "
              "Song commander in ornate dark iron lamellar armor with a long black cloak and a tall black Song official's hat, "
              "a thin grey beard, standing still; beside him, lower in the frame, a young aide in a pale blue robe; behind "
              "them, compressed by the long lens into a soft blur, endless ranks of Song soldiers in red-brown padded coats "
              "and wide-brimmed hats filling the plain in dust haze, no flags, realistic, vertical 9:16."),
         story=("The Song army arrives on the far bank. Function: Power then Pressure. Emotion: the cold weight of numbers. "
                "Staging: an unnamed Song commander (not a real named general) stands in profile in the foreground, his aide "
                "beside him; the endless army behind him."),
         shots=[(0.0, 5.0, "Telephoto, 300mm, slow lateral track: in the foreground, in profile, the Song commander in ornate "
                           "dark iron lamellar armor, long black cloak and tall black hat stands still, chin raised, eyes "
                           "narrowed against the dust; the young aide in a pale blue robe glances up at him and lowers his head; "
                           "behind them endless ranks of soldiers in red-brown padded coats fill the plain, a soft blur in the "
                           "golden haze."),
                (5.0, 7.5, "Cut to. Telephoto, 400mm, compressed: the front ranks march forward in step toward the river "
                           "bank, dust rising from thousands of feet, wide-brimmed hats bobbing, crossbows on shoulders."),
                (7.5, 10.0, "Cut to. Medium, 50mm: twenty men haul on the ropes of a 12 m wooden traction trebuchet, its long "
                            "arm swings up and a stone the size of a cooking pot flies toward the river; cut on the release.")],
         audio="marching like distant thunder, the creak of armor and leather, rope creak, the whoosh of the stone; drums and "
               "choir rise sharply",
         final="the stone in mid-air over the river, the endless army behind"),
    dict(k="F", name="Một đêm, họ vượt sông", label="", chuyen="cat", who=N, voice=NARR, multi=True,
         line=(0.8, 3.6, "Một đêm… họ vượt sông."), subs=[(0.8, 3.6, "Một đêm… / họ vượt sông.")],
         img=("Night on a river, bamboo rafts crowded with soldiers holding tall shields crossing toward an earth rampart "
              "with bamboo stakes lit by torches, realistic, vertical 9:16."),
         story=("The break: at night the Song cross and hit the bamboo line; a stake cracks. Function: Impact. Emotion: "
                "panic held in check. Filmed like documentary footage caught inside the fight: few men in close shots, "
                "pressure and consequences only."),
         shots=[(0.0, 3.5, "Wide, 24mm, low on the black water: bamboo rafts crowded with Song soldiers holding tall shields "
                           "pole silently across from the top of the frame toward the rampart; a pole drips; a soldier "
                           "swallows hard."),
                (3.5, 8.5, "Cut to. Handheld at chest height, 35mm, at the bamboo fence in torchlight: two shield lines "
                           "lean into each other with their whole weight, spear shafts knock on rattan, a Lý soldier's "
                           "heels slide back in the mud; one sharpened bamboo stake bends under the pressure and cracks "
                           "with a loud split; close shots hold only three or four men."),
                (8.5, 10.0, "Cut to black. Total silence.")],
         audio="water, the creak of rafts, then a sudden roar, drums at full power, shields knocking, the loud CRACK of the "
               "bamboo stake; at 8.5 seconds everything stops dead: total silence",
         final="black, silence"),
    dict(k="G", name="Nam quốc sơn hà", label="Theo truyền tụng", chuyen="cat", who="a SOLEMN OFF-SCREEN VOICE reciting a poem",
         voice=CHANT, multi=True, line=(2.0, 7.0, "Nam quốc sơn hà, Nam đế cư."),
         subs=[(2.0, 7.0, "Nam quốc sơn hà / Nam đế cư.")],
         img=("Night, seen from directly behind a broad general in a dark cloak over worn armor standing on top of an earth "
              "rampart with his arms spread wide, facing thousands of soldiers below holding torches that fill the whole "
              "field like a sea of fire, embers and smoke in the air, no flags, realistic, vertical 9:16."),
         story=("Out of the silence a verse is heard (according to legend) and the army rises. Function: Shift, the emotional "
                "peak. Emotion: resolve reborn. The general is Lý Thường Kiệt, seen ONLY from behind, his face never visible."),
         shots=[(0.0, 2.0, "Macro, 100mm, static: total darkness, then one candle flame catches and steadies, embers drifting "
                           "upward in slow motion."),
                (2.0, 6.5, "Cut to. Wide, 24mm, from directly behind the general standing on top of the earth rampart at "
                           "night: in slow motion he spreads his arms wide; below him thousands of Lý soldiers holding "
                           "torches fill the whole field like a sea of fire, smoke and embers rising, his frayed cloak "
                           "lifting in the hot wind; the camera pushes slowly toward his back, motivated by the voice."),
                (6.5, 10.0, "Cut to. Medium, 50mm, low among the soldiers: in slow motion they raise their rattan shields "
                            "and spears together, torchlight flaring on soot-streaked faces with set jaws, lips closed.")],
         audio="silence, ONE temple bell, the chant echoes over the field; on the raised shields ONE deep drum hit and the "
               "choir swells once and holds",
         final="thousands of torches and raised shields below the general's back"),
    dict(k="H", name="Anh Tư", label="", chuyen="fadeblack:0.6", who="ANH TƯ", voice=V_TU, multi=False, face=True, slow=False,
         line=(1.6, 7.6, "Em không biết chữ Hán… mà câu đó, em nghe là hiểu."),
         subs=[(1.6, 7.6, "Em không biết chữ Hán… / mà câu đó, / em nghe là hiểu.")],
         img=("Quiet misty dawn on an earth rampart by a river, {FACE}, sitting on the rampart beside a cracked bamboo stake "
              "bound with fresh rope, soot on his face, a torn sleeve, a wooden mallet across his knees, realistic, "
              "vertical 9:16."),
         story=("Exit. After the battle, an ordinary soldier sits by the repaired stake and says one dry line. Function: "
                "Aftermath and final image. Emotion: quiet pride, deadpan."),
         shots=[(0.0, 10.0, "One continuous medium shot, 50mm, static with the breath-like float: Anh Tư sits on the "
                            "rampart beside the cracked bamboo stake bound with fresh rope, soot on his cheeks, a torn "
                            "sleeve, a wooden mallet across his knees; he looks out at the calm misty river, exhales once, "
                            "then turns to the camera and speaks, deadpan and quiet, the faintest smile; after the line he "
                            "rests his palm flat on the stake. No music swell, no explosion.")],
         audio="birdsong, gentle water, ONE distant wooden mallet knock on bamboo (the bamboo motif), the bamboo flute "
               "returns softly",
         final="Anh Tư's palm resting on the rope-bound bamboo stake, the misty river behind"),
]

HOOK = "Hai trăm năm / trước Bạch Đằng…"
END = "NHƯ NGUYỆT 1077 / Follow để xem tập 1 →"


def video_prompt(c):
    """Lời tiếng Việt ở đầu (tiêu chuẩn kênh), rồi cấu trúc 11 khối rút gọn của skill cinematic-director-video."""
    a, b, text = c["line"]
    timeline = " ".join(f"Shot {i}, {s:.1f}-{e:.1f}s: {d}" for i, (s, e, d) in enumerate(c["shots"], 1))
    return " ".join(x for x in [
        tieng_viet(c["who"], c["voice"], loi_muse(text), a, b),
        MULTI if c["multi"] else SINGLE, SLOW if c.get("slow", True) else "",
        (f"Character lock: Anh Tư is the person in the reference photo, the same face, hair and clothes: {FACE}."
         if c.get("face") else ""),
        f"Generate a 10-second {'multi-shot' if c['multi'] else 'single-shot'} historical war film trailer clip, "
        "photorealistic live-action, vertical 9:16, staircase editing: long, shorter, pause, impact.",
        f"Story: {c['story']}", STYLE_DAY if c["k"] in DAY else STYLE, GEO, f"Timeline: {timeline}",
        f"Audio, in order: {c['audio']}; no song, the music always stays under the voice.",
        f"Final frame: {c['final']}, stable and clean.", GUARD, SO_RULE] if x)


def main():
    plan = [f"# Dựng: python3 ../tools/tiktok.py {BASE}.plan.txt {BASE}.mp4  (một bản dùng chung TikTok, YouTube, Facebook)",
            f"hook: {HOOK}", f"end: {END}", "end_giay: 2.0", "nhan: AI tái hiện · dựa trên sử liệu", ""]
    subs = []
    md = ["# Trailer \"Như Nguyệt 1077\" (bản 5: trailer điện ảnh kiểu game chiến thuật, ngày và đêm, quay chậm)", "",
          "**Bản 5 (02/12, theo ảnh thứ hai anh gửi):** thêm kiểu **trailer ban ngày**: nắng vàng nâu bụi mờ, ống kính tele ép "
          "đội hình hàng vạn quân thành một bức tường, tiền cảnh rõ, hậu cảnh nhòe. Clip 2, 4, 5, 8 dùng kiểu ngày; clip 1, 3, 6, 7 "
          "giữ kiểu đêm ánh đuốc. **Clip 5** dựng theo bố cục ảnh mẫu: một **tướng Tống không tên** (không phải tướng có thật) "
          "đứng nghiêng ở tiền cảnh trong giáp vảy sắt và áo choàng đen, người hầu áo lam bên cạnh, phía sau là đội hình quân Tống "
          "áo bông đỏ nâu ép dày trong bụi. Không cờ; Lý Thường Kiệt chỉ từ phía sau.", "",
          "**Bản 4 (01/12, theo ảnh anh gửi):** không khí trailer điện ảnh của game chiến thuật: ban đêm, rừng đuốc, khói và "
          "tàn lửa bay, ánh lửa cam đối ánh trăng xanh, bóng đen sâu, **quay chậm khoảng 4 lần** ở clip 1–7 (lời dẫn vẫn tốc độ "
          "thường); clip 8 Anh Tư tốc độ thường để khớp miệng. **Khung chủ đạo** (clip 7): Lý Thường Kiệt từ phía sau, đứng "
          "trên lũy **dang tay trước ba quân** cầm đuốc như biển lửa. Không chép cảnh của trailer nào; **không cờ** (thay bằng "
          "rừng đuốc); không đưa tên trò chơi vào prompt.", "",
          f"**{len(CLIPS)} clip Muse, khoảng 79 giây.** Viết theo skill *cinematic-director-video* (smixs/visual-skills, "
          "tác giả Serge Shima, CC BY 4.0): **dàn dựng trước, cú pháp sau**; giữ phần khóa tông màu và âm thanh từng nhịp "
          "(skill *shortfilm-prompt*) và khoảnh khắc nguyên nhân → kết quả (skill *Seedance*).", "",
          "## Năm điểm neo", "",
          "- **Cảm xúc:** sự kiên định của người giữ nhà trước sức ép.",
          "- **Hình ảnh lặp lại: cây cọc tre.** Clip 4 cắm cọc → clip 5 bàn tay lính siết cọc nhìn giặc kéo đến → clip 6 cọc nứt trong trận đêm → clip 7 được buộc dây lại lúc bình minh → clip 8 bàn tay Anh Tư đặt lên nó.",
          "- **Âm thanh lặp lại:** tiếng **búa sắt** nện đe bên Tống (clip 1, 5) đối lại tiếng **vồ gỗ** gõ cọc tre bên Lý (clip 4, 7, 8).",
          "- **Điểm gãy:** đêm vượt sông, cọc tre nứt, cắt đen, im lặng (clip 6).",
          "- **Hình cuối:** bàn tay Anh Tư đặt trên cây cọc nứt đã buộc dây, dòng sông trong sương.", "",
          "## Những gì skill cinematic director sửa so với bản trước", "",
          "- **Mỗi cảnh có ba chi tiết:** áp lực của môi trường (bụi rơi qua khe khiên, hơi thở bốc khói trong lạnh), động tác cơ thể nhỏ (đốt tay trắng bệch trên kìm, hàm siết dưới khiên, nuốt khan, gót chân trượt lùi trong bùn), và âm thanh hoặc hình ảnh lặp lại (búa sắt / vồ gỗ / cọc tre).",
          "- **Cắt cảnh trong một clip** bằng cú pháp `Cut to` của Seedance (2–3 cảnh mỗi clip, có khối chống \"nhòe thành một cảnh liền\"); clip 4 và clip 8 cố ý là một cảnh liền, chậm (nhịp nghỉ và nhịp kết).",
          "- **Máy quay có lý do:** mỗi chuyển động ghi rõ vì sao (vì lộ ra đạo quân, vì nhìn theo hướng ông tướng đang nhìn, vì tiếng vồ, vì giọng đọc thơ).",
          "- **Địa hình cố định:** phía Tống luôn ở xa / phía trên khung hình, lũy nhà Lý luôn ở tiền cảnh phía dưới, để người xem luôn biết giặc ở đâu.",
          "- **Ống kính có mục đích:** 24mm cảnh rộng, 50mm, 85mm cảnh vừa và cận, 100mm macro cho chi tiết.",
          "- Nhịp bậc thang: dài → ngắn hơn → nghỉ → nện.", "",
          "**Lịch sử:** 1075 nhà Tống chuẩn bị đánh Đại Việt; Lý Thường Kiệt đem quân đánh trước; Ung Châu bị vây khoảng 42 ngày "
          "rồi thất thủ; phòng tuyến sông Như Nguyệt; quân Tống vượt sông ban đêm. Bài thơ: theo truyền tụng (mức C), có nhãn. "
          "Cây cọc nứt và Anh Tư là hư cấu.", "",
          "## Xem nhanh", "", "| Clip | Cảnh | Lời | Chức năng | Âm thanh |", "|---|---|---|---|---|"]
    md += [f"| {i} | {c['name']} | {c['line'][2]} | {c['story'].split('Function: ')[1].split('.')[0]} | {c['audio']} |"
           for i, c in enumerate(CLIPS, 1)] + [""]
    md += ["## Ảnh khung đầu từng cảnh (mỗi clip một cảnh; clip 8 kèm `anh_tu_ref.png`)", ""]
    for i, c in enumerate(CLIPS, 1):
        md += [f"**Cảnh {c['k']} · {c['name']}** (clip {i}): lưu thành `{BASE}-canh-{c['k']}.png`", "```",
               c["img"].format(FACE=FACE), "```", ""]
    for i, c in enumerate(CLIPS, 1):
        f = f"{BASE}-{i}.mp4"
        md += [f"## Clip {i} · cảnh {c['k']} · {c['name']}",
               f"File Muse đặt tên: `{f}` · Ảnh khung đầu: `{BASE}-canh-{c['k']}.png`" + (" + `anh_tu_ref.png`" if c.get("face") else ""),
               "", "**Video (Muse)**", "```", video_prompt(c), "```", ""]
        plan.append(f"clip: {f} | {c['label']}" + (f" | chuyen={c['chuyen']}" if c.get("chuyen") else ""))
        subs += [f"sub: {i} | {a}-{b} | {t}" for a, b, t in c["subs"]]
    plan += [""] + subs
    cap = ("Hai trăm năm trước Bạch Đằng 1288… có một người không đợi giặc đến cửa. Ông đi trước một bước, rồi trở về và "
           "chọn một dòng sông 🌊 Như Nguyệt 1077: 8 tập chính 19h, 8 tập nhỏ 12h, bắt đầu từ ngày mai. Bạn đoán xem người "
           "ấy là ai? 👇")
    md += ["## Đăng TikTok", "", "**Mô tả và hashtag:**", "```", cap,
           "#povlichsu #POV #lichsuvietnam #xuhuong #fyp #nhunguyet1077 #lythuongkiet #namquocsonha #anhtu", "```", "",
           "**Bình luận ghim:**", "```", "Mai 12h tập nhỏ đầu tiên, 19h tập 1 \"Ngồi yên đợi giặc?\" ⚔️ Follow để không lỡ tập nào!", "```", "",
           "Không trả lời đáp án \"người ấy là ai\" trong bình luận. Bật nhãn \"Nội dung do AI tạo\".", "",
           "## Đăng YouTube Shorts", "", "**Tiêu đề:**", "```", "NHƯ NGUYỆT 1077 | Trailer | Hai trăm năm trước Bạch Đằng #Shorts", "```", "",
           "**Mô tả:**", "```", cap, "",
           "Video do AI tạo, dựa trên sử liệu (Đại Việt sử ký toàn thư, Việt sử lược, Tống sử); bài thơ theo truyền tụng; nhân vật Anh Tư là hư cấu.",
           "", "#Shorts #povlichsu #lichsuvietnam #nhunguyet1077 #lythuongkiet #anhtu", "```", "",
           "**Thẻ:**", "```", "trailer như nguyệt 1077, lý thường kiệt, sông như nguyệt, nam quốc sơn hà, kháng chiến chống tống, nhà lý, lịch sử việt nam, pov lịch sử, anh tư, đại việt, shorts", "```", "",
           "Mục **\"Sử dụng AI\"** (AI use) trong phần Thuộc tính chọn **Có**.", "",
           "## Đăng Facebook", "", "Dùng mô tả TikTok, bỏ `#fyp #xuhuong`; đăng 19h ngày 0, ghim lên đầu trang; bật \"Thông tin về AI\".", "",
           "## Chữ trên video (mình chèn ở hậu kỳ)", "", "```", "\n".join(plan).strip(), "```", ""]
    for name, lines in ((BASE + ".md", md), (BASE + ".plan.txt", plan)):
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines) + "\n")
        print(name)
    sys.path.insert(0, os.path.join(HERE, "..", "tools"))
    import xuat_word
    print(xuat_word.convert(os.path.join(HERE, BASE + ".md")))
    subprocess.run([sys.executable, os.path.join(HERE, "..", "tools", "xuat_txt.py"), BASE + ".md", BASE], cwd=HERE, check=True)


if __name__ == "__main__":
    main()
