#!/usr/bin/env python3
"""Tập 8 Bạch Đằng 1288 (bản hoành tráng) dạng IMAGE TO VIDEO.
- 12 clip image to video: mỗi clip một ảnh khung đầu RIÊNG (đúng cỡ cảnh, đúng tư thế ngay trước hành động) + prompt chỉ tả
  chuyển động, máy quay, âm thanh, khung cuối (skill cinematic-director-video: không tả lại thứ đã có trong ảnh).
- 01/12: theo ý anh, cả 18 clip đều image to video (6 cảnh máy bay lớn cũng có ảnh khung đầu riêng).
Lời thoại, phụ đề, thời lượng giữ nguyên `_tap8_hoanh_trang.py`.
Chạy: python3 _tap8_i2v.py → content/xuat/txt/bd1288-tap8-i2v/ + zip + md + Word
"""
import os
import sys
import zipfile

import _tap8_hoanh_trang as H
from _tap3 import SO_RULE
from series import loi_muse, tieng_viet

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "bd1288-tap8-i2v"
OUT = os.path.join(HERE, "..", "xuat", "txt", NAME)

T2V = {}  # 01/12: anh muốn cả 18 clip đều image to video

IMG_TAIL = ("Photorealistic live-action film still, overcast natural light unless stated, desaturated steel-blue and earth "
            "tones, 35mm film grain, vertical 9:16. Trần dynasty Vietnam, 1288: topknots, black-lacquered teeth, brown "
            "cotton tunics. No text, no flags or banners, no blood.")
TU_IMG = ("Use the attached reference photo of Anh Tư (if attached) for his face, hair and clothes: a lean Vietnamese man around 30, deeply tanned, small "
          "topknot above a faded brown cloth headband, thin mustache and stubble, black-lacquered teeth, thin scar near the "
          "eyebrow, coarse dark-brown cotton tunic with a brown sash.")
STAKE = ("Each stake is one whole stripped tree trunk as thick as a man's thigh, crude sharpened tip, slanting downstream, "
         "about one metre apart.")
HEAD = ("Image-to-video: the attached image is the first frame. Keep the place, the people, their faces, clothes and the "
        "light exactly as in the image{tu}. Animate only what is written below.")
FLOAT = "Handheld shot. Throughout, maintain an extremely subtle, breath-like camera float to enhance presence."
RULES = ("Rules: photorealistic live-action, same colours and light as the image; natural small reactions, no grinning; "
         "no text, no flags or banners, no blood, no dead bodies, nobody falls into deep water.")
FIGHT = ("Combat realism: like documentary footage, slow heavy movement in mud, few men in close view, no sword fencing, "
         "no weapon touching a body, nobody hurt.")

