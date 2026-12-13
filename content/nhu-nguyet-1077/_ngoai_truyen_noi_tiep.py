#!/usr/bin/env python3
"""Sinh 8 ngoại truyện nối tiếp Như Nguyệt 1077 (nx1–nx8), mỗi tập 4 clip × 10 giây ≈ 40 giây.
Chạy: python3 _ngoai_truyen_noi_tiep.py [nx1 nx2 …]   (không đối số = sinh cả 8)
Ra: nn1077-nxK-<ten>.md + .plan.txt
"""
import re, sys

AT = ("Anh Tư is the same man as image_{n}: lean Vietnamese man {age}, small topknot under a faded brown headband, "
      "thin mustache, blackened teeth, thin scar near his eyebrow, dark-brown cotton tunic with a brown sash, loose black trousers, barefoot.")
CD = ("The squad leader is the same man as image_{n}: stocky Vietnamese man around 45, weathered face, deep frown lines, "
      "short greying beard, small topknot under a dark indigo headband, blackened teeth, indigo cotton tunic.")
REF = {"AT": "anh_tu_ref.png", "CD": "cai_doi_sheet.png"}

V_AT = ("His voice: a warm, slightly husky male voice around 30, medium-low pitch, natural Northern (Hà Nội) accent, "
        "relaxed, gentle dry humor, never shouting. Everyone else keeps their mouth closed.")
V_CD = ("His voice: a gruff, hoarse male voice around 45, Northern Vietnamese accent, loud and bossy but caring, "
        "always says 'tao' and 'mày'. Everyone else keeps their mouth closed.")
V_NAR = "Voice: a calm, deep male baritone with a Northern Vietnamese accent, documentary style, warm."

SONG = (" Song soldiers in knee-length padded cloth coats in dull red-brown, brown or grey with a sash, soft cloth caps or "
        "wide-brimmed hats, a few in dark iron lamellar; Song officials in long dark robes with black gauze caps.")


def style(light, song=False):
    return ("Style: shot on Arri Alexa 35 with an anamorphic 35mm lens, fine 35mm film grain, natural highlight roll-off, "
            f"{light}, slightly desaturated palette of indigo, mud brown and misty blue-green. Đại Việt, Lý dynasty, 1070s-1080s: "
            "villagers and soldiers in brown and indigo cotton, short jackets, loose dark trousers, bare feet, topknots or cloth "
            "headbands, black-lacquered teeth; Lý soldiers with round rattan shields and long spears, NO metal helmets."
            + (SONG if song else "") +
            " Natural small reactions, no grinning, no winking. No glossy CGI, no game render, no heavy HDR, NO Chinese Ming or "
            "Qing costumes, NO Forbidden-City roofs, NO Japanese or Korean clothes, no flags or banners, no blood, no wounds, "
            "no dead bodies, no children, no readable text, no watermark.")


def wrap(txt):
    """Tách phụ đề ≤ 6 dòng, mỗi dòng ≤ 25 ký tự; ưu tiên ngắt ở dấu câu."""
    for w, gop in ((22, 14), (24, 18), (25, 22)):
        out = _wrap(txt, w, gop)
        if len(out) <= 6:
            return out
    return out


def _wrap(txt, w, gop):
    parts = re.findall(r"[^,.!?…:]+[,.!?…:]*", txt)
    out = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if out and len(out[-1]) + 1 + len(p) <= gop:
            out[-1] += " " + p
            continue
        cur = ""
        for word in p.split():
            if cur and len(cur) + 1 + len(word) > w:
                out.append(cur); cur = word
            else:
                cur = (cur + " " + word).strip()
        if cur:
            if " " not in cur and out and len(out[-1]) + 1 + len(cur) <= 25 and not re.search(r"[,.!?…:]$", out[-1]):
                out[-1] += " " + cur   # không để một chữ đứng lẻ một dòng
            else:
                out.append(cur)
    return out


# ---------------------------------------------------------------- dữ liệu 8 tập
# mỗi clip: (nhịp, ai nói, câu phụ đề, câu đọc (số viết chữ) hoặc None, đính kèm, prompt thân)
TAP = {}

TAP["nx1"] = dict(
    ten="khoa-thi-dau-tien", tieu_de="Khoa thi đầu tiên", ngay="Thứ Sáu 18/12/2026 · 19h", loai="Tập hài, khung hài 4 nhịp",
    nam="1075", nhan1="Thăng Long · 1075",
    hook="Khoa thi / đầu tiên / của nước ta", hook2="Đứng gác / cả ngày / biết đúng một chữ",
    end="Tập sau: / Đánh thua / về còn bị phạt →",
    may="**Khung khóa chiều sâu**: máy đứng yên, Anh Tư ở tiền cảnh, chuyện buồn cười xảy ra ở hậu cảnh sau lưng anh. Clip 4 mới cẩu lên.",
    mach="Tiền truyện, hai năm trước chiến tranh. Anh Tư gác trường thi khoa Minh kinh bác học đầu tiên. Ở cả tập, chữ \"nhất\" (một nét ngang) được nhắc lại, gài sang nx7 (1084), khi người đỗ đầu là Lê Văn Thịnh đi đòi đất.",
    su=["**A:** năm Ất Mão 1075, triều Lý mở khoa thi Minh kinh bác học đầu tiên; Lê Văn Thịnh đỗ đầu (*Toàn thư*).",
        "**B:** trường thi dựng tạm bằng lều tranh ở kinh thành; người thi viết bằng bút lông, mực mài.",
        "**Hư cấu:** Anh Tư gác trường thi, chuyện chữ \"nhất\".",
        "**Người thật:** Lê Văn Thịnh chỉ thấy từ phía sau, rất xa, không nói."],
    canh=("Vertical 9:16, photorealistic cinematic historical film still, Thăng Long, Lý dynasty, spring 1075, soft morning light. "
          "A temporary examination ground: long rows of open thatched sheds on a packed-earth yard, dozens of adult scholars in "
          "plain dark-indigo robes and black cloth turbans kneeling at low wooden desks, grinding ink, brushes in hand. Foreground, "
          "locked wide deep-focus frame: Anh Tư (the same man as the attached reference photo) standing guard at the edge of the "
          "yard with a long spear, half-turned toward the camera, bored. Shot on Arri Alexa 35, 35mm, fine grain, desaturated "
          "indigo, mud-brown and misty blue-green palette. No readable writing (all brush strokes blurred), no flags, no children, "
          "no Forbidden-City roofs, no text, no watermark."),
    clips=[
        ("Gieo", "AT", "Năm 1075, trước khi có giặc, triều đình mở khoa thi đầu tiên. Em được cắt đứng gác trường thi.",
         "Năm một nghìn không trăm bảy mươi lăm, trước khi có giặc, triều đình mở khoa thi đầu tiên. Em được cắt đứng gác trường thi.",
         ["AT"],
         dict(setting="a temporary examination ground of open thatched sheds in Thăng Long, spring 1075, soft morning light",
              shot="The video starts exactly on image_1. One continuous locked-off shot, no cut.",
              rhythm="a soldier in front, a whole nation's first exam behind him. If the camera moves, it is wrong.",
              rule=("CAMERA", "locked-off wide deep-focus frame; Anh Tư in the foreground, the rows of scholars sharp behind him."),
              beats=["0-4s: Anh Tư, spear upright, turns his head to the camera and starts talking; behind him rows of scholars grind ink in silence. Avoid: grinning.",
                     "4-7s: behind him an examiner in a dark robe walks slowly between the rows, hands behind his back; one scholar dips his brush. Avoid: readable writing.",
                     "7-10s: Anh Tư straightens up proudly as the examiner passes behind him, chin up, very serious. Avoid: any cut."],
              sfx="birds, the soft scrape of ink sticks on stone, a distant temple bell, a light playful bamboo-flute tune",
              light="soft spring morning light")),
        ("Đẩy", "AT", "Các thầy ngồi viết từ sáng đến tối. Em đứng gác từ sáng đến tối… mà không ai cho em tờ giấy.", None, ["AT"],
         dict(setting="the same examination ground in Thăng Long, spring 1075, the light moving from morning to evening",
              shot="Two shots of the same locked-off frame with ONE hard cut at 5.0s (morning, then evening).",
              rhythm="the same frame, morning then evening: everyone has paper but him. If the framing changes at the cut, it is wrong.",
              rule=("MATCH CUT", "Shot 2 is the identical camera position and framing as Shot 1; only the light and the scholars' poses change."),
              beats=["Shot 1, 0-5s, morning light: Anh Tư in the foreground talks to the camera; behind him scholars write on long sheets of paper. Avoid: readable writing.",
                     "Shot 2, 5-10s, hard cut to warm evening light, identical framing: the scholars still writing, stacks of finished sheets beside them; Anh Tư in the same spot, shoulders slumped, empty-handed, glancing back at the paper with longing. Avoid: time-lapse; camera movement."],
              sfx="ink scraping, paper rustling, a rooster at the cut, crickets in the evening, the playful flute",
              light="morning light then warm evening light")),
        ("Lật", "AT", "Em lén nhìn một bài. Chữ đẹp như rồng bay… em đọc được đúng một chữ: chữ nhất.", None, ["AT"],
         dict(setting="the same examination ground in Thăng Long, spring 1075, warm evening light",
              shot="One continuous shot, no cut.",
              rhythm="one visual joke: a page full of beautiful characters and the soldier who can read one stroke. If any character is readable, it is wrong.",
              rule=("CAMERA", "slow push-in over Anh Tư's shoulder toward a scholar's desk, then a quick turn back to Anh Tư's face."),
              beats=["0-4s: Anh Tư leans over a scholar's shoulder and squints at the sheet full of flowing brush strokes (all blurred, unreadable). Avoid: readable writing.",
                     "4-7s: he points proudly at one single horizontal brush stroke on the page and nods to himself. Avoid: exaggerated comedy.",
                     "7-10s: the examiner behind him clears his throat; Anh Tư snaps upright with his spear and stares straight ahead, very serious. Avoid: anyone speaking; any cut."],
              sfx="a brush on paper, a dry throat-clearing, the flute tune with a little comic pause",
              light="warm evening light")),
        ("Chốt", "AT", "Người đỗ đầu tên Lê Văn Thịnh. Chín năm sau ông đi đòi đất… còn em vẫn chỉ biết chữ nhất.", None, ["AT"],
         dict(setting="the gate of the examination ground in Thăng Long, spring 1075, golden late afternoon",
              shot="One shot turning into a crane-up, no cut.",
              rhythm="a scholar walks into history, a soldier stays at the gate. If the scholar's face is shown, it is wrong.",
              rule=("REAL PERSON", "the top scholar is seen only from behind and far away, a slim man in a plain dark robe; he never speaks and never faces the camera."),
              beats=["0-3s: at the gate, a crowd of scholars bows as a slim man in a plain dark robe walks out, seen from behind; Anh Tư stands guard beside the gate, watching him go. Avoid: his face.",
                     "3-10s, the camera rises up and back over the thatched roofs: the slim figure walks away along a road into the golden city of Thăng Long, the tall brick tower in the haze; Anh Tư a tiny figure at the gate, still holding his spear. Avoid: flags; any cut."],
              sfx="a gong, the crowd murmuring, then the theme rising softly with strings and đàn bầu",
              light="golden late-afternoon light")),
    ])

