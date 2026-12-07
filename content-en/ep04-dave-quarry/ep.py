import series_giza as S

EP = {
    "format": "pov",
    "no": 4,
    "slug": "ep04-dave-quarry",
    "aspect": "9:16",
    "grade": "filmic",
    "title_vi": "Ngày 4: Dave làm thợ mỏ đá ở Giza (khoảng 2560 TCN)",
    "title_en": "Day 4: Delivery guy vs. a mountain",
    "hook": "Day 4: Delivery guy vs. a mountain",
    "end_card": "Day 5: Dave fixes the chisels. Follow Dave 👇",
    "style": S.style("copper chisels with wooden handles, heavy wooden mallets, round dark dolerite pounding stones, "
                     "wooden levers, wooden sledges, thick palm-fibre ropes; the quarry is a vast sunken pit of pale "
                     "yellow limestone with stepped, rectangular cut faces and narrow cut channels around half-freed "
                     "blocks"),
    "cast": {"Nefer": S.NEFER, "Foreman": S.FOREMAN},
    "scenes": {
        "Q": {"on_screen": ["Dave", "Foreman"],
              "text": ("Cinematic medium shot at sunrise at the bottom of the limestone quarry: Dave kneels in front "
                       "of a towering pale rock face, a tiny copper chisel in one hand and a wooden mallet in the "
                       "other, looking into the lens; the Foreman stands beside him with his measuring staff; low "
                       "golden light raking across the cut stone, long shadows.")},
        "G": {"on_screen": ["Dave", "Nefer"],
              "text": ("Cinematic close-up in hard midday light: on the rock face a very thin, short scratch next to "
                       "a deep, neat channel cut by the other workers; Dave holds up his worn-down copper chisel next "
                       "to his face, sweating, looking into the lens; Nefer sits beside him on the stone, mallet on "
                       "his knee; stone dust in the air.")},
        "P": {"on_screen": ["Dave"],
              "text": ("Epic cinematic high wide shot in hard afternoon sun of the vast quarry pit: hundreds of "
                       "workers in linen kilts on stepped cut faces, teams levering a huge block free, another team "
                       "hauling a block on a sledge up a ramp out of the pit; Dave small in the foreground on a ledge, "
                       "readable by his red hoodie and red backpack, looking into the lens; the unfinished Great "
                       "Pyramid rising just beyond the quarry edge; dust in the sunlight.")},
        "S": {"on_screen": ["Dave"],
              "text": ("Cinematic wide shot at sunset on the rim of the quarry: Dave sits on a cut block in the lower "
                       "third, covered in pale stone dust, the worn chisel in his hand, looking into the lens; behind "
                       "and above him the unfinished Great Pyramid glowing gold over the dark quarry pit; a tall "
                       "empty sky above for the end title.")},
    },
    "clips": [
        {"scene": "Q", "speaker": "Dave", "grade": "C", "joke": 40,
         "vo": "Day four. They gave me a copper chisel and pointed at a mountain. That's the whole job.",
         "action": ("From the very first frame Dave is already tapping the chisel against the giant rock face; a "
                    "tiny chip falls off; he looks at the chip, then up the whole rock face, then turns to the "
                    "camera, stunned."),
         "camera": ("Medium shot, slow tilt up from Dave to the towering rock face and back down as he talks to the "
                    "camera, low angle; golden sunrise side light; long shadows; 24mm."),
         "on_screen": ["Dave"],
         "shot_vi": "HOOK giây 0: Dave gõ đục vào vách đá khổng lồ, rơi ra một mẩu bé xíu",
         "camera_vi": "Medium Shot · Tilt Up · Low Angle · Side Light · 24mm"},
        {"scene": "Q", "speaker": "Foreman", "grade": "A",
         "vo": "Not the mountain. One block. Cut a channel on every side, then break it free.",
         "action": ("The Foreman draws the outline of one block on the rock face with the tip of his staff, then "
                    "taps the base of it; Dave follows the staff with his eyes, nodding too fast."),
         "camera": ("Over-the-shoulder from behind Dave toward the Foreman and the rock face, locked-off, eye level; "
                    "golden sunrise light; stone dust drifting."),
         "shot_vi": "Qua vai Dave: đốc công vẽ đường viền một khối đá bằng đầu gậy",
         "camera_vi": "Over-the-Shoulder · Locked-Off · Eye Level · Golden Hour"},
        {"scene": "G", "speaker": "Dave", "grade": "B", "joke": 41,
         "vo": "Three hours. I made a scratch. My chisel is shorter than when I started.",
         "action": ("Dave points from his tiny scratch to Nefer's deep channel, then holds the stubby worn chisel "
                    "up to the camera like evidence."),
         "camera": ("Close-up of Dave and the chisel, slow push in as he talks to the camera, eye level; hard midday "
                    "light; shallow focus on his face with the deep channel blurred behind; 85mm."),
         "on_screen": ["Dave"],
         "shot_vi": "Cận Dave giơ cái đục đã mòn, vết xước bé tí cạnh rãnh sâu của người khác",
         "camera_vi": "Close-Up · Push In · Eye Level · Hard Light · Shallow Focus · 85mm"},
        {"scene": "G", "speaker": "Nefer", "grade": "B",
         "vo": "Copper is soft, friend. The stone eats it. Tomorrow you'll meet the men who fix that.",
         "action": ("Nefer takes the worn chisel from Dave, looks at it, laughs warmly, and drops it into a basket "
                    "of other blunt chisels; Dave looks into the basket."),
         "camera": ("Two-shot of Dave and Nefer sitting side by side on the stone, locked-off, eye level; hard "
                    "midday light; dust in the air."),
         "shot_vi": "Nefer thả cái đục mòn vào giỏ đục cùn: mai cậu gặp người sửa",
         "camera_vi": "Two-Shot · Locked-Off · Eye Level · Hard Light"},
        {"scene": "P", "speaker": "Dave", "grade": "A", "joke": 42,
         "vo": "So the pyramid is basically this hole, upside down. My contribution: one scratch.",
         "action": ("Dave on the ledge looks from the huge quarry pit to the pyramid beyond it and back, making the "
                    "connection, then turns to the camera and holds up one finger."),
         "camera": ("Crane up and back from Dave on the ledge to a high wide view of the whole quarry pit with the "
                    "pyramid just beyond; hard afternoon sun; dust kicked up by the hauling teams."),
         "shot_vi": "Cẩu lên toàn cảnh mỏ đá khổng lồ, kim tự tháp ngay sát mép mỏ",
         "camera_vi": "Crane Up · High Angle (kết) · Hard Light · Dust · Scale"},
        {"scene": "S", "speaker": "Dave", "grade": "C", "joke": 19,
         "vo": "History class made this look easy. History class lied. Three stars, for honesty.",
         "action": ("Dave blows stone dust off the worn chisel, looks at the glowing pyramid, then turns to the "
                    "camera and holds up three fingers, serious."),
         "camera": ("Wide shot of Dave on the quarry rim talking to the camera, locked-off, the pyramid behind him in "
                    "the upper frame, negative space of sky above for the end title; sunset light."),
         "shot_vi": "Hoàng hôn bên mép mỏ, Dave phủ bụi đá, chấm ba sao",
         "camera_vi": "Wide Shot · Static Locked-Off · Golden Hour · Negative Space (trên)"},
    ],
    "sources": [
        "**C (hư cấu)** · Dave, Nefer, đốc công, mọi lời thoại.",
        "**A** · Đá lõi Đại Kim tự tháp phần lớn khai thác ngay trên cao nguyên Giza, ở mỏ phía nam kim tự tháp "
        "(Mark Lehner, Zahi Hawass). Câu \"the pyramid is this hole, upside down\" là cách nói đùa của ý này.",
        "**A** · Cách cắt: đục rãnh hẹp quanh khối đá rồi bẩy hoặc tách ở đáy; vết rãnh còn thấy ở các mỏ.",
        "**B** · Đục đồng mòn rất nhanh khi đục đá vôi, phải mài và đúc lại liên tục. Mức độ mòn cụ thể là ước tính.",
        "**A** · Đá cứng (granit) thì dùng đá đập dolerite, không dùng đục đồng; tập này chỉ nói đá vôi.",
    ],
    "anachronisms": S.ANACHRONISMS + [
        "Không có đục, xẻng hay cuốc bằng sắt; đục là đồng, màu đỏ cam.",
        "Không có cần cẩu, ròng rọc, xe đẩy.",
        "Không dựng cảnh tai nạn hay đá rơi trúng người.",
    ],
    "post": S.post(4, "the delivery guy vs. a mountain.", "most of the Great Pyramid's core stone was quarried right "
                   "next to it, on the Giza plateau.", "⛏️", "Day 5: Dave fixes the chisels."),
}