# số clip: (ảnh khung đầu, hành động theo giây, máy quay, âm thanh, khung cuối, có Anh Tư?, giao tranh?)
I2V = {
    1: ("Underwater shot at night, 24mm, in dark greenish river water: rows of thick dark stake logs slanting downstream, "
        "moonlight rippling down on them from the surface above, a few small fish between them, silt drifting. " + STAKE,
        "0-5s: the camera glides slowly forward between the rows of stakes, moonlight rippling over the wood, a fish darts "
        "away. 5-10s: the camera rises slowly toward the silver surface and breaks through it: above the water there is only "
        "a calm silver river and black limestone karsts under the moon; the stakes are completely hidden.",
        "slow underwater glide, 24mm, then rising through the surface", "muffled underwater hush, a slow heartbeat drum, "
        "then night air and quiet water", "calm silver water under the moon, nothing visible", False, False),
    3: ("Medium shot from directly behind, 50mm, at dawn on a bare rock hilltop: a broad figure in a dark cloak (Trần Hưng "
        "Đạo, seen ONLY from behind, face never visible) stands perfectly still at the cliff edge; a few officers behind him; "
        "below, part of a wide river in golden mist is visible beyond his shoulder.",
        "0-4s: wind moves the cloak; the figure does not move. 4-10s: the camera rises slowly past his shoulder and over the "
        "cliff edge, revealing the whole river bend about 600 m wide at full high tide in golden mist, small boats hidden in "
        "every creek along both banks, troops lying in the mangroves.",
        "from behind, 50mm, a slow rise over his shoulder motivated by what he is looking at", "wind on the hilltop, distant "
        "birds, low strings rising", "the whole river bend below the hill in golden mist", False, False),
    4: ("Low shot just above the water, 24mm, in morning golden mist on a wide river between karsts: a few small Trần boats "
        "with six rowers each flee upriver toward the camera, oars flashing, men looking back over their shoulders; right "
        "behind them the tall bows of big Yuan junks with brown matting sails fill the background.",
        "0-4s: the boats race toward and past the camera, spray across the lens. 4-10s: the camera lifts and turns to look "
        "back: the river behind them is covered bank to bank by junks in columns, their sails like hundreds of brown "
        "leaves, stretching back toward the sea.",
        "racing low over the water, 24mm, then lifting and turning back toward the fleet", "rushing water, oars, creaking "
        "sails, the fleet's drums", "the endless fleet filling the river behind the small boats", False, False),
    2: ("Medium shot, 50mm. Dawn mist at the muddy edge of the wide Bạch Đằng river behind tall reeds. Anh Tư stands "
        "CHEST-DEEP in the calm water facing the camera, arms wrapped around himself against the cold; under the clear water "
        "a thin red cloth band is tied around each knee. Behind him Trần soldiers lie flat in the reeds with bows; beyond "
        "the reeds, far away, the tops of brown matting sails.",
        "0-2s: he shivers and rubs his arms under the water, ripples spreading around his chest. 2-9s: he whispers to the "
        "camera and points down at his submerged knees with one finger. The soldiers in the reeds stay completely still.",
        "static medium shot, 50mm; a very slight push-in starts when he points down",
        "lapping water, rustling reeds, distant drums of the fleet", "Anh Tư chest-deep, pointing down", True, False),
    5: ("Medium low-angle shot, 50mm, on the bow deck of a big Yuan wooden war junk sailing upriver, tall brown bamboo-mat "
        "sails behind, rows of soldiers in leather lamellar armor and round helmets, limestone cliffs passing. At the rail stands the Yuan "
        "officer: a tall man in his 40s with a thin mustache, lamellar armor with bronze plates, a round helmet with a red "
        "tassel, a sword in his hand, squinting toward the far bank.",
        "0-3s: he leans on the rail and squints down toward the far bank. 3-6s: he laughs and points with his sword. 6-9s: he "
        "turns and waves the sword upriver at his men; two soldiers behind him glance at each other.",
        "medium low angle, 50mm, a slow pan following his sword from the bank to upriver",
        "wind in the sails, creaking timber, the fleet's drums", "the officer laughing, sword pointing upriver", False, False),
    6: ("Low close shot, 35mm, inside dense mangroves at high tide: tangled roots in brown water, green shade; a row of Trần "
        "soldiers lies flat among the roots with loaded crossbows and spears, leaves tucked into their tunics; the nearest "
        "soldier's finger rests on the crossbow trigger, sweat on his temple; through gaps between the trunks, 30 m away, the "
        "dark wooden hull of a big Yuan junk slides past.",
        "0-4s: the nearest soldier does not blink; a drop of sweat runs down his temple; his finger stays still on the "
        "trigger. 4-10s: the shadow of the passing hull slides over the row of hidden soldiers through the trunks, then "
        "another hull, and another; nobody moves.",
        "low close shot, 35mm, a slow slide along the row of hidden soldiers", "water lapping on the roots, insects, the "
        "creak of passing hulls, the fleet's drums passing", "the row of hidden soldiers, a huge hull passing beyond the trunks",
        False, False),
    7: ("High wide shot, 24mm, over the Bạch Đằng river between karsts at late morning: the great Yuan fleet in the middle "
        "of the river; the water is still high but brown mud flats are just starting to show along both banks.",
        "0-4s: the water visibly drops more than a metre, the mud flats spread wider along both banks. 4-10s: as the camera "
        "descends toward the water, row after row of thick dark stake logs breaks the surface across the whole river in "
        "front of the fleet, like teeth; a soldier on the mud beside the nearest stake shows the scale. " + STAKE,
        "high wide shot, 24mm, a slow descent toward water level", "draining water, a grinding crunch of wood, shouts on "
        "the decks, drums rising", "rows of stakes across the whole river in front of the fleet", False, False),
    8: ("Low wide shot at water level, 35mm, mid-river between limestone karsts as the tide falls. The bow of the lead "
        "Yuan war junk, 30 m long, its rail 5 m above the water, is about to ride onto three thick dark stake logs whose "
        "tips have just broken the surface; a second junk follows close behind; mud flats appearing on the banks. " + STAKE,
        "Slow motion. 0-3s: the bow rides UP onto the three stake logs, the hull planks crack and splinter. 3-6s: the junk "
        "stops dead, its mast whips forward, a 20 m sail tears and sags, soldiers stumble and grab the rails. 6-10s: the "
        "second junk rams its stern, then a third rams the second. Nobody falls into the water.",
        "static, low at water level, 35mm, slow motion", "grinding crunch of wood on wood, cracking planks, tearing canvas, "
        "shouts", "the lead junk impaled, a chain of jammed junks behind it", False, False),
    9: ("Medium wide shot, 35mm, on the crowded deck of a big Yuan junk stuck on the stakes as the tide falls, the deck "
        "tilting; six Yuan soldiers in leather lamellar armor and round helmets brace their feet and shove a long bamboo pole down against a thick "
        "stake log; others hold axes by the ropes; crates and sacks stacked by the rail; other stuck junks all around.",
        "0-4s: the six men heave on the pole, it bends, and snaps. 4-7s: others cut the ropes and heave crates over the side; "
        "they splash into the shallow water. 7-10s: the deck tilts a little more, men grab the rail; the ship does not move "
        "at all; on the junk beside them other soldiers are doing the same.",
        "medium wide, 35mm, handheld on the tilting deck", "shouts, groaning timber, the crack of the snapping pole, splashes",
        "the tilted deck, a snapped pole, the ship still stuck", False, True),
    10: ("Low shot from water level, 35mm, from where Anh Tư stands in the reeds: a small Trần war boat about 6 m long with "
         "six rowers swings in beside the reeds; the squad leader, a gruff man in his 40s in a dark tunic with a short sabre "
         "and a round rattan shield on his back, leans out over the bow with one hand stretched toward the camera.",
         "0-3s: the boat glides in, the rowers back-water and spray flies off the oars. 3-9s: the squad leader leans further "
         "out, shouts straight at the camera and beckons hard with his hand, impatient; the rowers hold the boat steady.",
         "static low shot, 35mm, the squad leader looking straight into the lens", "oars, splashing, distant battle drums",
         "the squad leader holding out his hand from the boat", False, False),
    11: ("Medium shot, 35mm, inside the small Trần war boat: Anh Tư, soaking wet, red cloth bands on his knees, is half "
         "over the side being hauled in by two rowers gripping his arms; the other rowers pull hard; battle smoke far behind.",
         "0-3s: the rowers haul him over the side and he flops onto the bottom boards like a wet log, legs stiff. 3-5s: he "
         "sits up at an oar, dripping. 5-9s: he speaks to the camera with a mild smile and starts rowing.",
         "handheld medium shot inside the boat, 35mm", "splashing, oars, a thud on the boards, drums",
         "Anh Tư rowing, dripping wet", True, False),
    12: ("Medium shot, 35mm, at dawn on a bare hilltop 80 m above the river: a bronze-studded war drum about 2 m across on a "
         "wooden frame, two drummers with long sticks raised; far below, the river with the stuck Yuan fleet among the "
         "stakes; far away and seen only from behind, a broad figure in a dark cloak watching.",
         "0-3s: the drummers strike; the drum skin shudders and dust jumps off it. 3-10s: the camera pushes past the drum and "
         "tilts down over the cliff edge toward the river: hundreds of small Trần boats burst out at once from the upstream "
         "bend and from creeks on both banks, drawing white wakes that converge like three arrows on the stuck fleet, while "
         "volleys of arrows arc from both banks.",
         "medium shot, 35mm, then a push past the drum and a tilt down over the cliff edge", "three huge drum beats, "
         "hundreds of oars, battle cries, drums at full power", "three fans of white wakes closing on the stuck fleet",
         False, False),
    13: ("Long-lens shot, 85mm, from the reeds through smoke and haze: wide knee-deep grey mud flats at low tide; loose groups "
         "of Trần soldiers with round rattan shields wade toward a tilted 30 m Yuan junk resting on thick stake logs; "
         "several carry ropes with iron hooks. " + STAKE,
         "0-4s: they wade slowly; one stops to pull a comrade out of the mud. 4-7s: ropes with iron hooks are swung and "
         "thrown at the rail; most fall short and splash into the mud. 7-10s: one hook catches the rail and a soldier starts "
         "to climb the rope slowly, his bare feet slipping on the wet planks.",
         "long lens, 85mm, a slow handheld push from the reeds", "sucking mud, splashes, thuds of hooks on wood, distant shouts",
         "a soldier slowly climbing a rope up the hull", False, True),
    14: ("Medium shot at chest height, 50mm: Anh Tư wades knee-deep through grey mud behind a round frayed rattan shield "
         "held in front of him; smoke drifts; tilted junks behind.",
         "0-3s: he wades forward, the camera jolting with each step. 3-5s: an arrow thuds into the shield and the jolt pushes "
         "his arm back, then a second arrow. 5-9s: he stops, breathes, glances at the two arrows sticking out, keeps wading "
         "and speaks to the camera, out of breath.",
         "handheld at chest height beside him, 50mm", "sucking mud, two dull arrow thuds, heavy breathing",
         "Anh Tư behind a shield with two arrows in it", True, True),
    15: ("Medium wide shot, 35mm, on the wet deck of a stuck Yuan junk tilted about 20 degrees: Anh Tư is climbing over the "
         "rail; a few steps away a tired Yuan soldier in leather lamellar armor and round helmets holds a spear; a leaning mast stands between "
         "them; hands of Trần soldiers appear on the rail behind.",
         "0-3s: Anh Tư's feet slide on the wet planks; the Yuan soldier's feet slide too. 3-6s: both drift down slowly on "
         "their backsides into the same leaning mast and grab it from opposite sides, out of breath, staring at each other. "
         "6-9s: Trần soldiers climb over the rail behind with shields; the Yuan soldier slowly lays his spear on the deck.",
         "medium wide, 35mm, handheld", "creaking timber, sliding feet, heavy breathing, a spear clattering on the deck",
         "Anh Tư and the Yuan soldier both hugging the mast, the spear on the deck", True, True),
    16: ("Low angle from the mud looking up, 24mm: the hull of a 30 m Yuan junk resting on three thick stake logs, a crack in "
         "its planks, its tall mast leaning; another junk beside it; far away at the edge of the reeds, small figures of Yuan "
         "soldiers wading toward the bank. " + STAKE,
         "0-4s: the crew back-paddles, the ship jerks backward and sinks deeper onto the stakes; the crack climbs the planks. "
         "4-7s: the mast snaps and falls slowly across the deck of the next junk. 7-10s: far away at the reeds, rows of Trần "
         "soldiers rise with spears lowered and the Yuan soldiers drop their weapons and kneel in the mud. Nobody is crushed.",
         "low angle from the mud, 24mm, a slow tilt up following the falling mast", "groaning timber, a loud crack, the "
         "mast crashing, distant shouts", "dozens of tilted junks, kneeling men at the reeds", False, True),
    17: ("High wide shot, 24mm, at sunset over the Bạch Đằng river glowing orange between karsts: hundreds of stuck Yuan "
         "junks tilted among the stakes all the way to the sea mouth, thin smoke rising, small Trần boats between them, long "
         "lines of prisoners sitting on the banks.",
         "0-10s: the camera glides slowly along the river toward the sea; thin smoke drifts across the sun; small boats move "
         "calmly between the tilted junks; on the banks the prisoners sit quietly in long lines.",
         "slow high glide along the river, 24mm", "calm water, gulls, distant voices, a low orchestral swell",
         "the river full of stuck junks at sunset", False, False),
    18: ("Medium shot, 50mm, at sunset: Anh Tư stands ankle-deep in the shallows at the river's edge, the red cloth bands "
         "still on his knees, holding the wet hem of his tunic; behind him, under a burning orange sky, hundreds of big "
         "junks sit stuck and tilted among thick stake logs, thin smoke rising.",
         "0-1.4s: he wrings water out of his tunic and lets it drop. 1.4-9s: he looks at the camera, calm, a faint smile, "
         "and speaks.", "static medium shot, 50mm", "calm water, gulls, a soft bamboo flute",
         "Anh Tư ankle-deep at sunset, the stuck fleet behind him", True, False),
}