TAP["nx2"] = dict(
    ten="danh-thua-ve-con-bi-phat", tieu_de="Đánh thua về còn bị phạt", ngay="Chủ Nhật 20/12/2026 · 19h", loai="Tập hài, khung hài 4 nhịp",
    nam="1077", nhan1="Bờ bắc sông Như Nguyệt · 1077",
    hook="Đánh thua / về còn / bị phạt", hook2="Thắng trận / được thưởng / cái chổi",
    end="Tập sau: / Bài thơ / không ký tên →",
    may="**Steadicam đi và nói** xuyên qua trại Tống bỏ hoang ở bờ bắc. Mỗi clip Anh Tư nhặt được một món đồ người Tống để lại.",
    mach="Quân Tống rút, Anh Tư sang bờ bắc dọn trại cũ và kể chuyện hai tướng Tống về triều bị giáng chức. Hai cái ghế quay lưng vào nhau nhắc lại n5 \"Hai tướng Tống bất hòa\". Câu lật cảm thông với lính Tống. Câu chốt: phần thưởng của Anh Tư là cái chổi.",
    su=["**A:** chủ tướng và phó tướng Tống bị giáng chức sau khi rút quân (sử Tống); quân Tống ốm đau nhiều vì thủy thổ.",
        "**Không nêu tên, không nêu số:** hai tướng chỉ gọi là \"ông chủ tướng\", \"ông phó tướng\".",
        "**Hư cấu:** Anh Tư dọn trại, cái chổi, chiếc lược."],
    canh=("Vertical 9:16, photorealistic cinematic historical film still, the north bank of the Như Nguyệt river, spring 1077, soft "
          "overcast light after rain. An abandoned Song army camp: empty bamboo-and-thatch huts, a collapsed palisade, cold "
          "fire pits, a few broken baskets and a worn straw sandal in the mud. Anh Tư (the same man as the attached reference "
          "photo) walks toward the camera between the huts with a bamboo basket on his hip, talking. Shot on Arri Alexa 35, 35mm, "
          "fine grain, desaturated indigo, mud-brown and misty blue-green palette. No flags, no bodies, no children, no text, no watermark."),
    clips=[
        ("Gieo", "AT", "Quân Tống rút rồi, em được sai sang bờ bắc dọn trại cũ. Nghe nói hai ông tướng về triều… bị phạt.", None, ["AT"],
         dict(setting="an abandoned Song army camp on the north bank of the Như Nguyệt river, spring 1077, soft overcast light",
              shot="The video starts exactly on image_1. One continuous shot, no cut.",
              rhythm="an empty enemy camp, a soldier sent to tidy it. If any Song soldier appears, it is wrong.",
              rule=("CAMERA", "Steadicam floating backward in front of Anh Tư at walking pace, medium shot."),
              beats=["0-4s: Anh Tư walks between empty huts talking to the camera, a basket on his hip. Avoid: grinning.",
                     "4-7s: he picks up a worn straw sandal from the mud, looks at it, drops it in the basket. Avoid: slapstick.",
                     "7-10s: he stops by a hut where two stools stand back to back, facing away from each other. Avoid: any cut."],
              sfx="dripping water, mud underfoot, crows far off, a light playful bamboo-flute tune",
              light="soft overcast light after rain")),
        ("Đẩy", "AT", "Ông chủ tướng bị giáng chức, ông phó tướng cũng bị giáng. Đánh thua đã buồn, về nhà còn bị mắng.", None, ["AT"],
         dict(setting="the same abandoned Song camp, spring 1077, soft overcast light",
              shot="One continuous shot, no cut.",
              rhythm="one visual joke: two stools that refuse to face each other. If the stools move by themselves, it is wrong.",
              rule=("CAMERA", "a still medium shot at waist height, Anh Tư and the two stools in frame."),
              beats=["0-4s: Anh Tư points at the two stools standing back to back. Avoid: exaggerated faces.",
                     "4-7s: he turns one stool round to face the other, then the other one, so they face each other properly. Avoid: anyone else.",
                     "7-10s: he sits down on one of them, sighs, and looks at the empty stool opposite. Avoid: any cut."],
              sfx="wood scraping on earth, a crow, the playful flute",
              light="soft overcast light")),
        ("Lật", "AT", "Em thấy cũng tội. Lính bên ấy ốm nhiều, xa nhà cả năm, mà có ai muốn sang đây đâu.", None, ["AT"],
         dict(setting="inside an empty Song hut in the abandoned camp, spring 1077, soft light through a gap in the thatch",
              shot="One continuous shot, no cut.",
              rhythm="the joke stops: a small thing left behind by someone who missed home. If anything sad is shown graphically, it is wrong.",
              rule=("CAMERA", "slow push-in from a medium shot to a close shot of Anh Tư's hands."),
              beats=["0-4s: Anh Tư crouches inside the empty hut, by a straw mat and a cold clay pot. Avoid: bodies; sick people.",
                     "4-7s: he finds a small carved wooden comb tucked into the bamboo wall, turns it over in his fingers. Avoid: readable carvings.",
                     "7-10s: instead of putting it in his basket, he hangs it carefully back on the bamboo post where he found it. Avoid: any cut."],
              sfx="rain dripping from the thatch, a soft single đàn bầu note, the flute stops",
              light="soft light through a gap in the thatch")),
        ("Chốt", "AT", "Còn em thắng trận, về được thưởng gì? Cai đội bảo: thưởng cho mày… dọn nốt cái trại này.", None, ["AT", "CD"],
         dict(setting="the abandoned Song camp on the north bank of the Như Nguyệt river, spring 1077, the clouds breaking into golden light",
              shot="One shot turning into a crane-up, no cut.",
              rhythm="the reward for winning a war is a broom. If anyone speaks besides Anh Tư, it is wrong.",
              rule=("ENDING", "the clip ends high above the whole empty camp and the river, Anh Tư a tiny figure sweeping."),
              beats=["0-4s: Anh Tư steps out of the hut talking to the camera; behind him the squad leader walks up and, without a word, holds out a big bamboo broom. Avoid: the squad leader speaking.",
                     "4-6s: Anh Tư takes the broom and looks at it with a flat, dry face. Avoid: grinning.",
                     "6-10s, the camera rises up and back: the empty camp, the broken palisade, the wide Như Nguyệt river with the bamboo defences on the far bank; Anh Tư a tiny figure sweeping the huge empty camp. Avoid: flags; any cut."],
              sfx="the broom swishing, birds returning, the flute tune widening into strings",
              light="clouds breaking into golden light")),
    ])

TAP["nx3"] = dict(
    ten="bai-tho-khong-ky-ten", tieu_de="Bài thơ không ký tên", ngay="Thứ Ba 22/12/2026 · 19h", loai="Tập đi và nói, có một clip dẫn chuyện",
    nam="1077", nhan1="Sông Như Nguyệt · đêm 1077",
    hook="Bài thơ / không ký tên", hook2="Ai đọc / Nam quốc sơn hà?",
    end="Tập sau: / Bên kia sông / cũng nhớ nhà →",
    may="**Đêm, ánh lửa**: dolly đẩy chậm vào đống lửa trại. Clip 3 là cảnh rộng ngôi đền trên đê trong sương. Clip 4 cẩu lên trên cả phòng tuyến thức trắng.",
    mach="Anh Tư kể đêm nghe bài \"Nam quốc sơn hà\" vang lên, rồi cả đội tranh cãi ai đọc. Dẫn chuyện nói rõ sử không ghi tác giả, đến nay còn tranh luận. Câu chốt nói về hiệu quả của bài thơ: cả đội ngồi thẳng lưng.",
    su=["**A:** bài thơ \"Nam quốc sơn hà\" được sử và truyện xưa gắn với cuộc kháng chiến chống Tống.",
        "**Còn tranh luận (ghi rõ):** dân gian quen gọi là thơ Lý Thường Kiệt. *Việt điện u linh* và *Lĩnh Nam chích quái* chép là thần đền Trương Hống, Trương Hát ngâm vang ở sông Như Nguyệt. Có ý kiến gắn bài thơ với trận chống Tống năm 981. Tập này không khẳng định ai là tác giả.",
        "**Hư cấu:** đống lửa, cuộc tranh cãi trong đội."],
    canh=("Vertical 9:16, photorealistic cinematic historical film still, the Lý defence line on the south bank of the Như Nguyệt "
          "river, a night in early 1077, firelight. A small campfire behind a palisade of sharpened bamboo stakes on the dyke; "
          "five or six Lý soldiers in brown and indigo cotton sit around it with spears and rattan shields; Anh Tư (the same man "
          "as the attached reference photo) sits in front, half-turned to the camera, firelight on his face; far behind, on the "
          "dyke, the dark silhouette of a small temple roof in the mist. Shot on Arri Alexa 35, anamorphic 35mm, fine grain, deep "
          "blue night and warm orange firelight. No flags, no metal helmets, no children, no text, no watermark."),
    clips=[
        ("Mở", "AT", "Đêm ấy ở sông Như Nguyệt, em nghe vang lên một bài thơ. Nam quốc sơn hà… Nam đế cư.", None, ["AT"],
         dict(setting="the Lý defence line on the south bank of the Như Nguyệt river, a night in early 1077, campfire light",
              shot="The video starts exactly on image_1. One continuous shot, no cut.",
              rhythm="a quiet night, then a voice from nowhere. If anyone else's mouth moves, it is wrong.",
              rule=("CAMERA", "very slow dolly-in toward the fire and Anh Tư's face."),
              beats=["0-4s: Anh Tư by the fire talks softly to the camera; the other soldiers doze over their spears. Avoid: grinning.",
                     "4-7s: one by one the soldiers lift their heads and look toward the dark river, listening. Avoid: anyone speaking.",
                     "7-10s: Anh Tư turns his head toward the temple roof on the dyke in the mist, eyes wide. Avoid: any cut."],
              sfx="crackling fire, frogs, the river, then very faint and far a deep voice chanting in the mist (no clear words), a low drone",
              light="deep blue night and warm orange firelight")),
        ("Đẩy", "AT", "Hỏi ai đọc, cả đội mỗi người nói một kiểu. Người bảo Thái úy, người bảo… thần trong đền.", None, ["AT"],
         dict(setting="the same campfire on the Như Nguyệt defence line, night, early 1077",
              shot="One continuous shot, no cut.",
              rhythm="one visual joke: every soldier points in a different direction. If anyone speaks besides Anh Tư, it is wrong.",
              rule=("CAMERA", "a still wide shot of the whole group around the fire, eye level."),
              beats=["0-4s: Anh Tư talks to the camera; behind him the soldiers argue silently with hand gestures. Avoid: open-mouthed shouting.",
                     "4-7s: one soldier points firmly toward the commander's camp, another points toward the temple on the dyke, a third points up at the sky. Avoid: exaggerated faces.",
                     "7-10s: they all look at Anh Tư for the answer; he shrugs slowly. Avoid: any cut."],
              sfx="crackling fire, frogs, a light comic flute phrase",
              light="deep blue night and warm orange firelight")),
        ("Lật", "NAR", "Sử sau này chép bài thơ gắn với trận Như Nguyệt, nhưng không ghi ai làm. Đến nay… vẫn còn tranh luận.", None, [],
         dict(setting="the Như Nguyệt river at night, early 1077, mist and moonlight",
              shot="One continuous slow aerial drift, no cut.",
              rhythm="the river keeps the secret. If any person is shown close, it is wrong.",
              rule=("CAMERA", "a slow high drift along the river in moonlit mist; people tiny or absent."),
              beats=["0-5s: the dark river curving through the mist, a line of tiny campfires along the south bank behind bamboo stakes. Avoid: flags.",
                     "5-10s: the camera drifts toward the small temple on the dyke, its curved roof dark against the moonlit mist, a single oil lamp glowing inside. Avoid: Forbidden-City roofs; any cut."],
              sfx="the river, wind in the reeds, a far echo of chanting fading away, a low string note",
              light="cold moonlight in mist")),
        ("Chốt", "AT", "Ai viết thì em chịu. Em chỉ biết đêm ấy nghe xong, cả đội ngồi thẳng lưng… không ai buồn ngủ nữa.", None, ["AT"],
         dict(setting="the Lý defence line along the south bank of the Như Nguyệt river, night turning to the first blue of dawn",
              shot="One shot turning into a crane-up, no cut.",
              rhythm="a poem keeps a whole line awake. If there is any fighting, it is wrong.",
              rule=("ENDING", "the clip ends high above the whole defence line at blue dawn, dozens of tiny campfires, Anh Tư tiny by his fire."),
              beats=["0-4s: Anh Tư by the fire, back very straight, spear upright, talks to the camera; around him every soldier sits bolt upright, wide awake. Avoid: grinning.",
                     "4-10s, the camera rises up and back over the bamboo stakes: the whole defence line along the river, dozens of tiny campfires, soldiers sitting upright all along the dyke, the first blue light of dawn over the far bank. Avoid: flags; any cut."],
              sfx="the fire, the river, then the theme rising slowly with drums and đàn bầu",
              light="night turning to blue dawn")),
    ])

