import series_giza as S

EP = {
    "format": "pov",
    "no": 5,
    "slug": "ep05-dave-copper",
    "aspect": "9:16",
    "grade": "filmic",
    "title_vi": "Ngày 5: Dave làm thợ thổi lửa ở xưởng đồng (khoảng 2560 TCN)",
    "title_en": "Day 5: His job is to blow on fire",
    "hook": "Day 5: His job is to blow on fire",
    "end_card": "Day 6: Dave gets on a boat. Follow Dave 👇",
    "style": S.style("copper workshop: a low clay hearth with glowing charcoal, a small clay crucible of molten copper, "
                     "men kneeling in a circle around the hearth each blowing through a long reed blowpipe with a clay "
                     "tip, open clay moulds shaped like chisels, flat grinding stones for sharpening, baskets of "
                     "copper chisels; NO bellows, NO anvils, NO hammers of iron, NO sparks showers like a modern "
                     "forge"),
    "cast": {"Nefer": S.NEFER, "Foreman": S.FOREMAN},
    "scenes": {
        "H": {"on_screen": ["Dave", "Nefer"],
              "text": ("Cinematic medium shot at dawn in a dim mudbrick copper workshop: six men kneel in a circle "
                       "around a glowing charcoal hearth, each blowing through a long reed blowpipe; Dave is one of "
                       "them, cheeks puffed, red hoodie, eyes on the lens; Nefer kneels next to him; a small crucible "
                       "of glowing copper in the coals; orange firelight on every face, dark walls, smoke curling up.")},
        "W": {"on_screen": ["Dave", "Foreman"],
              "text": ("Cinematic shot in a sunny workshop courtyard: Dave sits at a flat grinding stone sharpening a "
                       "copper chisel, a big basket of blunt chisels on one side and a small basket of sharp ones on "
                       "the other; the Foreman stands over him holding up one chisel to the light; hard midday light.")},
        "D": {"on_screen": ["Dave"],
              "text": ("Epic cinematic wide shot at early morning at the edge of the quarry: a long line of workers in "
                       "linen kilts passing in front of Dave, who stands with a big basket of sharp copper chisels on "
                       "his hip handing one to each man; the quarry pit and the unfinished Great Pyramid behind them "
                       "in soft morning haze; low warm sun.")},
        "S": {"on_screen": ["Dave"],
              "text": ("Cinematic wide shot at sunset outside the workshop: Dave sits on a low mudbrick wall, soot on "
                       "his cheeks, a blowpipe across his knees, looking into the lens; behind him smoke rising from "
                       "the workshop roof and the unfinished Great Pyramid glowing gold; a tall empty sky above for "
                       "the end title.")},
    },
    "clips": [
        {"scene": "H", "speaker": "Dave", "grade": "A", "joke": 43,
         "vo": "Day five. My job is to blow on fire. Like a birthday candle. For eight hours.",
         "action": ("From the very first frame Dave is already blowing hard into the reed pipe, cheeks puffed, the "
                    "coals flaring orange; he takes the pipe out of his mouth, gasps, and turns to the camera."),
         "camera": ("Medium close-up of Dave in the circle of blowers, slow push in as he talks to the camera, eye "
                    "level; orange firelight from below; smoke; dark background; 50mm."),
         "on_screen": ["Dave"],
         "shot_vi": "HOOK giây 0: Dave phồng má thổi ống sậy vào lò than đỏ rực",
         "camera_vi": "Medium Close-Up · Push In · Eye Level · Firelight (từ dưới) · Smoke · 50mm"},
        {"scene": "H", "speaker": "Nefer", "grade": "A",
         "vo": "Six men, six blowpipes, one fire. Blow harder and the copper melts. Blow weaker and we wait.",
         "action": ("Nefer points around the circle with his blowpipe, then at the glowing crucible; all the men "
                    "blow together and the coals flare bright; Dave joins in late."),
         "camera": ("High angle looking down on the circle of six blowers around the hearth, slow rotating move "
                    "around the circle; orange firelight; smoke rising toward the lens."),
         "shot_vi": "Góc trên nhìn xuống vòng sáu người thổi lửa quanh lò",
         "camera_vi": "High Angle · Arc Shot (xoay quanh) · Firelight · Smoke · Pattern"},
        {"scene": "H", "speaker": "Dave", "grade": "C", "joke": 44,
         "vo": "I'm so dizzy. Back home, we have a machine for this. It's called a hair dryer.",
         "action": ("Dave sways a little, holds the blowpipe like a microphone, squints at the camera, then mimes "
                    "pointing a hair dryer at the coals."),
         "camera": ("Close-up of Dave talking to the camera, handheld, slightly tilted (Dutch angle) to show his "
                    "dizziness; orange firelight; smoke drifting across the frame; 85mm."),
         "on_screen": ["Dave"],
         "shot_vi": "Cận Dave chóng mặt, giả bộ cầm máy sấy tóc thổi vào lò",
         "camera_vi": "Close-Up · Handheld · Dutch Angle · Firelight · 85mm"},
        {"scene": "W", "speaker": "Foreman", "grade": "B",
         "vo": "The chisels come back dull every evening. Every morning they leave sharp. That is your work now.",
         "action": ("The Foreman holds a chisel up to the light, runs his thumb along the edge, nods, then points "
                    "from the huge basket of blunt chisels to the small basket of sharp ones; Dave looks at the huge "
                    "basket and slumps."),
         "camera": ("Over-the-shoulder from behind Dave at the grinding stone toward the Foreman, locked-off, low "
                    "angle; hard midday light; deep shadows."),
         "shot_vi": "Qua vai Dave: đốc công soi lưỡi đục, chỉ giỏ đục cùn khổng lồ",
         "camera_vi": "Over-the-Shoulder · Locked-Off · Low Angle · Hard Light"},
        {"scene": "D", "speaker": "Dave", "grade": "A", "joke": 45,
         "vo": "This copper comes from mines across the desert. Lose one chisel and I deliver myself to Sinai.",
         "action": ("Dave hands a sharp chisel to each passing worker like handing out orders, counting under his "
                    "breath, then turns to the camera and clutches the basket protectively."),
         "camera": ("Wide shot, slow tracking shot along the line of workers toward Dave as he talks to the camera, "
                    "eye level; quarry and pyramid in morning haze behind; low warm sun; 35mm."),
         "shot_vi": "Dave phát đục cho hàng dài thợ như phát đơn, mỏ đá và kim tự tháp phía sau",
         "camera_vi": "Wide Shot · Tracking Shot · Eye Level · Morning Haze · 35mm"},
        {"scene": "S", "speaker": "Dave", "grade": "C", "joke": 46,
         "vo": "Day five review: I can't feel my cheeks. But every chisel is sharp. Four stars.",
         "action": ("Dave rubs his sore cheeks with both hands, looks at the glowing pyramid, then turns to the "
                    "camera and holds up four fingers, proud."),
         "camera": ("Wide shot of Dave on the wall talking to the camera, locked-off, the pyramid behind him in the "
                    "upper frame, negative space of sky above for the end title; sunset light."),
         "shot_vi": "Hoàng hôn ngoài xưởng, Dave xoa hai má, chấm bốn sao",
         "camera_vi": "Wide Shot · Static Locked-Off · Golden Hour · Negative Space (trên)"},
    ],
    "sources": [
        "**C (hư cấu)** · Dave, Nefer, đốc công, mọi lời thoại. \"Eight hours\" là câu đùa, không phải số liệu.",
        "**A** · Thời Cổ vương quốc nấu đồng bằng ống thổi (ống sậy đầu gốm), nhiều người thổi quanh một lò; thấy "
        "trong tranh khắc ở các mộ thời này. Ống bễ chỉ xuất hiện muộn hơn nhiều, thời Tân vương quốc.",
        "**A** · Đồng thời này lấy từ các mỏ ở Sinai và sa mạc phía đông; ở Wadi Maghara (Sinai) có khắc tên Khufu.",
        "**B** · Đục đồng mòn nhanh, phải mài và đúc lại liên tục; xưởng đồng phục vụ công trường là dựng lại hợp lý, "
        "vị trí xưởng cụ thể ở Giza chưa chắc.",
    ],
    "anachronisms": S.ANACHRONISMS + [
        "Không có ống bễ (bễ da, bễ đạp): thời này chỉ có ống thổi bằng sậy.",
        "Không đe sắt, không búa sắt, không mưa tia lửa kiểu lò rèn hiện đại.",
        "Không dựng cảnh bỏng hay tai nạn với kim loại nóng.",
    ],
    "post": S.post(5, "his job is to blow on fire.", "Old Kingdom metalworkers melted copper with mouth-blown "
                   "blowpipes. Bellows came about a thousand years later.", "🔥", "Day 6: Dave gets on a boat."),
}
