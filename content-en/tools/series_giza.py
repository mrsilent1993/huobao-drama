"""Shared pieces for the Pyramid series (Giza, c. 2560 BC): style, recurring cast.

Episode files import from here so Nefer and the Foreman look and sound the same every day.
"""

STYLE_BASE = ("Period look for everyone except Dave (Egypt, Fourth Dynasty, reign of Khufu, c. 2560 BC): workers are "
              "Egyptian men with short cropped black hair or shaved heads, bare chests, plain off-white linen kilts, "
              "barefoot; overseers wear longer pleated linen kilts; {props}; the Great Pyramid is unfinished, a "
              "stepped core of pale limestone with a mudbrick construction ramp, its top missing; NO camels, NO "
              "horses, NO wheels, NO iron, NO turbans, NO Arab or Roman clothing; realistic, cinematic, slight film "
              "grain.")


def style(props):
    return STYLE_BASE.format(props=props)


NEFER = {
    "vi": "Nefer, thợ trẻ khoảng 25 tuổi, hư cấu, bạn thân của Dave trong cả chuỗi.",
    "look": ("a friendly Egyptian worker around 25, short cropped black hair, lean and muscular, bare chest, "
             "plain off-white linen kilt, barefoot, a warm easy smile, proud of his crew."),
    "voice": ("Voice: Nefer = a warm, bright male voice around 25, relaxed and proud, a light unplaceable "
              "accent; friendly, never mocking."),
}

FOREMAN = {
    "vi": "Đốc công Ai Cập khoảng 45 tuổi, hư cấu, không tên. Mỗi sáng giao việc mới cho Dave, tỉnh bơ.",
    "look": ("an Egyptian overseer around 45, shaved head, clean-shaven, broad shoulders, a longer pleated "
             "off-white linen kilt and a plain linen shawl, holding a wooden measuring staff; stern but kind eyes, "
             "amused by Dave, never cruel, never raises the staff at anyone."),
    "voice": ("Voice: Foreman = a deep, gravelly male voice around 45, firm and amused, slow, a light "
              "unplaceable accent; never shouting, never cruel."),
}

ANACHRONISMS = [
    "Chỉ Dave được mặc đồ hiện đại. Người khác có giày, áo thun, kính, đồng hồ là bỏ clip.",
    "Lạc đà, ngựa, bánh xe, sắt, khăn xếp: thời này chưa có.",
    "Kim tự tháp phải đang xây dở (lõi bậc thang, có dốc), không được nhẵn và có đỉnh.",
    "Hoodie và ba lô của Dave không được có logo hay chữ.",
]


def post(day, line, fact, emoji, next_day):
    return (f"Day {day} of building the Great Pyramid: {line} {emoji}\n\n"
            f"Fun fact: {fact}\n\n"
            f"{next_day} Follow Dave 👇\n"
            "AI-generated historical comedy. Sources in replies.\n"
            "#history #ancientegypt #POV")