TAP["nx4"] = dict(
    ten="ben-kia-song-cung-nho-nha", tieu_de="Bên kia sông cũng nhớ nhà", ngay="Thứ Bảy 26/12/2026 · 19h", loai="Tập nghiêm túc, từ phía bên kia, chỉ dẫn chuyện",
    nam="1077", nhan1="Trại quân Tống · bờ bắc · 1077",
    hook="Bên kia sông / cũng có người / nhớ nhà", hook2="Một lá thư / không cần gửi",
    end="Tập sau: / Phò mã / giữ núi →",
    may="**Máy cầm tay rất gần** trong lều người lính Tống. Clip 3 là cảnh tele nhìn qua sông thấy khói bếp bờ nam (nhắc lại n9). Clip 4 cẩu lên trên đoàn quân về phương bắc.",
    mach="Một lính Tống trẻ, không tên, viết thư về nhà giữa mưa phùn và ốm đau. Đêm đêm anh nhìn sang bờ nam, thấy khói bếp (nhìn ngược lại n9 \"Khói bếp bên kia sông\"). Giảng hòa xong, lá thư không cần gửi nữa vì anh tự mang về nhà.",
    su=["**A:** quân Tống đóng ở bờ bắc sông Như Nguyệt, bị ốm đau và thiếu lương; mùa xuân 1077 hai bên giảng hòa, quân Tống rút.",
        "**Không nêu số người ốm, người chết.** Không có cảnh chết.",
        "**Hư cấu:** người lính trẻ, lá thư."],
    canh=("Vertical 9:16, photorealistic cinematic historical film still, a Song army camp on the north bank of the Như Nguyệt "
          "river, early spring 1077, grey drizzle. Inside a damp hut of bamboo and thatch, a young Song soldier around 20, thin, "
          "tired gentle face, soft cloth cap, knee-length padded red-brown coat, sits on a straw mat writing a letter with a brush "
          "on a small sheet of paper by an oil lamp; rain drips at the doorway; outside, grey mist over the river. Shot on Arri "
          "Alexa 35, 35mm, fine grain, desaturated grey, mud brown and misty blue-green. No readable writing, no flags, no blood, "
          "no children, no text, no watermark."),
    song=True,
    clips=[
        ("Mở", "NAR", "Bờ bắc sông Như Nguyệt, mùa xuân năm 1077, mưa phùn không dứt. Một người lính Tống trẻ… ngồi viết thư.",
         "Bờ bắc sông Như Nguyệt, mùa xuân năm một nghìn không trăm bảy mươi bảy, mưa phùn không dứt. Một người lính Tống trẻ… ngồi viết thư.", [],
         dict(setting="inside a damp hut in a Song army camp on the north bank of the Như Nguyệt river, early spring 1077, grey drizzle",
              shot="The video starts exactly on image_1. One continuous shot, no cut.",
              rhythm="the other side, small and human. If the young soldier looks like a villain, it is wrong.",
              rule=("CAMERA", "handheld, very close and still, at the height of the young soldier's shoulder."),
              beats=["0-4s: the young soldier dips his brush and writes slowly; rain drips at the doorway. Avoid: readable writing.",
                     "4-7s: he pauses, blows on his cold fingers, glances at the door. Avoid: crying.",
                     "7-10s: he goes on writing, lips pressed together. Avoid: any cut."],
              sfx="rain on thatch, a cough far away in the camp, a slow guzheng-like plucked string and đàn bầu",
              light="grey drizzle light and a small oil lamp")),
        ("Đẩy", "NAR", "Thư viết: nước ở đây độc, nhiều anh em ốm, lương cạn dần. Bên kia sông… họ không chịu lùi.", None, [],
         dict(setting="the Song army camp on the north bank of the Như Nguyệt river, early spring 1077, grey drizzle",
              shot="Three shots with hard cuts at 3.5s and 7.0s.",
              rhythm="a letter made of pictures. If anyone dies, bleeds or lies motionless, it is wrong.",
              rule=("SAFETY", "sick men are only shown wrapped in blankets, shivering, being given water; nobody dies."),
              beats=["Shot 1, 0-3.5s: rows of soldiers in wet padded coats huddled under a dripping thatch shelter, wrapped in blankets, shivering, one giving another a bowl of water. Avoid: bodies; blood.",
                     "Shot 2, 3.5-7s: a cook scrapes the last grains of rice from the bottom of a big jar. Avoid: close-up faces.",
                     "Shot 3, 7-10s: the young soldier at the riverbank looking across: on the far bank, through mist, a long palisade of sharpened bamboo stakes, unmoving. Avoid: fighting."],
              sfx="rain, coughing far off, a ladle scraping a jar, the river",
              light="grey drizzle light")),
        ("Lật", "NAR", "Đêm đêm, anh nhìn sang bờ nam. Bên ấy cũng có khói bếp… cũng có người đang nhớ nhà.", None, [],
         dict(setting="the north bank of the Như Nguyệt river at dusk, early spring 1077, the drizzle stopped",
              shot="One continuous shot, no cut.",
              rhythm="two banks, the same smoke. If the two sides meet, it is wrong.",
              rule=("CAMERA", "a long telephoto lens from behind the young soldier's shoulder, compressing the river so the far bank looks close."),
              beats=["0-4s: the young soldier sits on the bank, seen from behind, hugging his knees. Avoid: his face.",
                     "4-10s, rack focus to the far bank: thin columns of kitchen smoke rise behind the bamboo stakes; a tiny Lý soldier (Anh Tư, far away and soft) squats by a small fire, also looking across the river. Avoid: weapons raised; flags; any cut."],
              sfx="the river, evening birds, a single bamboo flute far away on the other bank",
              light="blue dusk with warm fire glow on the far bank")),
        ("Chốt", "NAR", "Mùa xuân năm ấy, hai bên giảng hòa. Bức thư ấy… anh tự mang về nhà, không cần gửi nữa.", None, [],
         dict(setting="the road north from the Như Nguyệt river, spring 1077, soft golden morning after rain",
              shot="One shot turning into a crane-up, no cut.",
              rhythm="the war ends quietly; a boy goes home. If there is any fighting or flag, it is wrong.",
              rule=("ENDING", "the clip ends high above a long column of Song soldiers walking north through green spring hills, the young soldier tiny among them."),
              beats=["0-3s: close on the young soldier's hands folding the letter and tucking it inside his coat; he smiles faintly. Avoid: crying.",
                     "3-10s, the camera rises up and back: he joins a long, slow column of Song soldiers walking north along a muddy road through green spring hills, packs on their backs; behind them the river and the bamboo defences grow small. Avoid: flags; any cut."],
              sfx="footsteps on mud, birds, the theme rising gently with strings",
              light="soft golden morning after rain")),
    ])

TAP["nx5"] = dict(
    ten="pho-ma-giu-nui", tieu_de="Phò mã giữ núi", ngay="Chủ Nhật 3/1/2027 · 19h", loai="Tập hành động, dẫn chuyện và Anh Tư chốt",
    nam="1076–1077", nhan1="Vùng núi Lạng Châu · 1076",
    hook="Phò mã / giữ núi", hook2="Giặc vào núi / cây cũng / đánh giặc",
    end="Tập sau: / Đổi người / lấy đất →",
    may="**Flycam và tele trong núi đá vôi**: người nhỏ xíu giữa vách núi, rừng che kín. Clip 4 về lại lửa trại sông Như Nguyệt, cảnh trung.",
    mach="Trong lúc Anh Tư giữ sông, ở vùng núi Lạng Châu phò mã Thân Cảnh Phúc cùng dân bản chặt cây lấp đường, phục kích đoàn lương rồi biến vào rừng. Câu chốt là chữ \"đứng / ngã\" của Anh Tư.",
    su=["**B:** Thân Cảnh Phúc, phò mã nhà Lý, giữ châu Lạng, cùng người địa phương đánh chặn quân Tống ở vùng núi phía bắc (sử Việt và sử Tống có nhắc; chi tiết trận còn ít).",
        "**Mức dựng:** cách đánh chặt cây lấp đường, cướp lương, tù và báo hiệu là dựng hợp lý.",
        "**Người thật:** Thân Cảnh Phúc chỉ thấy từ phía sau, rất xa, không nói.",
        "**Tránh:** không có ai trúng tên, không ai ngã."],
    canh=("Vertical 9:16, photorealistic cinematic historical film still, the limestone mountains of Lạng Châu in the north of Đại "
          "Việt, winter 1076, cold mist. Very high wide view: a narrow valley road between towering karst cliffs covered in "
          "jungle; on a rock ledge in the foreground, seen from behind, a tall man in a dark indigo highland tunic with a "
          "crossbow on his back and a cloth turban looks down at the empty road; small silhouettes of highland men with "
          "crossbows hidden among the trees on the slopes. Shot on Arri Alexa 35, anamorphic 35mm, fine grain, cold misty greens "
          "and greys. No flags, no metal helmets, no children, no text, no watermark."),
    song=True,
    clips=[
        ("Mở", "NAR", "Cuối năm 1076, quân Tống tràn vào vùng núi Lạng Châu. Ở đó, phò mã Thân Cảnh Phúc… đang đợi.",
         "Cuối năm một nghìn không trăm bảy mươi sáu, quân Tống tràn vào vùng núi Lạng Châu. Ở đó, phò mã Thân Cảnh Phúc… đang đợi.", [],
         dict(setting="the limestone mountains of Lạng Châu, winter 1076, cold mist",
              shot="The video starts exactly on image_1. One continuous shot, no cut.",
              rhythm="the mountains wait. If the man on the ledge shows his face, it is wrong.",
              rule=("REAL PERSON", "the man on the ledge is seen only from behind, never speaks, never faces the camera."),
              beats=["0-4s: the man on the ledge, seen from behind, watches the empty valley road below. Avoid: his face.",
                     "4-10s, slow aerial push past him over the valley: far below, a long column of tiny Song soldiers and pack horses winds into the gorge between the cliffs. Avoid: flags; close-ups; any cut."],
              sfx="wind in the cliffs, a hawk, distant hooves, a low drum",
              light="cold misty light")),
        ("Đẩy", "NAR", "Ông cùng dân bản không đánh trực diện. Họ chặt cây lấp đường, phục trong rừng, cướp lương… rồi biến mất.", None, [],
         dict(setting="a jungle gorge in the mountains of Lạng Châu, winter 1076, misty light",
              shot="Three shots with hard cuts at 3.5s and 7.0s.",
              rhythm="hit and vanish. If anyone is hit by an arrow or falls, it is wrong.",
              rule=("BATTLE", "bloodless: falling trees block the road, pack horses bolt, rice sacks are carried off; no one is hurt on screen."),
              beats=["Shot 1, 0-3.5s, telephoto: a huge tree crashes down across the narrow road in front of the Song column; horses rear. Avoid: anyone under the tree.",
                     "Shot 2, 3.5-7s, low in the bushes: highland men in indigo dash out, grab rice sacks from the halted pack horses and run back into the jungle. Avoid: fighting.",
                     "Shot 3, 7-10s, wide: the Song soldiers turn with raised spears toward the jungle, which is now completely still and empty. Avoid: any person visible in the trees."],
              sfx="a tree cracking and crashing, horses neighing, rapid bare feet in leaves, then sudden silence and birds",
              light="misty jungle light")),
        ("Đẩy", "NAR", "Quân Tống đi đến đâu, núi rừng im lặng đến đấy. Đêm xuống… lại nghe tù và khắp vách đá.", None, [],
         dict(setting="a Song army camp in a valley of the Lạng Châu mountains, winter night 1076, moonlight on karst cliffs",
              shot="One continuous slow aerial rise, no cut.",
              rhythm="a whole mountain range against a camp. If any fighting is shown, it is wrong.",
              rule=("CAMERA", "starting low among the tents, rising slowly to show the cliffs all around."),
              beats=["0-4s: Song soldiers sit around small fires in a valley camp, looking up nervously at the dark cliffs. Avoid: close-up faces.",
                     "4-10s, the camera rises: all around the valley, on the moonlit cliff tops, tiny points of torchlight appear one after another, then go out. Avoid: flags; any cut."],
              sfx="crackling fires, then buffalo horns echoing from cliff to cliff all around, the low drum",
              light="cold moonlight and small warm fires")),
        ("Chốt", "AT", "Em ở sông nghe kể mà phục. Giặc vào núi, đến cái cây cũng đứng về phía mình… cây ngã chắn đường.", None, ["AT"],
         dict(setting="the Lý defence line on the south bank of the Như Nguyệt river, winter evening 1076, campfire light",
              shot="One continuous shot, no cut.",
              rhythm="the soldier on the river admires the men in the mountains. If anyone else speaks, it is wrong.",
              rule=("CAMERA", "a still medium shot by the campfire, eye level."),
              beats=["0-4s: Anh Tư by the fire talks to the camera, a messenger in a highland indigo tunic beside him drinking from a bowl. Avoid: grinning.",
                     "4-7s: Anh Tư stands a small stick upright in the earth, then knocks it over flat with one finger. Avoid: exaggerated comedy.",
                     "7-10s: the messenger looks at the fallen stick, then at Anh Tư, and nods once, dead serious. Avoid: any cut."],
              sfx="the fire, the river, a light dry flute phrase",
              light="warm firelight at dusk")),
    ])

