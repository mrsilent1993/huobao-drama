"""Ngoại truyện có link: Đi mua nồi mới (nối tập nhỏ 19 Lam Sơn). 4 clip x 10 giây + 5 giây anh tự quay. Chạy trong content/."""
import importlib.util
def nap(t):
    s=importlib.util.spec_from_file_location('m',f'tools/mau-prompt/{t}.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
c=nap('cap-1-3');CHINH=nap('nho-13-15').CHINH
CHO="PLACE: a small village market in the Red River delta, sunny winter morning before the New Year. THE POT STALL: about twenty round black iron cooking pots of different sizes stand on straw mats on the ground. Other market people are only soft blurred shapes far behind."
BA="THE SELLER: a Vietnamese woman around 55, brown headscarf, brown tunic, only the back of her head and one shoulder at the LEFT edge of the picture, out of focus."
NOI="THE NEW POT: one clean round black iron cooking pot with a matching lid, as wide as his chest; the same pot in every shot."
C=[
("Chợ quê cuối năm, hơn hai chục cái nồi đen trên chiếu; Anh Tư ngồi xổm, nhìn từng cái rất nghiêm túc","",CHINH+" "+CHO,
 "One continuous shot: starts low, gliding slowly along the row of black pots shining in the sun, and stops on Anh Tư, medium, front view: he squats behind the pots, hands on his knees, and looks at them one after another as seriously as a general choosing soldiers; he bends forward until his nose almost touches one pot.",
 "warm winter sun, black iron, pale straw",0.6,8.2,"Cái nồi cũ em cho người ta rồi. Hôm nay em ra chợ, tìm cho được cái ưng ý.","a country market far away, a rooster, straw under bare feet."),
("Anh Tư gõ từng cái nồi, ghé tai nghe; tới một cái, anh giật mình ngồi thẳng dậy như nghe lệnh","",CHINH+" "+CHO,
 "One continuous shot, medium close, front view, camera still: Anh Tư knocks on one pot with one finger, puts his ear to it, listens with closed eyes, shakes his head; knocks on a second pot, listens, tilts his head, not sure; knocks on a third, the biggest one: at the deep sound he jumps, sits up completely straight with his hands on his thighs like a soldier in front of his sergeant; then he slowly pushes that pot away with one finger.",
 "warm winter sun, black iron, brown cloth",0.6,8.8,"Em gõ từng cái, ghé tai nghe. Cái này kêu đục. Cái này kêu to quá, y như cai đội mắng em.","one clear small ring of iron, a second duller knock, then one very deep loud boom of iron, a short silence."),
("Anh Tư đeo nồi lên lưng, chạy lom khom mấy bước rồi nằm rạp xuống giữa chợ; bà bán nồi đứng nhìn","",CHINH+" "+NOI+" "+CHO+" "+BA,
 "One continuous shot, medium wide, camera still, side of the stall: Anh Tư has the new pot tied on his back with a rope; he runs four quick low steps across the open ground with bent knees, drops flat on his stomach behind an empty bamboo basket, and lies there without moving, only the round black pot sticking up behind the basket like a turtle shell; slowly he raises his head over the basket and sees that the seller is looking at him; he stays exactly like that.",
 "warm winter sun, black iron, pale dust",0.6,9.2,"Em đeo thử lên lưng, chạy mấy bước, rồi nằm rạp xuống. Bà bán nồi hỏi: chú mua nồi hay đi đánh giặc?","quick bare feet, an iron lid rattling, a soft drop into dust, then complete silence, one hen."),
("Bếp nhà, mẹ đặt nồi lên bếp, mở vung, hơi cơm trắng bay lên; Anh Tư ngồi nhìn cái nồi nằm yên","",CHINH+" "+NOI+" "+c.ME+" PLACE: the kitchen of a poor thatched farmhouse, early evening, a small wood fire under the pot on three stones, warm light bright enough to see both faces.",
 "One continuous shot, very slow push-in: the new pot stands on the fire; the mother lifts the lid, a white cloud of steam rises and the rice shines; she puts the lid back and looks at her son for a moment with a small smile. Anh Tư sits on the earth floor beside the fire, his arms around his knees, and only looks at the pot; he reaches back with one hand and touches his own back, where nothing hangs any more; his shoulders slowly relax.",
 "orange firelight, white steam, black iron",0.7,9.2,"Mười năm em đeo cái nồi trên lưng, chạy khắp nơi. Hôm nay nó mới được nằm yên trên bếp nhà mình.","a small fire, rice bubbling softly, an iron lid, crickets beginning outside."),
]
P=[c.clip(i,noi,ai,h,mau,'tu',b,e,l,nen).replace(f"Cảnh {i}:",f"Ngoại truyện Đi mua nồi mới, cảnh {i}:",1) for i,(_,noi,ai,h,mau,b,e,l,nen) in enumerate(C,1)]
open("ngoai-truyen-co-link/Di-mua-noi-moi-40-giay.txt","w").write("\n".join(P)+"\n")
CAP="""Mười năm đeo cái nồi trên lưng, hôm nay em đi mua cái mới 🍲

Hết giặc, em về nhà, mới nhớ ra cái nồi cũ cho người ta mất rồi. Em ra chợ gõ từng cái, ghé tai nghe như thầy bói. Cái kêu đục, cái kêu to y như cai đội mắng. Ưng được một cái, em đeo thử lên lưng, chạy mấy bước rồi nằm rạp xuống. Cả chợ quay lại nhìn.

Quen tay quen chân mất rồi, biết làm sao.

Nhà bạn cái nồi nào dùng lâu nhất? 👇"""
AI="Tiếp thị liên kết · Video AI tái hiện, nhân vật và câu chuyện hư cấu."
B="```"
md=f"""# Ngoại truyện có link · Đi mua nồi mới

**01/01/2027. Chưa kiểm chứng bằng clip thật.** Đăng 12h thứ Tư 20/1/2027, ngay sau tập cuối Lam Sơn. 4 clip × 10 giây, thêm 5 giây anh tự quay, tổng 45 giây.

**Nối với Lam Sơn:** tập nhỏ 19, Anh Tư cho người lính Minh cái nồi. Người chưa xem Lam Sơn vẫn hiểu, vì câu đầu đã nói rõ.

**Chữ mở đầu:** `Đi mua cái nồi / mà như đi đánh giặc`

| Clip | Hình | Lời Anh Tư |
|---|---|---|
"""+"\n".join(f"| {i} | {x[0]} | {x[7]} |" for i,x in enumerate(C,1))+f"""
| 5 giây cuối | **Anh tự quay:** tay anh gõ một cái vào cái nồi thật của nhà, mở vung, hơi cơm hoặc hơi canh bay lên | Anh nói: "Nồi nhà mình thì kêu thế này." |

## Món gắn link

- **Nồi gang** hoặc **nồi đất**, loại anh đang dùng ở nhà. Chưa dùng thì chưa gắn.
- **Từ tìm trên Shopee:** `nồi gang`, `nồi gang nấu cơm`, `nồi đất kho cá`.
- Nồi đen trong phim là nồi sắt thời xưa. Đoạn anh quay là món hàng thật, không nói hai cái là một.

## Bài đăng

**TikTok và Facebook**

{B}
{CAP}

{AI}
#povlichsu #anhtu #haihuoc #tet2027 #xuhuong
{B}

**YouTube, tiêu đề**

{B}
Đi mua cái nồi mà như đi đánh giặc #Shorts
{B}

**YouTube, mô tả**

{B}
{CAP}

Ngoại truyện sau loạt Khởi nghĩa Lam Sơn.
{AI}

#lichsuvietnam #anhtu #haihuoc
{B}

**YouTube, thẻ**

{B}
Anh Tư, hài lịch sử, chợ Tết xưa, nồi gang, POV lịch sử, Đại Việt, Lam Sơn
{B}

**Bình luận ghim, Facebook**

{B}
Nồi nhà mình đang dùng đây cả nhà 👇
[dán link của anh]
Link tiếp thị liên kết: bạn mua thì mình được một ít hoa hồng, giá của bạn không đổi.
{B}

**Bình luận ghim, TikTok và YouTube**

{B}
Nồi nhà mình đang dùng, mình để link ở trang cá nhân nhé. (Link tiếp thị liên kết)
Theo bạn, Anh Tư nên chọn cái kêu trong hay cái kêu to?
{B}

## Soát clip trước khi dựng

- Giây 1, 5, 9: mặt Anh Tư đúng (sẹo ngang lông mày trái, ria mỏng), tay đủ ngón, nồi tròn không méo.
- Clip 2: gõ đúng ba cái, tới cái thứ ba thì giật mình ngồi thẳng.
- Clip 3: cái nồi nhô lên như mai rùa; Anh Tư không cười, càng nghiêm càng buồn cười.
- Clip 3 và 4: cùng một cái nồi.

"""+"\n".join(f"## Prompt clip {i}\n\n{B}\n{p}\n{B}\n" for i,p in enumerate(P,1))
open("ngoai-truyen-co-link/DI-MUA-NOI-MOI.md","w").write(md)
for x,p in zip(C,P): print(len(p),round(len(x[7].split())/(x[6]-x[5]),2))
