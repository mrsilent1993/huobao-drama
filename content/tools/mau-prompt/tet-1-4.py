"""Tết người xưa, tập 1-4 (20-23/1/2027), giọng hài. 4 clip x 10 giây mỗi tập, mỗi dòng một clip. Chạy trong content/."""
import importlib.util
def nap(t):
    s=importlib.util.spec_from_file_location('m',f'tools/mau-prompt/{t}.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
c=nap('cap-1-3');CHINH=nap('nho-13-15').CHINH;ME=c.ME
HAI="COMEDY PLAYED COMPLETELY SERIOUS: small honest reactions, dry pauses, nobody laughs, no grimaces, no cartoon movement."
BK="OTHER PEOPLE: Vietnamese adults in plain brown and indigo clothes, never as sharp as Anh Tư."
HUE="Huế, central Vietnam, early nineteenth century";DN="Northern Vietnam, seventeenth century"
SACH="THE CALENDAR: a thin old paper book with a plain yellow cover; its pages are only seen from behind or from the side, never readable."
GA="THE ROOSTER: one proud red-brown rooster."
TAP=[
("Tet-01-Cho-phat-lich","Chờ phát lịch","20/1 · 13 tháng Chạp","Hôm nay ngày mấy? / Biết thì đứng đây làm gì",HUE,"thời Nguyễn, kinh thành Huế",[
('dan',"Sáng sớm trước cổng kinh thành, hàng người dài dằng dặc đứng chờ trong sương","A wide stone square in front of a big old citadel gate with a tiled roof, cold misty dawn.",BK+" "+HAI,
 "One continuous shot: gliding slowly along a very long quiet line of people wrapped in their jackets, stamping their feet, yawning, all looking in the same direction at the closed gate; the line disappears in the mist.","grey mist, brown clothes, a little gold light",0.6,8.8,
 "Thời nhà Nguyễn, lịch năm mới do triều đình soạn. Tháng Chạp, cả kinh thành chờ ngày phát lịch.","shuffling feet, a cough, a distant temple bell."),
('tu',"Anh Tư vỗ vai ông đứng trước, hỏi; ông quay lại nhìn rất lâu rồi quay đi","",CHINH+" THE MAN IN FRONT: an old man in an indigo jacket, seen mostly from behind. "+HAI+" PLACE: in the line before the citadel gate, misty morning.",
 "One continuous shot, medium, front view, camera still: Anh Tư stands on his toes and looks over the shoulders; he taps the old man in front of him on the shoulder; the old man slowly turns his head, looks at him for a very long moment without blinking, and slowly turns back. Anh Tư nods, thinks, and nods again.","grey mist, brown and indigo",0.6,9.3,
 "Em chờ từ tờ mờ sáng. Hỏi ông đứng trước: hôm nay ngày mấy? Ông ấy bảo: biết thì tôi đứng đây làm gì.","feet in place, one dry cough, a long silence, a crow."),
('tu',"Anh Tư trịnh trọng giở cuốn lịch, lật, xoay ngang, xoay ngược, rồi đứng hình","",CHINH+" "+SACH+" "+HAI+" PLACE: under a big tree near the citadel wall, morning sun.",
 "One continuous shot, medium close, front view: Anh Tư holds the calendar in both hands like a treasure, blows on the cover, opens it with great care and studies it with a wise face; he turns a page; he turns the book sideways; he turns it upside down; he stops moving; slowly he closes it again and looks straight ahead.","warm morning sun, yellow paper, brown cloth",0.6,9.2,
 "Cầm được cuốn lịch, em giở ngay xem còn mấy hôm nữa Tết. Nhìn mãi mới nhớ ra: em có biết chữ đâu.","old paper turning, sparrows, then silence."),
('tu',"Mẹ ngồi rải thóc, không ngẩng lên, chỉ nhìn đàn gà; con gà béo nhất ngẩng đầu, đứng im","",CHINH+" "+ME+" SIX CHICKENS, one of them much fatter than the others. "+HAI+" PLACE: the earth yard of a poor thatched house, late afternoon sun.",
 "One continuous shot, medium: the mother sits on a low stool and throws rice to the chickens; Anh Tư stands beside her with the calendar under his arm and waits for an answer; she looks over the chickens one after another and her eyes stop at the fattest one; Anh Tư looks at it too; the fat chicken stops eating, raises its head and stands completely still, looking at them.","warm low sun, brown earth, red-brown feathers",0.6,8.8,
 "Về nhà, em hỏi mẹ hôm nào Tết. Mẹ nhìn đàn gà, bảo: con nào béo nhất thì hôm ấy Tết.","chickens pecking, then one single surprised cluck, silence.")],
 "- Lễ Ban Sóc, mùng 1 tháng Chạp, triều Nguyễn phát lịch năm mới: *Khâm định Đại Nam hội điển sự lệ*, em đọc qua báo dẫn lại. Lễ ở Ngọ Môn là nghi lễ của quan lại; cảnh dân xếp hàng chờ là **hư cấu cho vui**."),
("Tet-02-Tra-no-truoc-Tet","Trả nợ trước Tết","21/1 · 14 tháng Chạp","Cả năm trốn nợ / tháng Chạp đi trả",DN,"Đàng Ngoài, thế kỷ 17",[
('dan',"Xóm nhỏ chiều cuối năm, người người vác thúng, vác bao đi lại vội vã giữa các nhà","A village of thatched houses with narrow earth lanes and bamboo fences, winter afternoon.",BK+" "+HAI,
 "One continuous shot: slowly rising above the lanes: everywhere people hurry from house to house with baskets and sacks on their shoulders, pass each other, bow quickly and hurry on; one man looks carefully round a corner before he goes on.","soft winter sun, brown earth, straw",0.6,8.8,
 "Ngày xưa, nợ gì cũng phải trả trước Tết. Để chủ nợ tới cửa sáng mùng một thì xui cả năm.","quick bare feet, dogs, baskets creaking."),
('tu',"Anh Tư khom người bò dọc hàng rào sau vườn nhà người ta, đầu đội cái nón lá ngụy trang","",CHINH+" He wears a wide basket with leaves on his head. "+HAI+" PLACE: behind a low bamboo fence at the back of a neighbour's garden, sunny.",
 "One continuous shot, medium, moving sideways with him: Anh Tư creeps along behind the fence, bent very low, lifting his feet high like a heron; a dog sits on the path and looks at him; he stops, puts a finger to his closed lips, and goes on; the dog gets up and walks behind him in exactly the same careful way.","green garden, warm sun",0.6,9,
 "Em nợ bác hàng xóm nửa thúng thóc, từ mùa nọ. Cả năm, em toàn đi vòng ra sau vườn nhà bác ấy.","leaves, one twig breaking, a dog breathing."),
('tu',"Anh Tư bê thúng thóc tới cửa, không ai thưa; cái chum góc sân hé nắp, một đôi mắt nhìn ra","",CHINH+" He carries half a basket of rice grain. "+HAI+" PLACE: the front yard of the neighbour's thatched house, a big clay water jar with a wooden lid stands in the corner. Inside the jar hides the neighbour, only his eyes and grey topknot are seen for a moment.",
 "One continuous shot, medium wide, camera still: Anh Tư stands with his basket in front of the closed door, knocks, waits, looks around the empty yard. Behind him, in the corner, the lid of the big jar rises by a hand's width and two worried eyes look out; they see him, and see the basket; Anh Tư turns his head; the lid closes at once without a sound. He looks at the jar for a long time.","soft sun, brown clay, yellow grain",0.6,9,
 "Tháng Chạp, em vác thóc sang trả. Bác ấy không có nhà. Hóa ra bác ấy cũng đang trốn chủ nợ.","knocking on wood, silence, one small clay scrape."),
('tu',"Thúng thóc ấy đi qua tay năm người, tối đến có người đặt đúng nó trước cửa nhà Anh Tư","",CHINH+" THE SAME BASKET of rice grain with one red cord on its handle. "+BK+" "+HAI,
 "Two shots, one hard cut at 5s. SHOT 1, 0-5s, lane in golden evening light: the basket with the red cord is handed from one villager to the next, each one bows, turns round and carries it to the next door. SHOT 2, 5-10s, medium, front view, dusk, in front of Anh Tư's own house: he sits on the doorstep; two hands put the basket with the red cord down in front of him and go away; he looks at the red cord, lifts it with one finger, lets it fall, and looks down the lane.","golden evening, then blue dusk, one red cord",0.6,7.6,
 "Cả làng vác thóc đi trả nhau. Tới tối, thúng thóc ấy lại về đúng nhà em.","many quick steps, then a basket set down, crickets.")],
 "- Người Việt trả hết nợ trong năm, sợ chủ nợ tới nhà mùng một: Alexandre de Rhodes, thế kỷ 17, em đọc qua báo dẫn lại.\n- **Hư cấu:** chuyện trốn nợ, cái chum, thúng thóc đi một vòng."),
("Tet-03-Ke-thu-lam-hoa","Kẻ thù phải làm hòa","22/1 · 15 tháng Chạp","Giận nhau ba năm / vì một con gà",DN,"Đàng Ngoài, thế kỷ 17",[
('dan',"Cổng nhà quan khép lại, người đi kiện đứng ngơ ngác, hai người đang cãi nhau đành quay ra nhìn nhau","The wooden gate of a country magistrate's compound beside a village road, sunny winter morning.",BK+" A DOORMAN in a dark robe, seen from behind. "+HAI,
 "One continuous shot, slow push-in: the doorman closes both halves of the big gate and lets the bar fall; in front of it stand several pairs of people with crossed arms, back to back; they look at the closed gate; then, pair by pair, they slowly turn their heads and look at each other.","dry winter sun, dark wood",0.6,8.6,
 "Trước Tết nửa tháng, cửa quan đóng, không ai được kiện ai. Có thù oán cũng phải đi làm hòa.","a heavy gate closing, a wooden bar falling, silence, one cough."),
('tu',"Con gà trống đứng đúng giữa hàng rào hai nhà; Anh Tư một bên, bác Cả một bên, cùng lườm","",CHINH+" THE NEIGHBOUR: a stout man around 60, grey topknot, seen only from behind at the left edge, out of focus. "+GA+" "+HAI+" PLACE: a low bamboo fence between two small yards, sunny.",
 "One continuous shot, medium, camera still: on one side of the fence stands Anh Tư with crossed arms, on the other side the neighbour, also with crossed arms; the rooster stands exactly on top of the fence between them. They stare at each other. Anh Tư slowly points at the rooster, then at himself. The rooster looks left, looks right, and looks away into the distance.","warm sun, red-brown feathers, bamboo",0.6,9,
 "Em với bác Cả giận nhau ba năm, vì một con gà. Em nói nó của em. Nó thì không nói gì.","wind, a fence creaking, a long silence, feathers shaking."),
('tu',"Hai người ngồi chiếu, rót rượu, vỗ vai nhau thân thiết; tới chén cuối lại cùng chỉ tay về phía con gà","",CHINH+" THE NEIGHBOUR: a stout man around 60, grey topknot, seen from behind at the left edge. "+GA+" "+HAI+" PLACE: a straw mat on the porch, a small clay wine jar and two cups.",
 "Two shots, one hard cut at 5s, same mat. SHOT 1, 0-5s: the jar is half full; Anh Tư and the neighbour drink, lay an arm around each other's shoulders and lean their heads together, eyes closed, deeply moved. SHOT 2, 5-10s: the jar lies empty on its side; both sit upright, far apart, and at the same moment both stretch out an arm and point at the rooster, which stands at the edge of the mat.","warm afternoon, brown clay",0.6,9.4,
 "Em xách vò rượu sang làm hòa. Uống nửa vò, hai người ôm nhau. Uống nốt nửa kia, lại cãi chuyện con gà.","wine pouring, a cup put down, an empty jar rolling, a short proud cluck."),
('tu',"Mâm cỗ giữa hai nhà, đĩa gà luộc vàng ươm chia đôi đều tăm tắp; hai người lặng lẽ gắp cho nhau","",CHINH+" THE NEIGHBOUR seen from behind at the left edge. A cooked golden chicken, already cut into pieces, lies on a plate in two perfectly equal halves. "+HAI+" PLACE: a low table set exactly across the gap in the bamboo fence, half in one yard, half in the other, evening, oil dish and last daylight.",
 "One continuous shot, slow push-in, medium: Anh Tư looks at the plate for a moment, bows his head slightly to it, then picks the best piece with his chopsticks and puts it into the neighbour's bowl; the neighbour's hand puts another piece into his bowl; they eat in silence; Anh Tư looks at the empty place on the fence where the rooster used to stand.","golden light, blue dusk, steam",0.6,8.2,
 "Cuối cùng cũng hòa. Con gà đem ra làm cỗ, mỗi nhà một nửa. Nó vẫn không nói gì.","chopsticks, crickets, a deep satisfied silence.")],
 "- Mười lăm ngày trước Tết công đường đóng cửa, không kiện cáo, người ta giảng hòa với nhau: De Marini, giáo sĩ ở Đàng Ngoài thế kỷ 17, em đọc qua báo dẫn lại.\n- **Hư cấu:** bác Cả và con gà."),
("Tet-04-Cho-khong-thue","Chợ Tết không thuế","23/1 · 16 tháng Chạp","Nhà không có gì / cũng ra chợ bán",DN,"Đàng Ngoài, thế kỷ 17",[
('dan',"Chợ Tết trải dài bờ sông, hàng hóa muôn thứ, người mua người bán rải khắp bãi","A big open-air country market on a river bank, sunny winter morning.",BK+" Baskets of oranges, rice, clay jars, mats, ducks, green leaves, pink peach branches. "+HAI,
 "One continuous shot: gliding low between the sellers, past oranges, jars, ducks, peach branches, then rising: small groups of sellers and buyers spread along the whole river bank, more boats coming in.","bright sun, oranges, pink blossom, green leaves",0.6,8.8,
 "Tháng Chạp, khắp nơi mở chợ Tết mười lăm ngày, không thu thuế. Nhà nào cũng có thứ đem ra bán.","a busy market without clear words, ducks, oars."),
('tu',"Anh Tư ngồi sau cái gáo dừa thủng đặt trang trọng trên lá chuối; bên cạnh là ông bán đúng một cái vung","",CHINH+" THE SELLER BESIDE HIM: a thin old man, grey topknot, brown jacket, a little out of focus. On a clean banana leaf before Anh Tư lies ONE old coconut-shell ladle with a big hole; before the old man lies ONE round black iron pot lid, no pot. "+HAI+" PLACE: the river-bank market, morning.",
 "One continuous shot, medium, front view, camera still: Anh Tư moves his ladle one finger to the left, so that it lies exactly in the middle of the leaf, and sits up proudly; he lifts it to show it, and looks at us through the hole with one eye; he notices and quickly puts it down with the hole underneath. He looks at the pot lid beside him. The old man looks at the ladle. Both nod politely.","warm sun, brown coconut shell, black iron",0.6,9,
 "Nhà em chẳng có gì. Em đem bán cái gáo thủng. Ông ngồi cạnh bán cái vung không nồi.","market far away, a ladle on a leaf, one hen."),
('tu',"Bóng nắng đi qua, chợ vãn dần; hai người ngồi nguyên chỗ, rồi lặng lẽ trao đổi gáo và vung cho nhau","",CHINH+" THE SELLER BESIDE HIM: the same thin old man. The ladle and the pot lid as before. "+HAI+" PLACE: the same place at the market.",
 "Two shots, one hard cut at 4s, same camera. SHOT 1, 0-4s: noon, people walk past without looking; both men sit very straight and turn their heads after every passer-by at the same time. SHOT 2, 4-10s: late, the market almost empty: Anh Tư looks at the old man, sighs, puts two coins on the old man's leaf and takes the lid; the old man looks at the two coins, puts the same two coins on Anh Tư's leaf and takes the ladle; they bow deeply to each other like two rich merchants.","noon sun, then long golden shadows",0.6,9.4,
 "Ngồi từ sáng tới trưa, không ai hỏi. Em thương ông ấy quá, mua giúp cái vung. Ông ấy mua lại cái gáo.","feet passing, a fly, then two coins, and two coins again."),
('tu',"Mẹ cầm cái vung úp lên nồi nhà: vừa khít; mẹ gật gù, Anh Tư ưỡn ngực","",CHINH+" "+ME+" ONE black iron pot without a lid on the kitchen fire; the round black pot lid. "+HAI+" PLACE: the kitchen corner of a poor thatched house, evening fire, bright enough to see both faces.",
 "One continuous shot, medium: Anh Tư comes in with empty hands held wide open and a proud face, the lid under his arm; the mother takes the lid, looks at it from both sides, and puts it on her open pot: it fits perfectly, with one clear ring; she looks at the pot, then at him, and nods slowly with respect; he straightens his back like a successful merchant.","orange firelight, black iron",0.6,9.2,
 "Về nhà, em khoe bán hết sạch hàng. Mẹ úp thử cái vung lên nồi nhà mình: vừa khít. Mẹ bảo: thế là lãi.","a fire, an iron lid closing with one clear ring, a quiet hum without words.")],
 "- Chợ miễn thuế mở khoảng mười lăm ngày trước Tết: De Marini, thế kỷ 17, em đọc qua báo dẫn lại.\n- **Hư cấu:** cái gáo thủng, cái vung."),
]
if __name__=="__main__":
    B="```";md=["# Tết người xưa · tập 1 đến 4, bản hài","","**02/01/2027. Chưa kiểm chứng bằng clip thật.** 4 clip × 10 giây mỗi tập, đăng 19h. Người dẫn nói một câu giới thiệu tục lạ, còn lại là Anh Tư, mặt tỉnh bơ.",""]
    for f,ten,ngay,hook,era,noi_,C,su in TAP:
        P=[]
        for i,(g,_,noi,ai,h,mau,b,e,l,nen) in enumerate(C,1):
            q=c.clip(i,noi,ai,h,mau,g,b,e,l,nen);assert "early fifteenth century" in q
            q=q.replace("Vietnam, early fifteenth century",era).replace(f"Cảnh {i}:",f"Tết người xưa, {ten}, cảnh {i}:",1);P.append(q)
            r=len(l.split())/(e-b);assert r<=2.7,(ten,i,r)
        open(f"tet-nguoi-xua/{f}-40-giay.txt","w").write("\n".join(P)+"\n")
        print(ten,[len(x) for x in P],[round(len(x[8].split())/(x[7]-x[6]),2) for x in C])
        md+=[f"## {ten}","",f"{ngay} · {noi_} · chữ mở đầu: `{hook}` · file: `{f}-40-giay.txt`","","| Clip | Hình | Lời |","|---|---|---|"]
        md+=[f"| {i} | {x[1]} | **{'Người dẫn' if x[0]=='dan' else 'Anh Tư'}:** {x[8]} |" for i,x in enumerate(C,1)]+["",su,""]
        for i,q in enumerate(P,1): md+=[f"**Prompt clip {i}**","",B,q,B,""]
    open("tet-nguoi-xua/TAP-1-4.md","w").write("\n".join(md))