TAP["nx6"] = dict(
    ten="doi-nguoi-lay-dat", tieu_de="Đổi người lấy đất", ngay="Thứ Tư 6/1/2027 · 19h", loai="Tập cảm động, có một chút hài",
    nam="1079", nhan1="Đường lên biên giới · 1079",
    hook="Trả tù binh / lấy lại / một châu", hook2="Đánh nhau mấy năm / chia tay / một buổi sáng",
    end="Tập sau: / Đòi đất / bằng ngòi bút →",
    may="**Tracking dọc đường núi**: máy chạy ngang theo đoàn người. Clip 4 cẩu lên ở cửa ải.",
    mach="Năm 1079, hai bên đổi người lấy đất. Anh Tư đưa đoàn người Tống về biên giới. Cả đoàn đi nhanh hơn lính áp giải vì đang được về nhà. Anh Tư và một ông già học tiếng của nhau. Cảnh chia tay ở cửa ải.",
    su=["**A/B:** năm 1079 nhà Lý trả người Tống bị bắt từ các châu Khâm, Liêm, Ung; nhà Tống trả lại châu Quảng Nguyên (sử Việt và sử Tống).",
        "**Không nêu số người.**",
        "**Hư cấu:** ông già, chuyện học tiếng, cảnh chia tay."],
    canh=("Vertical 9:16, photorealistic cinematic historical film still, a mountain path toward the northern border of Đại Việt, "
          "autumn 1079, clear golden morning. A long line of Song civilians and former prisoners in faded grey and brown cloth "
          "clothes with small bundles walks up a winding path between green limestone hills; at the front, an old Song man with "
          "a white wispy beard and a walking stick; beside the line walks Anh Tư (the same man as the attached reference photo, "
          "now around 32) with a spear on his shoulder. Shot on Arri Alexa 35, anamorphic 35mm, fine grain, warm golden light, "
          "desaturated greens and browns. No chains, no ropes, no flags, no children, no text, no watermark."),
    song=True, age="around 32",
    clips=[
        ("Mở", "NAR", "Năm 1079, triều Lý trả người Tống bị bắt từ hồi đánh Ung Châu. Đổi lại, nhà Tống trả châu Quảng Nguyên.",
         "Năm một nghìn không trăm bảy mươi chín, triều Lý trả người Tống bị bắt từ hồi đánh Ung Châu. Đổi lại, nhà Tống trả châu Quảng Nguyên.", ["AT"],
         dict(setting="a mountain path toward the northern border of Đại Việt, autumn 1079, clear golden morning",
              shot="The video starts exactly on image_1. One continuous shot, no cut.",
              rhythm="prisoners who are no longer prisoners. If anyone is tied or chained, it is wrong.",
              rule=("CAMERA", "a smooth sideways tracking shot moving with the line of walkers, then rising slightly to show the hills ahead."),
              beats=["0-5s: the line of Song civilians walks up the path with their bundles, Anh Tư walking alongside. Avoid: ropes; chains; sad faces.",
                     "5-10s: the camera lifts a little: the path winds on over green hills toward a far mountain pass with a small wooden gate. Avoid: flags; any cut."],
              sfx="footsteps on stones, birds, wind in the grass, a warm folk theme with đàn bầu",
              light="clear golden morning")),
        ("Đẩy", "AT", "Em được sai đưa đoàn người về biên giới. Đi cả tháng, chẳng ai bỏ trốn… vì đang được về nhà.", None, ["AT"],
         dict(setting="the same mountain path, autumn 1079, golden midday haze",
              shot="One continuous shot, no cut.",
              rhythm="one visual joke: the guarded walk faster than the guards. If anyone runs away, it is wrong.",
              rule=("CAMERA", "sideways tracking at walking pace, Anh Tư in profile, talking to the camera."),
              beats=["0-4s: Anh Tư walks beside the line talking to the camera. Avoid: grinning.",
                     "4-7s: the walkers speed up, overtaking him one by one, eager, looking ahead toward the pass. Avoid: running away from the path.",
                     "7-10s: Anh Tư has to jog to catch up with the front of the line, spear bouncing on his shoulder, a little out of breath. Avoid: slapstick falling; any cut."],
              sfx="quickening footsteps, Anh Tư's breath, a light playful flute",
              light="golden midday haze")),
        ("Lật", "AT", "Có ông già dạy em được ba câu tiếng Tống. Em dạy lại ông ba câu tiếng mình… toàn câu mời cơm.", None, ["AT"],
         dict(setting="a resting place by a stream on the mountain path, autumn 1079, warm afternoon",
              shot="One continuous shot, no cut.",
              rhythm="two former enemies swapping words over rice. If anyone else's mouth moves for long, it is wrong.",
              rule=("CAMERA", "a still medium two-shot, both men sitting on a rock by the stream."),
              beats=["0-4s: Anh Tư and the old Song man sit side by side eating rice balls; Anh Tư talks to the camera. Avoid: grinning.",
                     "4-7s: the old man mouths a word silently and Anh Tư copies the shape of his lips, badly; the old man shakes his head. Avoid: open shouting.",
                     "7-10s: Anh Tư holds out a rice ball and makes an inviting gesture; the old man laughs softly without a sound and takes it. Avoid: any cut."],
              sfx="the stream, birds, a soft chuckle, the flute",
              light="warm afternoon light")),
        ("Chốt", "AT", "Đến cửa ải, ông quay lại vẫy tay. Đánh nhau mấy năm, chia tay có một buổi sáng… mà em nhớ mãi.", None, ["AT"],
         dict(setting="a wooden border gate on a mountain pass, autumn 1079, golden morning with mist in the valleys",
              shot="One shot turning into a crane-up, no cut.",
              rhythm="a farewell at the border. If there is any flag, it is wrong.",
              rule=("ENDING", "the clip ends high above the pass and endless misty mountains, Anh Tư a tiny figure at the gate."),
              beats=["0-4s: through the open wooden gate the old man turns back and raises his hand; Anh Tư, on this side, raises his hand too. Avoid: crying.",
                     "4-10s, the camera rises up and back: the line of travellers walks on down into the misty valleys on the far side; Anh Tư stays at the gate, a tiny figure, his hand still half raised. Avoid: flags; any cut."],
              sfx="wind on the pass, a buffalo bell far below, the theme swelling gently with strings and đàn bầu",
              light="golden morning, mist in the valleys")),
    ])

