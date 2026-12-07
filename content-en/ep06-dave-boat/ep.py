import series_giza as S

EP = {
    "format": "pov",
    "no": 6,
    "slug": "ep06-dave-boat",
    "aspect": "9:16",
    "grade": "filmic",
    "title_vi": "Ngày 6: Dave lên thuyền chở đá Tura, gặp nhật ký Merer (khoảng 2560 TCN)",
    "title_en": "Day 6: Delivery guy on a boat full of rocks",
    "hook": "Day 6: Delivery guy on a boat full of rocks",
    "end_card": "Day 7: Dave delivers a cow. Follow Dave 👇",
    "style": S.style("a long wooden Nile cargo boat with a single tall rectangular sail, steering oars at the stern, "
                     "rowers on both sides, the deck loaded with a few large, very white fine limestone blocks; the "
                     "Nile is wide, brown-green, with papyrus thickets on the banks; a man in a plain linen kilt "
                     "sits at the stern writing on a papyrus roll with a reed brush, always seen from behind or far "
                     "away"),
    "cast": {"Nefer": S.NEFER},
    "scenes": {
        "B": {"on_screen": ["Dave", "Nefer"],
              "text": ("Cinematic medium shot at sunrise on the deck of a wooden cargo boat on the wide Nile: Dave "
                       "sits wedged between huge white limestone blocks, red hoodie and red backpack, gripping a rope, "
                       "looking into the lens; Nefer behind him pulling an oar with other rowers; the tall sail glowing "
                       "pink; mist over the water and papyrus on the far bank.")},
        "L": {"on_screen": ["Dave", "Nefer"],
              "text": ("Cinematic shot at mid-morning on the boat: in the foreground Dave and Nefer sit on a white "
                       "block; in the background at the stern, far away and seen from behind, a man in a linen kilt "
                       "sits cross-legged writing on a papyrus roll with a reed brush; bright sun, water glittering.")},
        "C": {"on_screen": ["Dave"],
              "text": ("Epic cinematic high aerial wide shot in afternoon light: the cargo boat with its tall sail "
                       "glides along a wide flooded canal toward the Giza plateau; ahead the unfinished Great Pyramid "
                       "towers over the floodwater and a busy harbour with many boats unloading white blocks; Dave "
                       "small on the bow, readable by his red hoodie; palm trees and flooded fields shining like "
                       "mirrors.")},
        "S": {"on_screen": ["Dave"],
              "text": ("Cinematic wide shot at sunset on the moored boat at the Giza harbour: Dave sits on the bow "
                       "with his legs dangling over the water, looking into the lens; behind and above him the "
                       "unfinished Great Pyramid glowing gold, reflected in the floodwater; a tall empty sky above for "
                       "the end title.")},
    },
    "clips": [
        {"scene": "B", "speaker": "Dave", "grade": "C", "joke": 47,
         "vo": "Day six. I'm on a boat full of rocks. On purpose. This is my job now.",
         "action": ("From the very first frame the boat rocks and Dave grabs the rope between two giant white "
                    "blocks; he steadies himself, looks at the blocks on either side, then turns to the camera."),
         "camera": ("Medium shot of Dave between the blocks, slow push in as he talks to the camera, eye level, "
                    "gentle rocking with the boat; pink sunrise backlight through the sail; mist on the water; 35mm."),
         "on_screen": ["Dave"],
         "shot_vi": "HOOK giây 0: thuyền chòng chành, Dave bám dây giữa hai khối đá trắng",
         "camera_vi": "Medium Shot · Push In · Eye Level · Backlight (cánh buồm) · Mist · 35mm"},
        {"scene": "B", "speaker": "Nefer", "grade": "A",
         "vo": "Fine white stone from Tura, across the river. It goes on the outside, so the pyramid shines.",
         "action": ("Nefer stops rowing for a moment, pats the smooth white block proudly, then points ahead "
                    "downriver; Dave runs his hand over the block, impressed by how smooth and white it is."),
         "camera": ("Over-the-shoulder from behind Dave toward Nefer at the oar, locked-off, eye level; sunrise "
                    "light; water glittering behind."),
         "shot_vi": "Qua vai Dave: Nefer vỗ khối đá Tura trắng mịn, chỉ về phía hạ lưu",
         "camera_vi": "Over-the-Shoulder · Locked-Off · Eye Level · Golden Hour"},
        {"scene": "L", "speaker": "Dave", "grade": "A", "joke": 48,
         "vo": "That guy writes down everything we do. Every trip. Every day. He's basically my delivery app.",
         "action": ("Dave leans toward the camera and tilts his head discreetly toward the distant man writing at "
                    "the stern, whispering, then glances back at him nervously."),
         "camera": ("Medium shot of Dave talking to the camera, locked-off, deep focus so the writing man at the "
                    "stern stays visible far behind; bright sun; 28mm."),
         "on_screen": ["Dave"],
         "shot_vi": "Dave thì thầm chỉ người ghi chép ở đuôi thuyền (nhìn từ sau, ở xa)",
         "camera_vi": "Medium Shot · Locked-Off · Deep Focus · Bright Sun · 28mm"},
        {"scene": "L", "speaker": "Nefer", "grade": "A",
         "vo": "That's Inspector Merer's logbook. One day, people will read it and know we were here.",
         "action": ("Nefer looks back at the writing man with quiet pride, then out over the river; Dave follows "
                    "his gaze, suddenly serious."),
         "camera": ("Two-shot of Dave and Nefer on the block, slow dolly in, eye level; the writing man soft in the "
                    "far background; bright sun; water glittering."),
         "shot_vi": "Nefer: đó là nhật ký của thanh tra Merer, mai sau người ta sẽ đọc",
         "camera_vi": "Two-Shot · Dolly In · Eye Level · Bright Sun"},
        {"scene": "C", "speaker": "Dave", "grade": "B", "joke": 49,
         "vo": "In flood season, the river comes almost to the pyramid. Free delivery, right to the door.",
         "action": ("Dave stands on the bow with one arm out like a ship's figurehead as the pyramid grows ahead, "
                    "then turns to the camera, delighted."),
         "camera": ("Aerial wide shot, slow fly-over from behind the boat toward the pyramid and the harbour, high "
                    "angle; warm afternoon light; flooded fields shining; atmospheric haze."),
         "shot_vi": "Flycam bay theo thuyền trên kênh lũ tiến về kim tự tháp và bến cảng",
         "camera_vi": "Aerial Shot · Fly-Over · High Angle · Warm Light · Atmospheric Haze · Scale"},
        {"scene": "S", "speaker": "Dave", "grade": "C", "joke": 50,
         "vo": "Day six review: great view, heavy cargo, and my boss logged my nap. Four stars.",
         "action": ("Dave stretches, glances back toward the stern with a guilty look, then turns to the camera and "
                    "holds up four fingers."),
         "camera": ("Wide shot of Dave on the bow talking to the camera, locked-off, the pyramid and its reflection "
                    "behind him in the upper frame, negative space of sky above for the end title; sunset light."),
         "shot_vi": "Hoàng hôn ở bến Giza, kim tự tháp in bóng nước, Dave chấm bốn sao",
         "camera_vi": "Wide Shot · Static Locked-Off · Golden Hour · Reflection · Negative Space (trên)"},
    ],
    "sources": [
        "**C (hư cấu)** · Dave, Nefer, mọi lời thoại. Merer là người thật nhưng không nói, chỉ thấy từ sau lưng, ở xa.",
        "**A** · Nhật ký của thanh tra Merer: giấy cói Wadi al-Jarf, Pierre Tallet tìm thấy năm 2013, khoảng năm "
        "thứ 26–27 triều Khufu. Ghi đội của Merer chở đá vôi từ mỏ Tura về Giza bằng thuyền. Là giấy cói có chữ cổ "
        "nhất từng tìm thấy.",
        "**A** · Đá vôi trắng mịn Tura (bờ đông sông Nile) dùng làm lớp ốp ngoài kim tự tháp.",
        "**A/B** · Đội của Merer khoảng 40 người (A theo bản dịch của Tallet; cách hiểu số người còn bàn).",
        "**B** · Có kênh và bến cảng gần Giza; mùa lũ nước lên gần cao nguyên. Vị trí chính xác của bến còn đang "
        "nghiên cứu.",
    ],
    "anachronisms": S.ANACHRONISMS + [
        "Thuyền gỗ một cột buồm chữ nhật, mái chèo lái ở đuôi; không buồm tam giác, không bánh lái kiểu châu Âu.",
        "Merer (người thật) không bao giờ quay mặt vào máy, không nói.",
        "Không chữ đọc được trên giấy cói khi quay cận; chỉ thấy nét mực mờ.",
        "Không dựng cảnh thuyền lật hay người rơi xuống nước.",
    ],
    "post": S.post(6, "the delivery guy is on a boat full of rocks.", "we know how pyramid stone travelled thanks to "
                   "the diary of an inspector named Merer — the oldest inscribed papyri ever found.", "⛵",
                   "Day 7: Dave delivers a cow."),
}
