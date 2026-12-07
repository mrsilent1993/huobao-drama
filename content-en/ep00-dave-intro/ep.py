EP = {
    "format": "pov",
    "no": 0,
    "slug": "ep00-dave-intro",
    "aspect": "9:16",
    "grade": "filmic",
    "title_vi": "Tập intro: Dave là ai, và vì sao bị xuyên không",
    "title_en": "How a delivery guy got lost in history",
    "hook": "He took ONE shortcut… to 2560 BC",
    "end_card": "Follow Dave through time 👇",
    "setting_rule": ("- Present-day American city at night for clips 1–5: ordinary streets, NO readable signs, NO logos, "
                     "NO brand names, NO license plates; Dave's phone screen only glows and shows no text or map; "
                     "clip 6 is ancient Egypt, where everyone except Dave wears period-correct clothing."),
    "style": ("Look: a quiet, slightly magical present-day city at night after rain, wet asphalt reflecting warm "
              "streetlights, an old stone clock tower with a large glowing clock face (hands only, no numerals, no "
              "letters) above narrow brick alleys, fog drifting at street level; realistic, cinematic, a touch of "
              "fairy-tale mystery, never horror; slight film grain."),
    "cast": {
        "Clockmaker": {
            "vi": "Bà thợ đồng hồ khoảng 75 tuổi, hư cấu, không tên. Tử tế, bí ẩn, như biết trước mọi chuyện. Là "
                  "người đặt đơn, mối dẫn chuyện cho các tập sau.",
            "look": ("an elderly woman around 75, silver hair in a loose bun, round brass-rimmed glasses, a dark green "
                     "knitted cardigan over a worn leather apron, ink-stained fingers; a kind, knowing smile; she "
                     "stands in the doorway of a tiny shop crowded with old ticking clocks, lit by one warm lamp."),
            "voice": ("Voice: Clockmaker = a soft, warm, slightly raspy elderly female voice, unhurried, General "
                      "American, a hint of private amusement; never spooky, never a whisper."),
        },
        "GPS": {
            "vi": "Giọng GPS trong điện thoại Dave. Không có mặt, chỉ có tiếng.",
            "look": "",
            "voice": ("Voice: GPS = the voice comes from Dave's phone, a calm, polite synthetic female navigation "
                      "voice, perfectly even and a little too cheerful; nobody's lips move, Dave keeps his mouth "
                      "closed and only reacts."),
        },
    },
    "scenes": {
        "N": {"on_screen": ["Dave"],
              "text": ("Cinematic medium shot at night after rain on a quiet city street: Dave stands beside an old "
                       "bicycle under a warm streetlight, red delivery backpack on, wet asphalt reflecting the light, "
                       "the old stone clock tower glowing in the background, looking into the lens.")},
        "K": {"on_screen": ["Dave", "Clockmaker"],
              "text": ("Cinematic shot at the doorway of a tiny old clock shop at night: dozens of antique clocks on "
                       "the walls inside, one warm lamp; the Clockmaker stands in the doorway holding a paper takeaway "
                       "bag out toward Dave, who stands on the wet step in his red hoodie and red backpack.")},
        "L": {"on_screen": ["Dave"],
              "text": ("Cinematic shot of a narrow brick alley behind the old clock tower at night: fog at ankle "
                       "height, one warm lamp over a side door, the glowing clock face high above; Dave walks into the "
                       "alley holding the paper bag and his phone, the phone screen glowing softly with no text.")},
        "D": {"on_screen": ["Dave"],
              "text": ("Cinematic shot at the far end of the foggy brick alley: the fog ahead glows with warm golden "
                       "daylight that should not be there, a faint warm wind lifting sand into the alley; Dave stands "
                       "small in the middle of the alley, a dark silhouette against the light.")},
        "E": {"on_screen": ["Dave"],
              "text": ("Cinematic wide shot at sunrise on a sandy rise at the edge of the Giza plateau: Dave stands in "
                       "the lower half of the frame holding the paper takeaway bag, looking into the lens; far behind "
                       "him the half-built Great Pyramid, a stepped core of pale limestone with a mudbrick ramp, tiny "
                       "workers in linen kilts, under a pink sky.")},
    },
    "clips": [
        {"scene": "E", "speaker": "Dave", "grade": "C", "joke": 30,
         "vo": "Ten minutes ago I was delivering a burrito in Ohio. Now I'm in ancient Egypt. Let me explain.",
         "action": ("From the very first frame Dave is already standing on the sand holding the paper bag, stunned; "
                    "he points back over his shoulder at the half-built pyramid without looking, then raises one "
                    "finger to the lens: let me explain."),
         "camera": ("Wide shot, slow dolly out from Dave as he talks to the camera, revealing the desert and the "
                    "half-built pyramid far behind; golden sunrise light; atmospheric haze."),
         "shot_vi": "HOOK giây 0: Dave đã đứng giữa sa mạc Giza, cầm túi đồ ăn, 'để tôi kể'",
         "camera_vi": "Wide Shot · Dolly Out · Golden Hour · Atmospheric Haze"},
        {"scene": "N", "speaker": "Dave", "grade": "C", "joke": 21,
         "vo": "Hi. I'm Dave. I deliver food. My rating is 4.1 stars, mostly because I get lost.",
         "action": ("Dave gives a small awkward wave to the camera, pats the red backpack, then shrugs, a little "
                    "embarrassed about the rating."),
         "camera": ("Medium close-up of Dave talking to the camera, slow push in; practical light from the warm "
                    "streetlight; mist at street level; shallow focus with the clock tower soft behind."),
         "shot_vi": "Dave đứng bên xe đạp dưới đèn đường sau mưa, tháp đồng hồ phía sau",
         "camera_vi": "Medium Close-Up · Push In · Practical Light (đèn đường) · Mist · Shallow Focus"},
        {"scene": "K", "speaker": "Clockmaker", "grade": "C", "plot": True,
         "vo": "You're late, Dave. Everyone is. Take the shortcut behind the clock tower. And whatever happens, keep walking.",
         "action": ("The Clockmaker hands Dave the paper bag, holds it a second longer than normal, looks at him over "
                    "her glasses with a knowing smile; behind her every clock seems to tick at once."),
         "camera": ("Over-the-shoulder from behind Dave toward the Clockmaker in the doorway, locked-off, eye level; "
                    "low-key firelight from the single warm lamp; frame within frame through the doorway."),
         "on_screen": ["Dave", "Clockmaker"],
         "shot_vi": "Qua vai Dave: bà thợ đồng hồ trao túi đồ ăn ở cửa tiệm đầy đồng hồ",
         "camera_vi": "Over-the-Shoulder · Locked-Off · Low-Key (một ngọn đèn) · Frame within Frame"},
        {"scene": "L", "speaker": "GPS", "grade": "C", "joke": 22,
         "vo": "Shortcut found. You'll save eleven minutes. And roughly four thousand five hundred years.",
         "action": ("Dave walks into the alley looking down at the glowing phone; on the last words he slows down and "
                    "stares at the phone; the clock high above ticks to the next minute."),
         "camera": ("Follow shot behind Dave into the alley at walking pace, then he stops; fog at ankle height; "
                    "practical light from the lamp over the side door; leading lines of the brick walls toward the "
                    "far end."),
         "shot_vi": "Theo sau Dave vào ngõ sương, GPS nói, Dave khựng lại",
         "camera_vi": "Follow Shot · Practical Light · Fog · Leading Lines"},
        {"scene": "L", "speaker": "Dave", "grade": "C", "joke": 23,
         "vo": "Did the GPS just say 'years'? No. I'm sure it's fine. It's always fine.",
         "action": ("Dave turns to the camera, lowers the phone, laughs nervously, glances back down the alley, then "
                    "nods to himself too many times."),
         "camera": ("Medium close-up of Dave talking to the camera, locked-off, eye level; practical light from the "
                    "lamp over the side door; fog drifting behind him."),
         "on_screen": ["Dave"],
         "shot_vi": "Cận trung Dave cười gượng, tự trấn an",
         "camera_vi": "Medium Close-Up · Locked-Off · Practical Light · Fog"},
        {"scene": "D", "speaker": "Dave", "grade": "C", "joke": 31,
         "vo": "Okay, the alley is getting sandier. That's normal. Ohio is very sandy. Right?",
         "action": ("The tower bell strikes; Dave walks slowly toward the camera holding the paper bag, glowing golden "
                    "fog filling the alley behind him and sand blowing past his sneakers; he looks down at the sand, "
                    "then up into the lens, forcing calm."),
         "camera": ("Medium shot, slow dolly back in front of Dave as he walks and talks to the camera, low angle; "
                    "backlit by the glowing fog; volumetric shafts of golden light; sand blowing toward the lens."),
         "shot_vi": "Dave đi về phía ống kính, sương vàng và cát tràn vào ngõ sau lưng, tự trấn an",
         "camera_vi": "Medium Shot · Dolly Back · Low Angle · Backlight · Volumetric Light · Dust and Sand"},
    ],
    "sources": [
        "**C (hư cấu toàn tập)** · Dave, bà thợ đồng hồ, GPS, chuyện xuyên không. Tập này không đưa kiến thức lịch "
        "sử, chỉ giới thiệu nhân vật và luật chơi của kênh.",
        "Mở bằng cảnh Dave đã ở sa mạc (cold open), rồi kể lại. Câu cuối \"Ohio is very sandy\" vòng về cảnh mở, người xem dễ xem lại. Nối thẳng vào tập 1 (`ep01-dave-giza`), khoảng 2560 TCN.",
        "Bà thợ đồng hồ là mối bí ẩn để dành: các tập sau có thể hé lộ dần bà là ai, vì sao chọn Dave.",
    ],
    "anachronisms": [
        "Không có biển hiệu, logo, tên hãng, biển số xe đọc được ở cảnh thành phố.",
        "Màn hình điện thoại chỉ phát sáng, không có chữ, không có bản đồ.",
        "Mặt đồng hồ trên tháp chỉ có kim, không có số.",
        "Giữ chất cổ tích nhẹ, không thành phim kinh dị (không giật mình, không bóng ma).",
    ],
    "post": """Meet Dave. Food delivery. 4.1 stars. Took one shortcut too many. 🕰️

Every order sends him to a different century — same hoodie, zero training.

Follow Dave through time 👇
AI-generated comedy series.
#POV #history #timetravel""",
}