TAP["nx7"] = dict(
    ten="doi-dat-bang-ngoi-but", tieu_de="Đòi đất bằng ngòi bút", ngay="Thứ Bảy 9/1/2027 · 19h", loai="Tập sử, có hài nhẹ",
    nam="1084", nhan1="Trại Vĩnh Bình · 1084",
    hook="Đòi đất / bằng / ngòi bút", hook2="Không một mũi tên / mà đất / lại về",
    end="Tập sau: / Hết giặc / về quê cấy lúa →",
    may="**Nhìn trộm qua khung cửa**: Anh Tư đứng ngoài nghe, máy luôn đặt sau khung cửa hay mép rèm. Clip 4 cẩu lên trên núi biên giới.",
    mach="Gài từ nx1: người đỗ đầu năm 1075 nay đi đòi đất. Anh Tư khiêng hòm, tưởng vàng bạc hóa ra toàn sách. Đứng ngoài nghe bàn mấy ngày mà vẫn chỉ hiểu chữ \"nhất\". Kết: 6 huyện 3 động trở về mà không một mũi tên.",
    su=["**A:** năm 1084, triều Lý sai Lê Văn Thịnh đến trại Vĩnh Bình bàn việc biên giới với nhà Tống; nhà Tống trả lại 6 huyện 3 động (*Toàn thư*).",
        "**Người thật:** Lê Văn Thịnh chỉ thấy từ phía sau hay qua khung cửa, không nói; quan Tống không nêu tên.",
        "**Hư cấu:** Anh Tư khiêng hòm sách."],
    canh=("Vertical 9:16, photorealistic cinematic historical film still, a border post called Vĩnh Bình in the northern "
          "mountains, summer 1084, soft light. A courtyard of a timber hall with tiled roof (simple, not palatial); seen through "
          "the open wooden door frame (foreground anchor): inside, two low tables facing each other, maps and scrolls on them, a "
          "slim Vietnamese official in a dark robe seen from behind on one side, Song officials in long dark robes and black "
          "gauze caps on the other. Outside the door, Anh Tư (the same man as the attached reference photo, now around 37, a few "
          "grey hairs) stands holding a heavy wooden chest. Shot on Arri Alexa 35, anamorphic 35mm, fine grain, soft green-grey "
          "mountain light. No readable writing, no flags, no Forbidden-City roofs, no children, no text, no watermark."),
    song=True, age="around 37 with a few grey hairs",
    clips=[
        ("Mở", "NAR", "Năm 1084, triều Lý cử Lê Văn Thịnh lên trại Vĩnh Bình, bàn với nhà Tống chuyện biên giới.",
         "Năm một nghìn không trăm tám mươi tư, triều Lý cử Lê Văn Thịnh lên trại Vĩnh Bình, bàn với nhà Tống chuyện biên giới.", ["AT"],
         dict(setting="the border post of Vĩnh Bình in the northern mountains, summer 1084, soft light",
              shot="The video starts exactly on image_1. One continuous shot, no cut.",
              rhythm="a war fought with brushes. If the Vietnamese official's face is shown, it is wrong.",
              rule=("REAL PERSON", "the Vietnamese envoy is seen only from behind or as a silhouette in the doorway; he never speaks."),
              beats=["0-5s, through the door frame: inside, the envoy seen from behind unrolls a map on the low table; the Song officials lean forward. Avoid: his face; readable writing.",
                     "5-10s, slow push-in toward the door: Anh Tư outside shifts the heavy chest in his arms, peering in. Avoid: any cut."],
              sfx="paper unrolling, birds, mountain wind, a quiet low string theme",
              light="soft green-grey mountain light")),
        ("Đẩy", "AT", "Em theo đoàn làm lính khiêng hòm. Tưởng hòm vàng bạc, mở ra… toàn sách với giấy, nặng gãy vai.", None, ["AT"],
         dict(setting="the courtyard of the border post of Vĩnh Bình, summer 1084",
              shot="One continuous shot, no cut.",
              rhythm="one visual joke: a treasure chest full of books. If gold appears, it is wrong.",
              rule=("CAMERA", "a still medium shot, Anh Tư and the chest in the courtyard."),
              beats=["0-4s: Anh Tư sets the heavy chest down with a groan and talks to the camera. Avoid: grinning.",
                     "4-7s: he lifts the lid hopefully: inside, nothing but stacks of bound books and rolled paper. Avoid: readable writing; gold.",
                     "7-10s: he closes the lid slowly, rubs his sore shoulder, looks at the camera with a flat face. Avoid: any cut."],
              sfx="a heavy thud, a creaking lid, a little comic flute phrase",
              light="soft mountain daylight")),
        ("Lật", "AT", "Ông ngồi bàn với quan Tống mấy ngày liền, không to tiếng câu nào. Em đứng ngoài nghe… hiểu đúng chữ nhất.", None, ["AT"],
         dict(setting="outside the hall of the border post of Vĩnh Bình, summer 1084, days passing",
              shot="Two shots of the same frame through the door with ONE hard cut at 5.0s (day, then evening).",
              rhythm="patience as a weapon. If anyone shouts or bangs the table, it is wrong.",
              rule=("MATCH CUT", "both shots from the identical position behind the door frame; only the light and the papers change."),
              beats=["Shot 1, 0-5s, daylight: through the door the two sides sit calmly over maps; outside, Anh Tư leans on the wall, listening, talking to the camera in a low voice. Avoid: shouting.",
                     "Shot 2, 5-10s, hard cut to evening lamplight, identical framing: more papers piled up, the same calm figures; Anh Tư now squatting by the wall, chin in hand, drawing a single horizontal line in the dust with his finger. Avoid: time-lapse; camera movement."],
              sfx="low murmuring voices (no clear words), crickets in the evening, the quiet string theme",
              light="daylight then warm evening lamplight")),
        ("Chốt", "NAR", "Cuối cùng, nhà Tống trả lại sáu huyện, ba động. Không một mũi tên, đất mất… lại về.", None, ["AT"],
         dict(setting="the northern border mountains of Đại Việt, summer 1084, golden morning with mist",
              shot="One shot turning into a crane-up, no cut.",
              rhythm="land returns without a single arrow. If there is any fighting or flag, it is wrong.",
              rule=("ENDING", "the clip ends very high above endless misty limestone mountains and valleys with villages and rice terraces, Anh Tư a tiny figure on the road."),
              beats=["0-3s: Anh Tư walks out of the border post carrying the chest, now much lighter, swinging it a little. Avoid: grinning.",
                     "3-10s, the camera rises up and back: the road winds south through green valleys, villages with kitchen smoke, rice terraces, misty karst peaks to the horizon; Anh Tư becomes a tiny figure on the road. Avoid: flags; any cut."],
              sfx="wind, birds, a buffalo bell, the theme swelling into its widest note with strings and đàn bầu",
              light="golden morning with mist")),
    ])

TAP["nx8"] = dict(
    ten="het-giac-ve-que-cay-lua", tieu_de="Hết giặc về quê cấy lúa", ngay="Thứ Năm 14/1/2027 · 19h", loai="Tập kết chuỗi ngoại truyện, hài nhẹ",
    nam="1077", nhan1="Ruộng bên sông Như Nguyệt · xuân 1077",
    hook="Hết giặc / về quê / cấy lúa", hook2="Cắm tre / cả mùa đông / giờ cắm mạ",
    end="15/1 · 19h / Mông Cổ 1258 →",
    may="**Máy thấp sát mặt nước ruộng**: thấy mạ, chân, bóng người in nước. Clip 4 cẩu lên trên cánh đồng bên sông Như Nguyệt.",
    mach="Giảng hòa xong, đội giải tán. Anh Tư cấy lúa cạnh bãi lũy cũ, cấy thẳng tắp như hàng rào tre. Cai đội, giờ là hàng xóm, quát bắt cấy lại. Câu chốt nối sang Mông Cổ 1258: phải gần hai trăm năm sau mới lại có giặc lớn.",
    su=["**A:** mùa xuân 1077 hai bên giảng hòa, quân Tống rút; phòng tuyến bên sông Như Nguyệt (sông Cầu).",
        "**A:** cuộc kháng chiến lớn kế tiếp là chống Mông Cổ năm 1258, cách 181 năm (\"gần hai trăm năm\").",
        "**Hư cấu:** ruộng nhà Anh Tư, cai đội làm hàng xóm."],
    canh=("Vertical 9:16, photorealistic cinematic historical film still, rice fields beside the Như Nguyệt river, spring 1077, "
          "soft golden morning. Low camera just above the water of a flooded paddy: bright green rice seedlings, reflections; "
          "Anh Tư (the same man as the attached reference photo), trousers rolled up, knee-deep, bending to plant seedlings, "
          "half-turned to the camera; behind him, at the edge of the field, the remains of the old bamboo-stake palisade on the "
          "riverbank and the wide river. Shot on Arri Alexa 35, anamorphic 35mm, fine grain, fresh greens, soft gold and misty "
          "blue. No flags, no children, no text, no watermark."),
    clips=[
        ("Gieo", "AT", "Giảng hòa xong, đội em giải tán. Ai về làng nấy, giáo treo lên vách… tay lại cầm mạ.", None, ["AT"],
         dict(setting="rice fields beside the Như Nguyệt river, spring 1077, soft golden morning",
              shot="The video starts exactly on image_1. One continuous shot, no cut.",
              rhythm="a soldier becomes a farmer again. If any weapon is used, it is wrong.",
              rule=("CAMERA", "low, just above the water of the paddy, slowly tracking alongside Anh Tư."),
              beats=["0-4s: Anh Tư, knee-deep, talks to the camera while planting seedlings. Avoid: grinning.",
                     "4-7s: on the dyke behind him villagers walk by with hoes and baskets; a buffalo wades in the next field. Avoid: children.",
                     "7-10s: he plants a seedling right in front of the lens, water rippling. Avoid: any cut."],
              sfx="water splashing, birds, a buffalo lowing, a light folk flute",
              light="soft golden morning")),
        ("Đẩy", "AT", "Ruộng nhà em ngay cạnh bãi lũy cũ. Cắm tre cả mùa đông quen tay, giờ cắm mạ… thẳng như hàng rào.", None, ["AT"],
         dict(setting="the same rice fields by the old palisade on the Như Nguyệt river, spring 1077",
              shot="One continuous shot, no cut.",
              rhythm="one visual joke: rice planted like a military palisade. If the rows look natural, it is wrong.",
              rule=("CAMERA", "starts low on Anh Tư, then rises a little to show his rows next to the neighbours' rows."),
              beats=["0-4s: Anh Tư plants seedlings with sharp, precise, soldier-like movements, talking to the camera. Avoid: grinning.",
                     "4-7s: the camera rises a little: his rows are perfectly ruler-straight and tightly spaced like a palisade, beside the neighbours' loose, natural rows. Avoid: exaggerated comedy.",
                     "7-10s: behind his straight rows, the old bamboo palisade on the riverbank lines up exactly with them. Avoid: any cut."],
              sfx="splashing, birds, the flute with a little comic phrase",
              light="soft golden morning")),
        ("Lật", "CD", "Mày cấy kiểu gì mà thẳng như đóng cọc thế? Lúa chứ có phải chặn giặc đâu… cấy lại!", None, ["CD", "AT"],
         dict(setting="the rice fields by the old palisade on the Như Nguyệt river, spring 1077, late morning",
              shot="One continuous shot, no cut.",
              rhythm="the old boss, now a neighbour, still giving orders. If Anh Tư speaks, it is wrong.",
              rule=("CAMERA", "a still medium two-shot from the dyke; only the squad leader's mouth moves."),
              beats=["0-4s: the squad leader, now a farmer with a hoe on his shoulder and trousers rolled up, stops on the dyke and shouts at Anh Tư, pointing at the rows. Avoid: anyone else speaking.",
                     "4-7s: Anh Tư straightens up, seedlings in hand, and almost salutes out of habit. Avoid: grinning.",
                     "7-10s: the squad leader steps into the paddy, pulls out one seedling and replants it a little crooked, nods, satisfied. Avoid: any cut."],
              sfx="splashing, the shout echoing over the fields, birds, the flute",
              light="late morning light")),
        ("Chốt", "AT", "Sông Như Nguyệt yên rồi. Phải gần hai trăm năm sau mới lại có giặc lớn… lần ấy là Mông Cổ.", None, ["AT"],
         dict(setting="the fields along the Như Nguyệt river, spring 1077, golden late afternoon",
              shot="One shot turning into a crane-up, no cut.",
              rhythm="peace, and a hint of the far future. If there is any fighting or flag, it is wrong.",
              rule=("ENDING", "the clip ends very high above the green fields and the winding Như Nguyệt river in golden haze, Anh Tư a tiny figure in the paddy, the old palisade a thin line on the bank."),
              beats=["0-3s, low by the water: Anh Tư straightens his back, wipes his brow and looks at the river. Avoid: grinning.",
                     "3-10s, the camera rises up and back: green paddies, villages with kitchen smoke, the old bamboo palisade along the bank, the wide river curving away into the golden haze toward the north; Anh Tư becomes a tiny figure. Avoid: flags; any cut."],
              sfx="birds, wind over the rice, then the series theme returning in full with drums and đàn bầu, ending on one long note",
              light="golden late-afternoon light")),
    ])


