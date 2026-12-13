#!/usr/bin/env python3
"""Tạo ảnh mẫu cho nhiều phong cách cùng một cảnh, rồi ghép thành một tấm bảng so sánh.

Cách dùng:
    python3 mau_style.py                 # tạo đủ, bỏ qua ảnh đã có
    python3 mau_style.py 02 07           # chỉ tạo các mã này

Ảnh ra ở content/phong-cach-la/mau-style-dai-bang/, bảng so sánh là _bang-so-sanh.jpg.
Cần khóa Gemini API có hạn mức tạo ảnh (gói miễn phí không có): khóa đọc từ biến
môi trường GEMINI_API_KEY; trong phiên cloud, proxy tự gắn khóa nên để trống cũng được.
Danh sách phong cách giữ đúng như trong ../phong-cach-la/style-trailer-dai-bang.md.
"""
import base64, json, os, sys, time, urllib.request, urllib.error
import concurrent.futures as cf

THU_MUC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "phong-cach-la", "mau-style-dai-bang")
MODEL = "gemini-3.1-flash-image"

CANH = ("Subject: a lone 13th-century Mongol general seen from behind, face not visible, standing on a jagged mountain "
        "summit above a sea of clouds at dawn, fur-trimmed round iron helmet, lamellar leather armour over a deep-blue robe, "
        "fur cloak blowing, a huge golden eagle perched on his raised leather-gloved forearm, wings half open, looking south "
        "over endless ridges. Vertical 9:16 composition. No flags, no other soldiers, no text, no watermark.")

STYLE = {
    "01": ("son-dau-su-thi", "Sơn dầu sử thi",
           "Epic classical oil painting, thick visible brushstrokes, dramatic chiaroscuro, romantic 19th-century history painting, warm golden dawn light."),
    "02": ("son-mai-viet", "Sơn mài Việt",
           "Vietnamese lacquer painting: deep glossy black background, gold and silver leaf, cinnabar red, crushed eggshell inlay for the clouds, polished lacquer sheen, flat layered shapes."),
    "03": ("bong-den-nguoc-sang", "Bóng đen ngược sáng",
           "Pure silhouette art: every figure in solid black silhouette against a huge glowing orange-red sunrise, layered misty mountain ridges in graded tones, minimal, cinematic."),
    "04": ("concept-art-dien-anh", "Concept art điện ảnh",
           "Cinematic digital matte painting, film pre-production concept art, painterly but realistic, volumetric god rays, epic scale."),
    "05": ("den-trang-diem-do", "Đen trắng điểm đỏ",
           "Black-and-white cinematic film still, high contrast, heavy grain; only the sun disc and the helmet plume in deep red, everything else monochrome."),
    "06": ("khac-go", "Khắc gỗ",
           "Bold woodcut print: hand-carved black lines on rough handmade paper, limited palette of black, indigo and red, visible wood grain texture."),
    "07": ("phac-thao-than", "Phác thảo than chì",
           "Rough charcoal and graphite sketch on toned paper, energetic strokes, smudges, white chalk highlights, unfinished edges."),
    "08": ("mau-nuoc", "Màu nước",
           "Loose watercolour painting on textured paper, soft bleeding washes of indigo and ochre, white paper showing through, delicate ink accents."),
    "09": ("cat-giay-xep-lop", "Cắt giấy xếp lớp",
           "Layered cut-paper diorama: many layers of coloured paper cut into mountains, clouds and figures, soft shadows between layers, lit from behind."),
    "10": ("dat-set", "Đất sét",
           "Handmade clay stop-motion miniature set, visible fingerprints in the clay, cotton-wool clouds, warm tabletop lighting, shallow depth of field."),
    "11": ("tranh-lua", "Tranh lụa",
           "Vietnamese silk painting: soft muted colours on visible silk weave, gentle gradients, misty, elegant thin lines."),
}


def tao(ma):
    ten, _, mota = STYLE[ma]
    ra = os.path.join(THU_MUC, f"{ma}-{ten}.png")
    if os.path.exists(ra):
        return ma, "đã có"
    than = {"contents": [{"parts": [{"text": mota + " " + CANH}]}],
            "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": "9:16"}}}
    rq = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent",
        data=json.dumps(than).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": os.environ.get("GEMINI_API_KEY", "dummy")})
    for lan in range(3):
        try:
            d = json.load(urllib.request.urlopen(rq, timeout=180))
            for p in d["candidates"][0]["content"]["parts"]:
                if "inlineData" in p:
                    with open(ra, "wb") as f:
                        f.write(base64.b64decode(p["inlineData"]["data"]))
                    return ma, "ok"
            return ma, "không có ảnh trả về"
        except urllib.error.HTTPError as e:
            loi = e.read().decode(errors="ignore")
            if e.code == 429 and "limit: 0" in loi:
                return ma, "hết hạn mức (gói miễn phí không có hạn mức tạo ảnh)"
            time.sleep(10 * (lan + 1))
        except Exception as e:  # mạng chập chờn
            loi = str(e)
            time.sleep(10 * (lan + 1))
    return ma, "lỗi: " + loi[:150]


def ghep_bang():
    from PIL import Image, ImageDraw, ImageFont
    anh = [(ma, os.path.join(THU_MUC, f"{ma}-{STYLE[ma][0]}.png")) for ma in STYLE]
    anh = [(ma, p) for ma, p in anh if os.path.exists(p)]
    if not anh:
        return None
    W, H, CHU, COT = 360, 640, 56, 4
    hang = (len(anh) + COT - 1) // COT
    bang = Image.new("RGB", (COT * W, hang * (H + CHU)), "white")
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 26)
    ve = ImageDraw.Draw(bang)
    for i, (ma, p) in enumerate(anh):
        x, y = (i % COT) * W, (i // COT) * (H + CHU)
        bang.paste(Image.open(p).convert("RGB").resize((W, H)), (x, y))
        ve.text((x + 12, y + H + 12), f"{ma} · {STYLE[ma][1]}", fill="black", font=font)
    ra = os.path.join(THU_MUC, "_bang-so-sanh.jpg")
    bang.save(ra, quality=88)
    return ra


if __name__ == "__main__":
    os.makedirs(THU_MUC, exist_ok=True)
    chon = sys.argv[1:] or list(STYLE)
    with cf.ThreadPoolExecutor(3) as ex:
        for ma, kq in ex.map(tao, chon):
            print(ma, STYLE[ma][1], "→", kq)
    print("Bảng so sánh:", ghep_bang())
