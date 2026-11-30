#!/usr/bin/env python3
"""Bạch Đằng 1288 · dạng "Nếu như…" (what if): sự thật có nguồn → nhánh GIẢ TƯỞNG (nhãn suốt clip, màu lạnh) → quay về sử.
Chạy: python3 _neu_nhu.py [số tập ...] → .md + .plan.txt + Word + zip prompt txt cho từng tập.
"""
import sys

from _nt_engine import EPIC, FELLOW, build

MIT = FELLOW


def S(name, lock, img, amb):
    return dict(name=name, lock=lock, img=img + ", realistic, vertical 9:16.", amb=amb)


def C(scene, who, a, b, text, cam, **kw):
    return dict(scene=scene, who=who, line=(a, b, text), cam=cam, **kw)


GT = "GIẢ TƯỞNG"
EPS = {}

# ───────────── Nếu như 06 · Nhà Trần không bỏ trống Thăng Long ─────────────
EPS[6] = dict(
    so="06", tong="", loai="Nếu như", tag="#neunhu", tag_fb="#NeuNhu", gio="19h tối",
    base="bd1288-neu-nhu-06-khong-bo-thang-long", title="Nếu nhà Trần không bỏ trống Thăng Long?",
    era="1288 and 1258 for the real scenes; the imagined scenes are an alternate 1288",
    hook="Nếu năm 1288 / nhà Trần không bỏ thành / mà đánh trực diện?",
    end="Follow để xem / Nếu như tiếp theo →",
    dat_xem="dạng \"Nếu như\" · 9 clip · thật (màu ấm) → giả tưởng (clip 4–7, nhãn GIẢ TƯỞNG suốt clip, màu lạnh) → quay về sử.",
    scenes={
        "T": S("Phố Thăng Long bỏ trống (thật)",
               "SCENE T (keep IDENTICAL in every clip of this scene): a street of Thăng Long in early 1288, completely "
               "empty: wooden shop-houses with shutters closed, a dropped basket, dry leaves blowing, a stray chicken; warm "
               "afternoon light; Anh Tư stands alone in the middle of the street facing the camera like a host.",
               "Cinematic shot of an empty medieval Vietnamese street with closed wooden shop-houses, a dropped basket and "
               "dry leaves blowing in warm afternoon light, {FACE}, standing alone in the middle of the street facing the "
               "camera",
               "wind, leaves scraping, a lone chicken, distant silence"),
        "Q": S("Quân Nguyên vào kinh thành trống (thật)",
               "SCENE Q: the main gate and avenue of Thăng Long in early 1288: a long column of Yuan cavalry and foot "
               "soldiers in lamellar armor rides in through the open gate; the avenue, the houses and the granaries are "
               "all empty.",
               "Epic cinematic shot of a long column of cavalry and soldiers in lamellar armor riding through the open "
               "gate of an empty medieval Vietnamese capital, empty avenue, empty granaries with open doors",
               f"hooves on packed earth, armor clinking, then silence, {EPIC} low and uneasy"),
        "L": S("Bình Lệ Nguyên năm 1258 (thật, hồi tưởng)",
               "SCENE L (FLASHBACK, faded sepia-gold colours): the open plain of Bình Lệ Nguyên in early 1258, a wide flat "
               "field by a river; Mongol mounted archers in fur-trimmed armor sweep across it; Trần foot soldiers with "
               "shields and spears hold a line; far away, seen ONLY from behind, the young Trần king on horseback "
               "directs the battle.",
               "Epic cinematic sepia-gold flashback of a wide flat plain by a river, mounted archers in fur-trimmed armor "
               "sweeping across, foot soldiers with shields and spears holding a line, a young king on horseback far away "
               "seen only from behind",
               f"thundering hooves, arrows whistling, shouts, {EPIC} dark"),
        "G": S("Đồng trống trước Thăng Long (GIẢ TƯỞNG)",
               "SCENE G (IMAGINED alternate history, keep IDENTICAL in every clip of this scene): a wide flat rice-field "
               "plain outside the walls of Thăng Long in early 1288, cold blue-grey light and haze; long lines of Trần "
               "foot soldiers with rattan shields and spears stand in the open; across the field, a huge mass of Yuan "
               "cavalry in lamellar armor; Anh Tư stands in the front line beside Mít.",
               "Cinematic cold blue-grey hazy shot of a wide flat rice-field plain outside a medieval city wall, long lines "
               "of foot soldiers with rattan shields and spears in the open, a huge mass of cavalry in lamellar armor "
               "across the field, {FACE}, in the front line beside a thin young soldier",
               f"wind, horses snorting, a low drone of {EPIC} in a cold minor key"),
        "C": S("Bãi cọc không có giặc (GIẢ TƯỞNG)",
               "SCENE C (IMAGINED alternate history): the Bạch Đằng river at low tide in cold blue-grey light, the field of "
               "thick stake logs standing out of the mud, completely empty of ships; the squad leader and Anh Tư stand on "
               "the bank looking at it; a heron walks between the stakes.",
               "Cinematic cold blue-grey shot of a wide river at low tide between limestone karsts, a field of thick stake "
               "logs standing out of the mud with no ships at all, a heron between the stakes, a gruff squad leader, "
               "{FACE}, standing on the bank looking at it",
               "wind, a heron, lapping water, emptiness"),
        "E": S("Bạch Đằng lúc hoàng hôn (thật)",
               "SCENE E: sunset over the Bạch Đằng river, the sky burning orange behind the karsts, hundreds of stuck Yuan "
               "junks tilted among the stakes; warm real colours again; Anh Tư stands on the bank facing the camera.",
               "Epic wide shot at sunset over a wide river between limestone karsts, burning orange sky, hundreds of big "
               "wooden junks stuck and tilted among thick stake logs, {FACE}, standing on the bank facing the camera",
               f"calm water, gulls, the bamboo flute motif of {EPIC}, warm"),
    },
    clips=[
        C("T", "tu", 0.4, 9.2, "Hỏi thật các bác: / giặc sang mà / bỏ trống cả kinh đô, / có hèn không? / Thử chơi lại / kiểu khác xem.",
          "medium shot of Anh Tư alone in the empty street, speaking to the camera like a host, arms spread toward the empty houses, then raising one eyebrow; only Anh Tư speaks",
          label="Nếu như… · Thăng Long 1288", end="Anh Tư in the empty street, eyebrow raised"),
        C("Q", "narr", 0.8, 9.2, "Sự thật: / cả ba lần / quân Nguyên sang, / nhà Trần đều / bỏ trống Thăng Long, / mang hết lương thực đi.",
          "grand slow crane over the gate, see the spectacle below",
          spec="0-4s close on the empty granary doors swinging open in the wind, nothing inside; 4-10s the camera rises over the gate as the long Yuan column rides into the capital and spreads out along empty avenues, soldiers dismounting and looking into empty houses and empty rice jars",
          end="the Yuan column spread through the empty city"),
        C("L", "narr", 0.8, 9.2, "Năm 1258, / vua Trần từng / đánh thẳng / ở Bình Lệ Nguyên, / bị thua, / phải rút.",
          "faded flashback, see the spectacle below; the king is seen only from behind, far away", chuyen="fadewhite:0.4", combat=True,
          spec="the Mongol mounted archers circle and shoot from the saddle across the open plain; the Trần line holds, then bends; on a signal it pulls back in order toward the river and boats; nobody is shown hurt; the king far away turns his horse",
          end="the Trần line pulling back toward the river"),
        C("G", "tu", 0.4, 9.2, "Giờ thử giả tưởng: / năm 1288 / không bỏ thành, / dàn quân / đánh trực diện / ngoài đồng.",
          "medium shot of Anh Tư in the front line on the open plain, speaking to the camera, then looking nervously across the field at the cavalry; Mít beside him swallows; only Anh Tư speaks",
          nhan=GT, chuyen="fadewhite:0.4", end="Anh Tư looking across the field at the cavalry"),
        C("G", "narr", 0.8, 9.2, "Đồng bằng trống trải / là sở trường / của kỵ binh Nguyên. / Kinh thành còn lương, / giặc chiếm được / là có ăn.",
          "wide then low behind the shield line, see the spectacle below", nhan=GT, combat=True,
          spec="the Yuan cavalry starts to move, first a walk, then a gallop, a wall of horses filling the plain; the camera drops behind the Trần shield line as the ground shakes and dust rises; behind the city walls the granaries are full of rice sacks",
          end="the cavalry thundering toward the shield line, full granaries behind the wall"),
        C("G", "tu", 0.4, 9.2, "Giặc chiếm kinh thành / có gạo, có nhà. / Không đói / thì không vội rút… / không rút / thì bãi cọc bỏ không.",
          "medium shot of Anh Tư after the imagined battle, sitting on the ground in the cold haze with his dented rattan shield, thinking, speaking to Mít and the camera; only Anh Tư speaks",
          nhan=GT, end="Anh Tư sitting with his dented shield"),
        C("C", "cai", 0.4, 9.2, "Thằng Tư! / Cọc đóng xong rồi / mà giặc không đến. / Mày ra / đứng đo nước / cho cọc đỡ buồn.",
          "the squad leader on the bank looks at the empty stake field, sighs, then points at the river and gives the absurd order toward Anh Tư out of frame; Anh Tư is out of frame",
          nhan=GT, chuyen="fade:0.5", end="the squad leader pointing at the empty stake field"),
        C("E", "narr", 0.8, 9.2, "Nhưng sử chép: / bỏ trống kinh thành / để giặc đói, / đánh tiêu hao, / rồi chọn nơi đánh / là sông Bạch Đằng.",
          "back to warm real colours: a grand slow aerial over the stuck fleet at sunset, see the spectacle below", chuyen="fadeblack:0.5",
          spec="the camera rises over three kilometres of river glowing orange, hundreds of Yuan junks stuck and tilted among the stakes, thin smoke, small Trần boats moving between them",
          end="the stuck fleet at sunset"),
        C("E", "tu", 0.4, 9.2, "Bỏ thành / không phải là hèn. / Là chọn chỗ / mình mạnh nhất để đánh. / Các bác thấy / có đúng không?",
          "medium shot of Anh Tư on the bank at sunset, warm colours, speaking to the camera calmly with a faint smile, then pointing at the viewer; only Anh Tư speaks",
          end="Anh Tư pointing at the viewer, the stuck fleet behind"),
    ],
    mach=["**Dạng mới \"Nếu như…\" (what if):** 3 phần rõ ràng: **sự thật có nguồn** (clip 1–3, màu ấm) → **giả tưởng** (clip 4–7: nhãn \"GIẢ TƯỞNG\" nằm suốt clip, màu lạnh do công cụ dựng tự chỉnh, prompt cũng ghi màu lạnh) → **quay về sử** (clip 8–9) và hỏi người xem.",
          "**Lập luận giả tưởng chỉ dựa trên điều có thật:** năm 1258 đánh thẳng ở Bình Lệ Nguyên thì thua; kỵ binh Nguyên mạnh ở đồng trống; giặc phải rút vì đói. Đổi một quyết định (không bỏ thành) → giặc có lương → không vội rút → không đi qua Bạch Đằng.",
          "**Trò cười:** \"có hèn không? thử chơi lại kiểu khác xem\"; cai đội trong nhánh giả tưởng: \"cọc đóng xong rồi mà giặc không đến, mày ra đứng đo nước cho cọc đỡ buồn\".",
          "**Câu hỏi kéo bình luận:** \"Bỏ thành không phải là hèn, là chọn chỗ mình mạnh nhất để đánh. Các bác thấy có đúng không?\""],
    lich_su=["**Sử chép (A):** cả ba lần kháng chiến (1258, 1285, 1288) nhà Trần đều bỏ trống Thăng Long; năm 1288 quân Nguyên vào kinh thành trống, thiếu lương, bị đánh tiêu hao, phải rút và thua ở Bạch Đằng.",
             "**Sử chép (A/B):** năm 1258 vua Trần Thái Tông đánh thẳng với quân Mông Cổ ở Bình Lệ Nguyên, bất lợi, phải lui (*Toàn thư*; *Nguyên sử* cũng chép trận đầu).",
             "**GIẢ TƯỞNG (gắn nhãn suốt clip 4–7):** cảnh đánh trực diện năm 1288 ngoài đồng và bãi cọc không có giặc là tưởng tượng; không khẳng định kết quả, chỉ nêu lập luận.",
             "**Hư cấu:** Anh Tư, Mít, cai đội, lời thoại."],
    dang=dict(tieu_de="Nếu nhà Trần không bỏ trống Thăng Long?", icon="🤔", tag_tt="#neunhu #whatif",
              hook_alt=["Bỏ trống kinh đô / là hèn hay là khôn?", "Nếu năm 1288 / Thăng Long không bỏ trống…"],
              mo_ta="Cả ba lần quân Nguyên sang, nhà Trần đều bỏ trống Thăng Long. Hèn hay khôn? 🤔 Anh Tư thử giả tưởng: năm 1288 không bỏ thành, dàn quân đánh trực diện ngoài đồng… thì chuyện gì xảy ra? (Phần giả tưởng có nhãn rõ trên video.)",
              hoi="Theo bạn, bỏ trống kinh thành là hèn hay là khôn?",
              ghim="Bạn muốn xem \"Nếu như\" nào tiếp theo: nếu thủy triều rút muộn 3 tiếng, hay nếu Hốt Tất Liệt sống thêm 10 năm? 👇",
              tra_loi=["(Về sự thật) \"Cả ba lần 1258, 1285, 1288 nhà Trần đều bỏ trống Thăng Long, mang lương thực đi; năm 1288 quân Nguyên vào thành trống, đói, phải rút qua Bạch Đằng.\"",
                       "(Về Bình Lệ Nguyên) \"Năm 1258 vua Trần Thái Tông đánh thẳng ở Bình Lệ Nguyên, bất lợi phải lui; từ đó nhà Trần tránh đánh trực diện ở đồng trống.\"",
                       "(Về phần giả tưởng) \"Đoạn có nhãn GIẢ TƯỞNG là tưởng tượng để bàn luận, không phải sử chép.\""],
              nguon="Đại Việt sử ký toàn thư, Nguyên sử; phần có nhãn GIẢ TƯỞNG là tưởng tượng",
              the="nếu như, what if lịch sử, vườn không nhà trống, thăng long 1288, bình lệ nguyên 1258, giả tưởng lịch sử",
              fb="Cả ba lần giặc Nguyên sang, nhà Trần đều bỏ trống Thăng Long. Hèn hay khôn? 🤔\n\nTui thử giả tưởng: năm 1288 không bỏ thành, dàn quân đánh trực diện ngoài đồng… Kết quả là cọc đóng xong mà giặc không thèm đến, cai đội bắt tui ra đứng đo nước cho cọc đỡ buồn 😅 (phần giả tưởng có nhãn rõ trên video)"),
)


if __name__ == "__main__":
    for k in ([int(x) for x in sys.argv[1:]] or sorted(EPS)):
        build(EPS[k])