# Phụ đề ngắt tay (mỗi dòng ≤ 25 ký tự, ≤ 6 dòng, không tách tên riêng)
SUB = {
 "nx1": ["Năm 1075, / trước khi có giặc, / triều đình mở / khoa thi đầu tiên. / Em được cắt / đứng gác trường thi.",
         "Các thầy ngồi viết / từ sáng đến tối. / Em đứng gác / từ sáng đến tối… / mà không ai cho em / tờ giấy.",
         "Em lén nhìn một bài. / Chữ đẹp như rồng bay… / em đọc được đúng một chữ: / chữ nhất.",
         "Người đỗ đầu / tên Lê Văn Thịnh. / Chín năm sau / ông đi đòi đất… / còn em vẫn chỉ biết / chữ nhất."],
 "nx2": ["Quân Tống rút rồi, / em được sai sang bờ bắc / dọn trại cũ. / Nghe nói hai ông tướng / về triều… / bị phạt.",
         "Ông chủ tướng / bị giáng chức, / ông phó tướng / cũng bị giáng. / Đánh thua đã buồn, / về nhà còn bị mắng.",
         "Em thấy cũng tội. / Lính bên ấy ốm nhiều, / xa nhà cả năm, / mà có ai muốn / sang đây đâu.",
         "Còn em thắng trận, / về được thưởng gì? / Cai đội bảo: / thưởng cho mày… / dọn nốt cái trại này."],
 "nx3": ["Đêm ấy ở sông Như Nguyệt, / em nghe vang lên / một bài thơ. / Nam quốc sơn hà… / Nam đế cư.",
         "Hỏi ai đọc, / cả đội mỗi người / nói một kiểu. / Người bảo Thái úy, / người bảo… / thần trong đền.",
         "Sử sau này chép bài thơ / gắn với trận Như Nguyệt, / nhưng không ghi ai làm. / Đến nay… / vẫn còn tranh luận.",
         "Ai viết thì em chịu. / Em chỉ biết đêm ấy / nghe xong, / cả đội ngồi thẳng lưng… / không ai buồn ngủ nữa."],
 "nx4": ["Bờ bắc sông Như Nguyệt, / mùa xuân năm 1077, / mưa phùn không dứt. / Một người lính Tống trẻ… / ngồi viết thư.",
         "Thư viết: / nước ở đây độc, / nhiều anh em ốm, / lương cạn dần. / Bên kia sông… / họ không chịu lùi.",
         "Đêm đêm, / anh nhìn sang bờ nam. / Bên ấy cũng có khói bếp… / cũng có người / đang nhớ nhà.",
         "Mùa xuân năm ấy, / hai bên giảng hòa. / Bức thư ấy… / anh tự mang về nhà, / không cần gửi nữa."],
 "nx5": ["Cuối năm 1076, / quân Tống tràn vào / vùng núi Lạng Châu. / Ở đó, / phò mã Thân Cảnh Phúc… / đang đợi.",
         "Ông cùng dân bản / không đánh trực diện. / Họ chặt cây lấp đường, / phục trong rừng, / cướp lương… / rồi biến mất.",
         "Quân Tống đi đến đâu, / núi rừng im lặng đến đấy. / Đêm xuống… / lại nghe tù và / khắp vách đá.",
         "Em ở sông / nghe kể mà phục. / Giặc vào núi, / đến cái cây cũng đứng / về phía mình… / cây ngã chắn đường."],
 "nx6": ["Năm 1079, / triều Lý trả người Tống / bị bắt từ hồi / đánh Ung Châu. / Đổi lại, nhà Tống / trả châu Quảng Nguyên.",
         "Em được sai / đưa đoàn người / về biên giới. / Đi cả tháng, / chẳng ai bỏ trốn… / vì đang được về nhà.",
         "Có ông già dạy em / được ba câu tiếng Tống. / Em dạy lại ông / ba câu tiếng mình… / toàn câu mời cơm.",
         "Đến cửa ải, / ông quay lại vẫy tay. / Đánh nhau mấy năm, / chia tay có một / buổi sáng… mà em nhớ mãi."],
 "nx7": ["Năm 1084, / triều Lý cử Lê Văn Thịnh / lên trại Vĩnh Bình, / bàn với nhà Tống / chuyện biên giới.",
         "Em theo đoàn / làm lính khiêng hòm. / Tưởng hòm vàng bạc, / mở ra… / toàn sách với giấy, / nặng gãy vai.",
         "Ông ngồi bàn / với quan Tống / mấy ngày liền, / không to tiếng câu nào. / Em đứng ngoài nghe… / hiểu đúng chữ nhất.",
         "Cuối cùng, / nhà Tống trả lại / sáu huyện, ba động. / Không một mũi tên, / đất mất… lại về."],
 "nx8": ["Giảng hòa xong, / đội em giải tán. / Ai về làng nấy, / giáo treo lên vách… / tay lại cầm mạ.",
         "Ruộng nhà em / ngay cạnh bãi lũy cũ. / Cắm tre cả mùa đông / quen tay, giờ cắm mạ… / thẳng như hàng rào.",
         "Mày cấy kiểu gì / mà thẳng như / đóng cọc thế? / Lúa chứ có phải / chặn giặc đâu… / cấy lại!",
         "Sông Như Nguyệt yên rồi. / Phải gần hai trăm năm sau / mới lại có giặc lớn… / lần ấy là Mông Cổ."],
}


# ---------------------------------------------------------------- phong cách từng tập (chốt 13/12)
# Mỗi tập một phong cách hình và một kỹ thuật quay; lời, phụ đề, hook giữ nguyên.
NOCN = ("NO Chinese Ming or Qing costumes, NO Forbidden-City roofs, NO Japanese or Korean clothes, no flags or banners, "
        "no blood, no wounds, no dead bodies, no children, no readable text, no watermark.")
VN = ("Đại Việt, Lý dynasty, 1070s-1080s: brown and indigo cotton clothes, short jackets, loose dark trousers, bare feet, "
      "topknots or cloth headbands, black-lacquered teeth; Lý soldiers with round rattan shields and long spears, NO metal helmets.")

