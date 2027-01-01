"""Ngoại truyện có link: Bánh chưng buộc kiểu lính. Chạy trong content/: python3 tools/mau-prompt/ntl-banh-chung.py"""
import sys;sys.path.insert(0,"tools/mau-prompt")
from ntl_bai import c,CHINH,xuat
SAN="PLACE: the swept earth yard of a poor thatched farmhouse in the Red River delta, a sunny winter day before the New Year; a big straw mat with a pile of wide dark-green leaves, a basket of white sticky rice, a bundle of thin pale bamboo strips."
BV="SQUARE CAKES: flat square parcels wrapped in dark-green leaves, tied with two or three thin bamboo strips."
BT="HIS CAKES: parcels wrapped in the same dark-green leaves, but round like a ball."
ME=c.ME
xuat(dict(ten="Bánh chưng buộc kiểu lính",ban="01/01/2027",txt="Banh-chung-buoc-kieu-linh-40-giay",md="BANH-CHUNG-BUOC-KIEU-LINH",
dang="Đăng 12h thứ Bảy 23/1/2027, hai tuần trước Tết để người mua kịp nhận hàng.",
hook="Buộc cái bánh chưng / voi kéo không bung",
clip=[
("Trên chiếu, một hàng bánh vuông của mẹ, bên cạnh một hàng bánh của Anh Tư tròn như quả bóng; anh đặt thêm một cái, nó lăn đi","",CHINH+" "+ME+" "+SAN+" "+BV+" "+BT,
 "One continuous shot, medium, front view, camera still: Anh Tư and his mother sit on the mat side by side. In front of her stand four perfectly square green cakes in a row; in front of him four round green balls in a row. With both hands he presses his fifth parcel, turns it and presses again, exactly as one presses a ball of rice, puts it carefully at the end of his row and lets go: it rolls slowly away across the mat. He watches it roll. The mother looks at his row, then at him, without a word.",
 "warm winter sun, dark green leaves, white rice",0.6,8.6,"Mẹ bảo em gói bánh chưng. Mười năm em chỉ quen nắm cơm, nên cái nào gói cũng tròn.","leaves rustling, rice grains, a hen, one soft roll across straw."),
("Anh Tư đạp chân vào ghế gỗ lấy đà, hai tay siết lạt như buộc cọc; lùi lại nhìn: cái bánh quấn kín lạt, chẳng còn thấy lá","",CHINH+" "+SAN+" ONE GREEN CAKE as big as two fists.",
 "Two shots, one hard cut at 5.5s. SHOT 1, 0-5.5s, medium, front view: Anh Tư ties a green leaf parcel with all his strength: the parcel lies on a low clean wooden block on the mat; he braces one foot against the leg of a heavy wooden bench beside it, far from the food, leans back and pulls a bamboo strip tight with both hands, makes a knot, then another and another, serious as a soldier tying stakes. His feet never touch the parcel. SHOT 2, 5.5-10s, close-up, then up to his face: the parcel sits on the mat, wrapped round and round in so many bamboo strips that almost no green can be seen; he lifts it by one strip, shakes it hard: nothing moves; he nods with deep satisfaction.",
 "warm sun, pale bamboo strips, dark green",0.6,9.2,"Mẹ dặn buộc cho chắc. Em buộc kiểu lính, như buộc cọc giữa sông. Voi kéo cũng không bung.","bamboo strips creaking and tightening, a short effort breath, three firm knocks on a leaf parcel."),
("Sáng mùng một, Anh Tư và bác hàng xóm mỗi người nắm một đầu lạt, ngả người kéo như kéo co; cái bánh ở giữa không nhúc nhích","",CHINH+" THE NEIGHBOUR: a Vietnamese man around 60, grey topknot, clean brown tunic, seen only from behind at the LEFT edge, out of focus. "+ME+" PLACE: inside the same farmhouse on New Year morning, a low wooden table with bowls, a branch of pink peach blossom in a clay jar, daylight from the open door. ONE COOKED CAKE: a round dark olive-green leaf parcel wrapped in very many bamboo strips.",
 "One continuous shot, medium wide, camera still, side view: Anh Tư on the right and the neighbour on the left each hold one end of a bamboo strip tied to the round cake between them; both lean back with their whole weight like in a tug of war, feet sliding a little on the earth floor; the cake hangs in the air between them, trembles and does not open. Behind the table the mother sits with three empty bowls in front of her and calmly waits, her chin on her hand. The two men stop, breathe, look at the cake, and start pulling again.",
 "soft daylight, pink blossom, olive green",0.6,9.2,"Tới lúc ăn, cả nhà gỡ từ sáng tới trưa. Bác hàng xóm sang chúc Tết, cũng phải xắn tay vào gỡ.","bamboo strips creaking, bare feet sliding on earth, heavy breath, a rooster; no voices."),
("Bánh bóc ra tròn vo, xanh mướt; mẹ ăn một miếng, gật đầu; Anh Tư nhìn mẹ, ngồi yên","",CHINH+" "+ME+" PLACE: the same low wooden table on New Year day, warm light from the open door, pink peach blossom. THE CAKE: unwrapped on its open leaves, a round shining light-green sticky rice cake, one piece cut out, yellow bean filling inside.",
 "One continuous shot, slow push-in, medium close: the round green cake steams a little on its leaves between them. The mother takes a small piece with chopsticks, eats slowly, looks at the crooked round cake, then at her son; her tired face opens into a small warm smile and she puts a big piece into his bowl. Anh Tư looks at the piece in his bowl, then at her, and does not move for a moment; then he lowers his head and eats.",
 "warm daylight, light green, pink blossom",0.6,9.3,"Bóc ra, nó tròn như cái nồi. Mẹ ăn một miếng, bảo: méo cũng được, có người về gói là được.","chopsticks on a bowl, wind in the peach branch, a quiet house."),
],
quay=("tay anh nhấc cái khuôn lên, hiện ra cái bánh vuông vức; hoặc đổ gạo nếp vào khuôn","Có khuôn rồi, khỏi lo tròn."),
mon=["**Khuôn gói bánh chưng** là món chính, vì nó giải đúng chuyện cười \"gói cái nào cũng tròn\".","Có thể kèm: **gạo nếp cái hoa vàng**, **lạt giang**, **lá dong**. Lá tươi dễ héo khi giao, nên em khuyên chỉ gắn khuôn và gạo.","Anh phải đã dùng thật món nào thì mới gắn món đó.","**Từ tìm trên Shopee:** `khuôn gói bánh chưng`, `gạo nếp cái hoa vàng`."],
cap="""Mẹ bảo gói bánh chưng, em gói ra năm quả bóng 🎍

Mười năm đi lính em chỉ quen nắm cơm, nên tay cứ tự vo tròn. Mẹ dặn buộc cho chắc, em buộc đúng kiểu buộc cọc giữa sông, nghiến răng siết từng sợi lạt, lắc không suy suyển. Em tự hào lắm.

Tới sáng mùng một thì không ai mở được. Bác hàng xóm sang chúc Tết, chưa kịp uống nước đã phải xắn tay vào kéo.

Nhà bạn ai là người gói bánh chưng đẹp nhất? 👇""",
tag_tt="#povlichsu #anhtu #haihuoc #banhchung #xuhuong",yt="Buộc cái bánh chưng kiểu lính, cả nhà gỡ tới trưa",tag_yt="#anhtu #banhchung #tetxua",
the="Anh Tư, bánh chưng, gói bánh chưng, Tết xưa, hài Tết, khuôn gói bánh chưng, POV lịch sử, Đại Việt",
ghim_mon="Khuôn gói bánh chưng nhà mình đang dùng",ghim_hoi="Nhà bạn gói bánh bằng khuôn hay gói tay?",
soat=["Clip 2: chân không được chạm vào bánh; nếu chạm thì tạo lại.","Giây 1, 5, 9: mặt Anh Tư đúng (sẹo ngang lông mày trái, ria mỏng), tay đủ ngón.","Clip 1: hai hàng bánh khác hẳn nhau, bên vuông bên tròn; cái cuối phải lăn đi.","Clip 3: hai người kéo thật sự, cái bánh ở giữa không bung; không ai ngã đau.","Clip 4: bánh tròn nhưng nhìn phải ngon.","Không ai cười to, càng nghiêm càng buồn cười."]))