def i2v_prompt(n, c):
    img, act, cam, sound, final, tu, fight = I2V[n]
    a, b, text = c["line"]
    return " ".join(x for x in [
        tieng_viet(H.WHO[c["who"]], H.VOICE[c["who"]], loi_muse(text), a, b),
        HEAD.format(tu="; Anh Tư's face stays the same face as in the image" if tu else ""),
        f"Action, in order: {act}", f"Camera: {cam}. {FLOAT}", FIGHT if fight else "",
        f"Sound: {sound}; any music very low under the voice.", f"Final frame: {final}, stable and clean.",
        RULES, SO_RULE] if x)


def main():
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(OUT):
        os.remove(os.path.join(OUT, f))
    rows, md = [], ["# Bạch Đằng 1288, tập 8 bản hoành tráng · bản IMAGE TO VIDEO", "",
                    "Lời thoại, phụ đề, thời lượng giữ nguyên bản hoành tráng (`bd1288-tap8-hoanh-trang.md`); file dựng vẫn "
                    "dùng `bd1288-tap8-hoanh-trang.plan.txt`, đặt tên clip Muse y như cũ (`bd1288-tap8-hoanh-trang-1..18.mp4`).", "",
                    "**Cách làm:** clip image to video thì tạo ảnh khung đầu riêng của clip đó trước (kèm `anh_tu_ref.png` nếu có "
                    "Anh Tư), soát ảnh (cọc to, không cờ, không chữ), rồi đưa ảnh vào Muse chế độ image to video và dán prompt. "
                    "Prompt image to video không tả lại cảnh và trang phục (ảnh đã có), chỉ tả chuyển động, máy quay, âm thanh, "
                    "khung cuối. Clip text to video dán prompt đầy đủ như cũ.", "",
                    "| Clip | Cách làm | Người nói | Lý do |", "|---|---|---|---|"]
    for n, c in enumerate(H.CLIPS, 1):
        if n in T2V:
            txt = H.video_prompt(c)
            open(f"{OUT}/clip-{n:02d}-text-to-video.txt", "w", encoding="utf-8").write(txt + "\n")
            rows.append(f"{n} text to video")
            md.append(f"| {n} | **Text to video** | {H.NAME[c['who']]} | {T2V[n]} |")
        else:
            img = I2V[n][0] + (" " + TU_IMG if I2V[n][5] else "") + " " + IMG_TAIL
            open(f"{OUT}/clip-{n:02d}-anh-khung-dau.txt", "w", encoding="utf-8").write(img + "\n")
            open(f"{OUT}/clip-{n:02d}-image-to-video.txt", "w", encoding="utf-8").write(i2v_prompt(n, c) + "\n")
            rows.append(f"{n} image to video")
            md.append(f"| {n} | Image to video | {H.NAME[c['who']]} | ảnh khung đầu riêng"
                      + (", kèm `anh_tu_ref.png`" if I2V[n][5] else "") + " |")
    open(f"{OUT}/00-doc-truoc.txt", "w", encoding="utf-8").write(
        "Bạch Đằng 1288 · tập 8 bản hoành tráng · bản image to video · 18 clip × 10 giây (Muse)\n\n"
        "1. Clip image to video: tạo ảnh từ clip-NN-anh-khung-dau.txt (kèm anh_tu_ref.png nếu có Anh Tư), soát ảnh, rồi "
        "đưa ảnh vào Muse chế độ image to video và dán clip-NN-image-to-video.txt.\n"
        "2. Clip text to video: dán clip-NN-text-to-video.txt (đính kèm ảnh cọc mẫu nếu có cọc).\n"
        "3. Đặt tên file Muse: bd1288-tap8-hoanh-trang-1.mp4 … -18.mp4, bỏ vào một thư mục Drive mới rồi gửi link để kiểm tra.\n"
        "4. Clip 6 (mai phục rừng đước) và clip 9 (boong thuyền giặc) là hai cảnh chiến trường thay cho hai clip Anh Tư ngâm "
        "nước (sửa 01/12).\n\nCách làm từng clip: " + " · ".join(rows) + "\n")
    md += ["", "Các file prompt nằm trong `content/xuat/txt/bd1288-tap8-i2v/` và zip cùng tên.", ""]
    for n, c in enumerate(H.CLIPS, 1):
        if n in I2V:
            md += [f"## Clip {n} · image to video", "", f"**Lời ({H.NAME[c['who']]}):** {c['line'][2]}", "",
                   "**Ảnh khung đầu**", "```", open(f"{OUT}/clip-{n:02d}-anh-khung-dau.txt", encoding="utf-8").read().strip(),
                   "```", "", "**Video (Muse, image to video)**", "```",
                   open(f"{OUT}/clip-{n:02d}-image-to-video.txt", encoding="utf-8").read().strip(), "```", ""]
        else:
            md += [f"## Clip {n} · text to video", "", f"**Lời ({H.NAME[c['who']]}):** {c['line'][2]}", "",
                   f"Dùng prompt đầy đủ trong `clip-{n:02d}-text-to-video.txt` (giống bản hoành tráng).", ""]
    md_path = os.path.join(HERE, NAME + ".md")
    open(md_path, "w", encoding="utf-8").write("\n".join(md) + "\n")
    import shutil
    shutil.copy(os.path.join(HERE, "..", "nhan-vat", "anh_tu_ref.jpg"), os.path.join(OUT, "anh_tu_ref.jpg"))
    z = os.path.join(OUT, "..", f"{NAME}-prompt-txt.zip")
    with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(os.listdir(OUT)):
            zf.write(os.path.join(OUT, f), f"{NAME}/{f}")
    sys.path.insert(0, os.path.join(HERE, "..", "tools"))
    import xuat_word
    print(xuat_word.convert(md_path))
    print(os.path.abspath(z), len(os.listdir(OUT)), "file")


if __name__ == "__main__":
    main()