PHONG = {
 "nx1": dict(
    ten="Hoạt họa mực trên giấy dó",
    may="**Khung đối xứng tuyệt đối, máy đứng yên, hài mặt lạnh.** Chuyển cảnh bằng giọt mực loang trên giấy. Clip 4 cẩu thẳng lên nhưng vẫn giữ đối xứng.",
    medium="Vietnamese ink-on-dó-paper 2D animation (hand-drawn brush-and-ink linework in black and dark brown, soft ink-wash shading, flat washes of earthy brown and indigo, rough handmade ivory dó paper with visible fibres in every frame, gentle hand-drawn line wobble)",
    style=lambda light: ("Style: Vietnamese ink-on-dó-paper 2D animation, brush-and-ink linework, soft ink washes, only black, dark brown, "
             f"earthy brown and indigo on rough ivory dó paper with fibres, {light}; transitions as ink drops spreading across the paper. "
             + VN + " All writing on paper is abstract brush marks, never readable characters. NOT Chinese shan-shui ink painting, "
             "NOT Japanese sumi-e, not anime, no seals or stamps, " + NOCN),
    at=("Anh Tư is the same drawn character as image_{n} (ink-on-dó-paper style): a lean man around 30, small topknot under a wide "
        "brown headband, thin mustache, a thin scar near his eyebrow, dark-brown tunic with a sash, loose black trousers, barefoot."),
    ref="anh_tu_muc.png",
    cam={1: ("CAMERA", "a perfectly symmetrical locked-off frame, one-point perspective with the rows of sheds meeting in the centre; Anh Tư exactly in the centre foreground; no camera movement; deadpan."),
         3: ("CAMERA", "the same symmetrical locked-off frame; the joke happens inside the frame as Anh Tư leans over to the desk beside him and back; no camera movement.")},
    rule4=("ENDING", "start in the symmetrical frame, then rise straight up and back keeping perfect symmetry until Anh Tư is a tiny dot at the centre of the gate; a single ink drop spreads at the end."),
    canh=("Vertical 9:16 still in Vietnamese ink-on-dó-paper animation style: black and dark-brown brush linework, soft ink wash, flat earthy brown "
          "and indigo washes, rough ivory dó paper texture with fibres. A perfectly symmetrical locked-off composition of a Lý-dynasty "
          "examination ground in spring 1075: two long rows of open thatched sheds receding to a central vanishing point, adult scholars in "
          "dark robes and cloth turbans kneeling at low desks writing with brushes (all brush strokes abstract and unreadable); in the exact "
          "centre foreground Anh Tư (the same drawn character as the attached reference sheet) stands guard with a spear, facing the camera, "
          "deadpan. Not Chinese shan-shui painting, no Forbidden-City roofs, no readable characters, no seals, no flags, no children, no text, no watermark.")),
 "nx2": dict(
    ten="Cảnh thật, phim tài liệu giả (mockumentary)",
    may="**Máy cầm tay kiểu phóng sự.** Anh Tư thỉnh thoảng liếc nhìn máy; máy zoom giật vào mặt đúng lúc gag (hai cái ghế, cái chổi) rồi giữ yên. Clip 4 kết bằng flycam bay lên.",
    medium="photorealistic mockumentary documentary film (handheld documentary camera, natural available light, 16mm-like grain, slightly off-centre framing as if caught by a documentary crew)",
    style=None,
    cam={1: ("CAMERA", "handheld documentary camera walking backward in front of Anh Tư; he glances into the lens now and then like someone being filmed for a documentary."),
         2: ("CAMERA", "handheld documentary camera at waist height; at 7s one quick snap zoom straight into Anh Tư's face as he sits down, then hold still for the rest of the clip."),
         3: ("CAMERA", "handheld documentary camera, quiet, drifting slowly closer to his hands; no zoom.")},
    rule4=("ENDING", "handheld; at 4s one quick snap zoom into Anh Tư's flat face holding the broom, hold 2 seconds; then the shot lifts off like a drone, rising high over the whole empty camp, Anh Tư a tiny figure sweeping."),
    light_extra="handheld documentary look with natural available light"),
 "nx3": dict(
    ten="Rối bóng, cắt giấy sau đèn dầu",
    may="**Máy tĩnh trước màn giấy.** Gần xa và to nhỏ chỉ do con rối tiến lại hay lùi xa ngọn đèn (gần đèn thì bóng to và nhòe). Clip 3 trượt ngang dọc một màn dài; clip 4 lùi ra thấy cả màn dài với hàng chục bóng nhỏ, ánh đèn ngả xanh như rạng sáng.",
    medium="shadow-puppet theatre film (crisp black cut-paper silhouettes with articulated joints on a glowing warm translucent paper screen lit from behind by a flickering oil lamp, grey half-shadow layers for distance, paper texture, soft vignette)",
    style=lambda light: ("Style: shadow-puppet theatre film: crisp black cut-paper silhouettes with small articulated joints on a glowing "
             f"translucent paper screen lit from behind by an oil lamp, {light}, layers of grey half-shadows for distance, visible paper "
             "texture and lamp flicker; amber, brown and black only. Silhouettes of Lý-dynasty Vietnamese soldiers: topknots, cloth "
             "headbands with hanging ends, short tunics, spears, round shields. No faces, no Chinese pi-ying ornate patterns, NO "
             "Forbidden-City roofs, no readable writing, no flags, no blood, no children, no text, no watermark."),
    at=("Anh Tư is the same shadow puppet as image_{n}: a silhouette with a small topknot, a wide headband whose ends hang at the back, "
        "a short tunic with a sash, loose trousers, bare feet, a long spear; always slightly larger because he is closest to the lamp."),
    ref="anh_tu_bong.png",
    cam={1: ("CAMERA", "a locked-off camera facing the paper screen; the slow 'push-in' is made by the Anh Tư puppet moving closer to the lamp, growing bigger and softer."),
         2: ("CAMERA", "a locked-off camera facing the screen; the whole group of puppets around the fire is in frame."),
         3: ("CAMERA", "the camera slides slowly sideways along a very long paper screen: the river, the line of tiny fires, then the temple silhouette with one glowing lamp behind it.")},
    shot={3: "One continuous slow sideways slide along the screen, no cut.", 4: "One continuous slow pull-back from the screen, no cut."},
    beats={3: ["0-5s: on the long screen, the shadow of the dark river curving through layers of grey mist, a line of tiny fire-glows behind the silhouettes of bamboo stakes. Avoid: flags.",
               "5-10s: the slide reaches the silhouette of the small temple on the dyke, its curved roof black against the glowing screen, one small lamp glowing warmly behind it. Avoid: Forbidden-City roofs; any cut."],
           4: ["0-4s: the Anh Tư silhouette by the fire sits bolt upright, spear upright; around him every soldier silhouette sits bolt upright too. Avoid: faces.",
               "4-10s: the camera pulls back: the screen turns out to be very long, with dozens of tiny upright soldier silhouettes and fire-glows along the dyke; the lamplight at the edges turns cool blue like dawn. Avoid: flags; any cut."]},
    rule4=("ENDING", "the camera pulls slowly back from the screen to reveal one very long paper screen with dozens of tiny upright soldier silhouettes along the dyke; at the edges the warm lamplight turns cool blue like dawn; Anh Tư's silhouette tiny by his fire."),
    canh=("Vertical 9:16 still of shadow-puppet theatre: crisp black cut-paper silhouettes on a glowing warm translucent paper screen lit from "
          "behind by a flickering oil lamp, layers of grey half-shadows for distance, paper texture and a soft vignette. Night on the Như "
          "Nguyệt river, 1077: in the background the silhouette of a small Vietnamese temple on a dyke with a curved roof, mist as soft grey "
          "layers; along the bottom a palisade of sharpened bamboo stakes; in front, the silhouettes of five soldiers dozing around a small "
          "fire with spears; one silhouette (Anh Tư, the same puppet as the attached reference sheet) in front, slightly larger, closest to "
          "the lamp. Amber, brown and black only. No faces, no readable writing, no flags, no text, no watermark.")),
 "nx4": dict(
    ten="Cảnh thật kiểu phim nghệ thuật, ống macro tông lạnh",
    may="**Ống macro, độ nét rất nông, máy trên chân máy nhỏ**: đầu bút, giọt mưa, ngón tay lạnh, đáy chum gạo; mặt người chỉ thấy mờ và một phần. Clip 3 tele nhìn qua sông; clip 4 macro lá thư rồi cẩu lên.",
    medium="photorealistic art-house film shot mostly with a macro lens (very shallow depth of field, cold grey-blue palette, heavy fine film grain, slow and still)",
    style=None,
    cam={1: ("CAMERA", "macro lens on a small tripod, very shallow focus: the wet brush tip on the paper, cold red fingers, a raindrop falling from the thatch; his face only soft and partial at the edge of frame."),
         2: ("CAMERA", "each shot a macro detail with very shallow focus: a shivering hand clutching a blanket and a bowl of water passed into it; the ladle scraping rice grains at the bottom of a jar; then a long lens from behind the soldier toward the far bank.")},
    light_extra="cold grey-blue palette, heavy fine grain, macro shallow focus",
    canh=("Vertical 9:16 photorealistic art-house film still, macro lens, very shallow depth of field, cold grey-blue palette, heavy fine film "
          "grain. Extreme close-up inside a damp bamboo-and-thatch hut, Song army camp, early spring 1077: the tip of a wet ink brush touching "
          "a small sheet of rough paper (the writing blurred and unreadable), a young soldier's cold red fingers holding it, the sleeve of a "
          "red-brown padded coat, a single raindrop falling from the thatch caught in soft lamplight; background melting into grey drizzle. "
          "No readable writing, no blood, no flags, no text, no watermark.")),
 "nx5": dict(
    ten="Cảnh thật kiểu phim hành động, flycam FPV",
    may="**Flycam FPV bay nhanh, thấp, luồn lách**: lao khỏi mỏm đá xuống hẻm núi, bay sát mặt đường lúc cây đổ, luồn vào bụi theo dân bản, vọt thẳng lên vách đá. Clip 4 đứng yên tuyệt đối bên lửa trại, tương phản với ba clip tốc độ.",
    medium="photorealistic action film shot with an FPV racing drone (fast, low, banking through gaps, motion blur on leaves, high contrast cold green and grey grade)",
    style=None,
    cam={1: ("CAMERA", "starts on image_1 behind the man on the ledge, then the FPV drone dives off the ledge past him, banks down the cliff face and races low into the gorge toward the column."),
         2: ("CAMERA", "ONE continuous FPV drone shot, no cuts: flying fast and low along the road toward the column, the huge tree crashing down just ahead, the drone swerves into the bushes and races with the highland men carrying rice sacks, then pulls straight up out of the trees above the halted soldiers."),
         3: ("CAMERA", "the FPV drone starts low among the tents, then rockets straight up the moonlit cliff face to the top as tiny torches appear all around the rim.")},
    beats={2: ["0-3.5s: the drone races low along the narrow road; a huge tree crashes down across the road just ahead of the Song column; horses rear. Avoid: anyone under the tree.",
               "3.5-7s: the drone swerves into the bushes beside highland men in indigo running with rice sacks taken from the halted pack horses. Avoid: fighting.",
               "7-10s: the drone pulls straight up out of the trees: below, the Song soldiers turn with raised spears toward a jungle that is now completely still and empty. Avoid: any person visible in the trees; any cut."]},
    rule4=("CAMERA", "after all the speed, a completely still medium shot by the campfire, eye level, locked-off."),
    light_extra="high-contrast action grade, cold greens and greys, motion blur",
    canh=("Vertical 9:16 photorealistic action-film still, FPV drone perspective just behind a tall man standing on a rock ledge high above a "
          "narrow jungle gorge between towering limestone karst cliffs in the north of Đại Việt, winter 1076, cold mist, high contrast cold "
          "green and grey grade. The man is seen from behind: dark indigo highland tunic, cloth turban, a crossbow on his back; far below, a "
          "long column of tiny Song soldiers in red-brown padded coats with pack horses winds into the gorge. No flags, no metal helmets, no "
          "children, no text, no watermark.")),
 "nx6": dict(
    ten="Hoạt hình 3D phương Đông trong trẻo",
    may="**Tracking ngang dài theo đoàn người**, ánh vàng, sương trong thung lũng; clip 3 trung cảnh hai người bên suối; clip 4 cẩu lên ở cửa ải.",
    medium="bright, clean East Asian 3D animated feature film (soft global illumination, gentle subsurface skin, painterly textures, crisp clean shapes, warm saturated but natural colors, appealing slightly stylized proportions, not chibi)",
    style=lambda light: ("Style: bright, clean East Asian 3D animated feature film, soft global illumination, painterly textures, "
             f"{light}, luminous mist, rich greens and golds, appealing slightly stylized proportions, expressive but natural acting. "
             + VN + " Song civilians in faded grey and brown clothes. Not anime, not chibi, not Chinese xianxia costumes, no glossy "
             "plastic toy look, " + NOCN),
    at=("Anh Tư is the same 3D animated character as image_{n}: a lean man around 32 with warm tan skin, small topknot under a wide faded "
        "brown headband, thin mustache, a thin scar near his eyebrow, dark-brown tunic with a sash, loose black trousers, bare feet."),
    ref="anh_tu_3d.png",
    canh=("Vertical 9:16 still from a bright, clean East Asian 3D animated feature film: soft global illumination, painterly textures, clear "
          "golden morning light, luminous mist in the valleys, rich greens. A mountain path toward the northern border of Đại Việt in autumn "
          "1079: a long line of Song civilians in faded grey and brown clothes with small bundles walks up a winding path between green "
          "limestone hills; at the front an old man with a white wispy beard and a walking stick; beside the line walks Anh Tư (the same 3D "
          "character as the attached reference sheet) with a spear on his shoulder. No chains, no ropes, no flags, no Chinese xianxia style, "
          "no text, no watermark.")),
 "nx7": dict(
    ten="Sa bàn và tượng gỗ nhỏ, chụp macro từ trên xuống (phương án B; phương án A bản đồ cắt giấy để dự phòng)",
    may="**Máy nhìn thẳng từ trên xuống bàn đàm phán** có sa bàn núi biên giới; ống macro tilt-shift, tượng gỗ cao khoảng 5 cm, chuyển động hơi giật kiểu stop-motion. Clip 4 máy bay thẳng lên khỏi sa bàn, núi mô hình hóa núi thật.",
    medium="macro tilt-shift miniature film of a hand-made terrain model (sa bàn) and hand-painted wooden figurines about 5 cm tall (matte paint with tiny brush marks, real soft window light, real shadows, slight stop-motion stutter at 12 frames per second)",
    style=lambda light: ("Style: macro tilt-shift miniature film: a hand-made terrain model of sculpted limestone peaks, moss-green "
             f"valleys, a winding blue river and tiny rice terraces on a dark wooden table, hand-painted wooden figurines about 5 cm tall, "
             f"{light}, real shadows, slight stop-motion stutter. Figurines in Lý-dynasty Vietnamese clothes (brown and indigo, topknots, "
             "headbands) and Song officials in long dark robes with black gauze caps. No plastic toy look, no readable writing, NO "
             "Forbidden-City roofs, no flags or banners, no blood, no children, no text, no watermark."),
    at=("Anh Tư is the same painted wooden figurine as image_{n}: a lean man around 37 with a few grey hairs, small topknot under a brown "
        "headband, thin mustache, dark-brown tunic with a sash, loose black trousers, bare feet."),
    ref="anh_tu_sa_ban.png",
    setting={1: "the negotiation table at the Vĩnh Bình border post, summer 1084, with a terrain model (sa bàn) of the northern border mountains on it",
             2: "the corner of the same negotiation table, summer 1084",
             3: "the same negotiation table with the terrain model, summer 1084, days passing"},
    shot={3: "Two shots of the same overhead frame with ONE hard cut at 5.0s (daylight, then evening lamplight)."},
    cam={1: ("CAMERA", "top-down overhead, looking straight down at the table; macro tilt-shift; the envoy figurine is seen only from above and behind."),
         2: ("CAMERA", "top-down overhead at the corner of the table; the Anh Tư figurine and the tiny chest fill the frame."),
         3: ("MATCH CUT", "both shots are the identical top-down overhead frame of the terrain model; only the light, the red thread and the piles of tiny papers change.")},
    beats={1: ["0-5s, overhead: a slim figurine in a dark robe (the envoy, seen from above and behind) stands on one side of the terrain model, Song official figurines on the other; a hand in a long dark sleeve lays a fine red thread along the mountain ridges to mark the border. Avoid: the envoy's face; readable writing.",
               "5-10s: at the edge of the table the Anh Tư figurine shifts a tiny heavy chest in his arms, peering at the model. Avoid: any cut."],
           2: ["0-4s: the Anh Tư figurine sets the tiny chest down at the table corner. Avoid: grinning.",
               "4-7s: its lid opens: nothing inside but stacks of tiny bound books and rolled paper. Avoid: readable writing; gold.",
               "7-10s: the lid closes slowly; the figurine rubs its shoulder and looks up at the lens. Avoid: any cut."],
           3: ["Shot 1, 0-5s, daylight overhead: the red thread lies along the southern ridges; small piles of tiny papers on both sides; the Anh Tư figurine stands at the table edge listening. Avoid: anyone shouting.",
               "Shot 2, 5-10s, hard cut to evening lamplight, identical framing: the red thread has been moved further north, six small carved markers now stand south of it; the Anh Tư figurine squats at the edge drawing one single straight line in the dust of the table. Avoid: time-lapse; camera movement."]},
    rule4=("ENDING", "start overhead on the terrain model, then rise straight up; as the camera climbs, the miniature mountains dissolve into real misty limestone mountains seen from far above, real villages and rice terraces; the tiny Anh Tư figurine becomes a tiny real man walking on the road."),
    canh=("Vertical 9:16 top-down overhead photograph, macro and tilt-shift, of a hand-made terrain model (sa bàn) of the northern border "
          "mountains of Đại Việt laid on a dark wooden negotiation table, summer 1084: sculpted limestone peaks in moss-green and grey, a "
          "winding blue river, tiny rice terraces and villages; a fine red thread along the ridges marks the border; a slim painted wooden "
          "figurine in a dark robe seen from above and behind on one side, Song official figurines in dark robes and black gauze caps on the "
          "other; at the table edge the figurine of Anh Tư (the same as the attached reference sheet) holding a tiny wooden chest. Soft window "
          "light, real shadows. No readable writing, no flags, no text, no watermark.")),
 "nx8": dict(
    ten="Tranh Đông Hồ sống động, clip cuối hóa cảnh thật",
    may="**Lia ngang chậm như mở cuộn tranh**, nhân vật cử động kiểu hình cắt rời; clip 4 tranh bong ra như giấy ướt, hóa cảnh thật bên sông Như Nguyệt rồi cẩu lên, nối sang Mông Cổ (cảnh thật) hôm sau.",
    medium="Vietnamese Đông Hồ folk woodblock print come to life (bold black woodblock outlines, flat natural colors of earth red, sophora yellow, indigo, leaf green and charcoal black, shimmering điệp seashell-powder paper texture, naive charming composition, figures animated gently like paper cut-outs)",
    style=lambda light: ("Style: Vietnamese Đông Hồ folk woodblock print come to life: bold black woodblock outlines, flat natural colors "
             f"(earth red, sophora yellow, indigo, leaf green, charcoal black), shimmering điệp seashell-powder paper texture with sparkle, "
             f"{light}, naive charming composition, gentle cut-out animation. Vietnamese farmers in short brown tunics, trousers rolled up, "
             "topknots and headbands, conical hats, buffaloes, egrets. No Chinese New Year print style, no readable writing, no seals, no "
             "flags, no blood, no children, no text, no watermark."),
    at=("Anh Tư is the same Đông Hồ print character as image_{n}: a farmer-soldier around 30, small topknot, brown headband, thin "
        "mustache, short brown tunic with a sash, trousers rolled up to the knee, bare feet."),
    cd=("The squad leader is drawn in the same Đông Hồ print style: a stocky man around 45, short greying beard, small topknot under a "
        "dark indigo headband, indigo tunic, trousers rolled up, a hoe on his shoulder."),
    ref="anh_tu_dong_ho.png", drop_cd_ref=True,
    cam={1: ("CAMERA", "a slow horizontal pan from left to right across the print, like unrolling a scroll, following Anh Tư."),
         2: ("CAMERA", "the same slow horizontal scroll-pan, then a slight rise to show his straight rows beside the neighbours' wavy rows."),
         3: ("CAMERA", "a still frame on the print, the two figures side by side like a scene in a woodblock print.")},
    rule4=("ENDING", "0-3s still a Đông Hồ print; from 3s the print peels and dissolves like wet paper into photorealistic live action of the same place, then a smooth crane rises very high above the real green fields and the winding Như Nguyệt river in golden haze, Anh Tư a tiny real figure in the paddy."),
    style4=("Style: starts as a Vietnamese Đông Hồ woodblock print (bold black outlines, flat earth red, sophora yellow, indigo, leaf green, "
            "shimmering điệp seashell-paper texture), then becomes photorealistic live action shot on Arri Alexa 35 with an anamorphic 35mm "
            "lens, fine film grain, golden late-afternoon light, slightly desaturated palette of green, gold and misty blue. " + VN + " " + NOCN),
    canh=("Vertical 9:16 Vietnamese Đông Hồ folk woodblock print: bold black outlines, flat earth red, sophora yellow, indigo and leaf green, "
          "shimmering điệp seashell-powder paper texture, naive charming composition. A flooded rice field beside the Như Nguyệt river in "
          "spring 1077: Anh Tư (the same Đông Hồ character as the attached reference sheet), knee-deep, bends planting rice seedlings, "
          "half-turned to the viewer; villagers with hoes on the dyke, a water buffalo and white egrets; along the riverbank the old "
          "palisade of bamboo stakes. No readable writing, no seals, no flags, no children, no text, no watermark.")),
}


def chars_block(refs, start, age, ph):
    lines = []
    for i, r in enumerate(refs):
        n = start + i
        if r == "AT":
            lines.append(ph["at"].format(n=n) if ph.get("at") else AT.format(n=n, age=age))
        else:
            lines.append(CD.format(n=n))
    return "\n".join(lines)


def audio(ai, cau):
    if ai == "NAR":
        return (f'Audio: SPOKEN LANGUAGE: VIETNAMESE ONLY. From 0.8s to 9.2s only the NARRATOR (off-screen voice-over) speaks, '
                f'once, at a calm natural pace, exactly: "{cau}" {V_NAR}')
    v = V_AT if ai == "AT" else V_CD
    who = "Anh Tư" if ai == "AT" else "the SQUAD LEADER"
    return (f'Audio: SPOKEN LANGUAGE: VIETNAMESE ONLY. From 0.4s to 9.2s only {who} speaks, once, exactly: "{cau}" {v}')


AI = {"NAR": "Dẫn chuyện", "AT": "Anh Tư", "CD": "Cai đội"}


def build(key):
    t = TAP[key]
    base = f"nn1077-{key}-{t['ten']}"
    age = t.get("age", "around 30")
    song = t.get("song", False)
    ph = PHONG.get(key, {})
    if ph.get("canh"):
        t = dict(t, canh=ph["canh"])
    if ph.get("may"):
        t = dict(t, may=ph["may"])
    ref_at = ph.get("ref", REF["AT"])
    md = [f"# Như Nguyệt 1077 · Ngoại truyện nối tiếp {key[2:]}/8: {t['tieu_de']}", "",
          f"**Đề xuất đăng: {t['ngay']}** · 4 clip × 10 giây, khoảng 40 giây · dọc 9:16 · một bản dùng chung TikTok, YouTube, Facebook · {t['loai']}.", "",
          f"**Mạch:** {t['mach']}", "",
          f"**Phong cách hình:** {ph.get('ten', 'Cảnh thật')} (chốt 13/12, xem ảnh mẫu ở `../phong-cach-la/style-ngoai-truyen-nhu-nguyet.md`).", "",
          f"**Máy quay của tập:** {t['may']}", "",
          "**Luật giữ nguyên:** mỗi clip chỉ một người nói; không máu, không ai chết trên hình, không cờ, không số quân, không trẻ em; người thật chỉ thấy từ xa hoặc từ phía sau, không nói; đối phương không nêu tên và được nhìn bằng con mắt cảm thông.", "",
          "## Xem nhanh: lời", "", "| Clip | Nhịp | Người nói | Lời | Số chữ |", "|---|---|---|---|---|"]
    plan = [f"# Dựng: python3 ../tools/tiktok.py {base}.plan.txt {base}.mp4  (một bản dùng chung TikTok, YouTube, Facebook)",
            f"hook: {t['hook']}", f"end: {t['end']}", "nhan: AI tái hiện · lời thoại hư cấu", "end_giay: 1.6", "chuyen: cat", ""]
    subs = []
    for i, (nhip, ai, cau, doc, refs, p) in enumerate(t["clips"], 1):
        w = len(re.findall(r"\w+", cau))
        md.append(f"| {i} | {nhip} | {AI[ai]} | {cau} | {w} |")
        lab = t["nhan1"] if i == 1 else ""
        extra = " | chuyen=fadeblack:0.4" if i == 4 else ""
        plan.append(f"clip: {base}-{i}.mp4 | {lab}{extra}")
        a, b = ("0.8", "9.2") if ai == "NAR" else ("0.4", "9.2")
        sub = SUB[key][i - 1] if key in SUB else " / ".join(wrap(cau))
        assert re.sub(r"[ /]", "", sub) == re.sub(r" ", "", cau), (key, i)
        subs.append(f"sub: {i} | {a}-{b} | " + sub)
    plan += [""] + subs
    md += ["", f"**Hook:** `{t['hook']}` · dự phòng: `{t['hook2']}`", "",
           f"**Câu cuối trên màn hình:** `{t['end']}`", "",
           f"**Chữ hậu kỳ clip 1:** \"{t['nhan1']}\", 0.6–3.6s.", "",
           "**Ảnh cần có:** `" + f"{base}-canh.png" + f"` (prompt bên dưới), `{ref_at}`"
           + (" (tạo từ prompt ảnh mẫu nhân vật trong file phong cách)" if ref_at != REF["AT"] else "")
           + (", `cai_doi_sheet.png` (chép từ thư mục mong-co-1258)" if any("CD" in c[4] for c in t["clips"]) and not ph.get("drop_cd_ref") else "") + ".", "",
           f"## Ảnh khung đầu clip 1: lưu thành `{base}-canh.png`" + (f" (kèm `{ref_at}`)" if "Anh Tư" in t["canh"] else ""), "",
           "```", t["canh"], "```", ""]
    for i, (nhip, ai, cau, doc, refs, p) in enumerate(t["clips"], 1):
        first = (i == 1)
        refs = [r for r in refs if not (r == "CD" and ph.get("drop_cd_ref"))]
        att = [ref_at if r == "AT" else REF[r] for r in refs]
        p = dict(p)
        for k2 in ("setting", "shot"):
            if i in ph.get(k2, {}):
                p[k2] = ph[k2][i]
        if i in ph.get("cam", {}):
            p["rule"] = ph["cam"][i]
        if i == 4 and ph.get("rule4"):
            p["rule"] = ph["rule4"]
        if i in ph.get("beats", {}):
            p["beats"] = ph["beats"][i]
        head = f"File Muse: `{base}-{i}.mp4`"
        if first:
            head += f" · Ảnh khung đầu: `{base}-canh.png`"
        if att:
            head += " · Đính kèm: " + " ".join(f"`{a}`" for a in att)
        md += [f"## Clip {i} · {nhip}", "", head, ""]
        medium = ph.get("medium", "photorealistic cinematic AI historical film")
        body = [f"Vertical 9:16 video, 10 seconds, {medium}, {p['setting']}. {p['shot']}", ""]
        if refs:
            body += [chars_block(refs, 2 if first else 1, age, ph), ""]
        if "CD" in [c for c in t["clips"][i - 1][4]] and ph.get("drop_cd_ref") and ph.get("cd"):
            body += [ph["cd"], ""]
        body += [f"RHYTHM: {p['rhythm']}", f"{p['rule'][0]} RULE - VERY IMPORTANT: {p['rule'][1]}", ""]
        body += p["beats"] + [""]
        light = p["light"] + (", " + ph["light_extra"] if ph.get("light_extra") else "")
        if i == 4 and ph.get("style4"):
            sty = ph["style4"]
        elif ph.get("style"):
            sty = ph["style"](light)
        else:
            sty = style(light, song)
        body += [audio(ai, doc or cau) + f" Under it: {p['sfx']}.", "", sty]
        md += ["```"] + body + ["```", ""]
    md += ["## Lịch sử", ""] + [f"- {s}" for s in t["su"]] + [""]
    md += ["## Đăng bài", "",
           f"**Tiêu đề:** `{t['tieu_de']} | Như Nguyệt 1077 ngoại truyện`", "",
           f"**Mô tả:** {t['mach']} Bạn muốn Anh Tư kể tiếp chuyện nào? 👇", "",
           "**Hashtag:** `#povlichsu #POV #lichsuvietnam #nhunguyet1077 #lythuongkiet #anhtu #xuhuong #fyp` (YouTube bỏ `#fyp #xuhuong`; Facebook đổi thành `#NhuNguyet1077 #LichSuVietNam`).", "",
           "Khi đăng: bật nhãn \"Nội dung do AI tạo\" (TikTok), \"Thông tin về AI\" (YouTube), nhãn nội dung AI (Facebook)."]
    open(base + ".md", "w").write("\n".join(md) + "\n")
    open(base + ".plan.txt", "w").write("\n".join(plan) + "\n")
    return base


if __name__ == "__main__":
    for k in (sys.argv[1:] or list(TAP)):
        print(build(k))
