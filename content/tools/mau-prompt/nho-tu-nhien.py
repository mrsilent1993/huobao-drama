"""Tập nhỏ, cách viết TỰ NHIÊN (26/12/2026): 2 clip x 20 giây, ít cú máy, sự cố xảy ra ngoài hình, nhân vật vừa nói vừa làm việc.
Chạy trong content/: python3 tools/mau-prompt/nho-tu-nhien.py"""
TU="TƯ: lean Vietnamese man around 30, tanned, small topknot, faded brown headband, scar across the left eyebrow, thin mustache, dark-brown cotton tunic, barefoot. Easygoing, sincere, he really believes what he says."
CAI="THE SERGEANT: stocky Vietnamese man around 45, weathered face, short greying beard, small topknot, dark indigo headband, indigo cotton tunic. Tired, strict, used to giving orders."
ACT="ACTING - VERY IMPORTANT: natural, small, everyday, like two real soldiers who have known each other for years, filmed by a documentary crew. They are busy with their hands while they talk. The speaker looks at the other man, who is just beside the camera; nobody ever looks into the lens. They breathe, blink, pause and shift their weight. No posing, no big gestures, no wide eyes, no exaggerated faces, no theatre."
LOOK="LOOK: real location, real actors, handheld 50mm camera at eye level with very slight movement, natural soft daylight, real skin, sweat, dirt, worn cloth, normal speed, bright and clear. Vietnam, early 15th century, not Chinese or Japanese. No flags, text, watermark, modern objects, children or blood. No glow, no slow motion, no video-game look."
def clip(so,mo,cu,nen,dan=None):
    p=[f"Cảnh {so}: Vertical 9:16 video, 20 seconds, realistic, with clear Vietnamese speech."]
    if dan: p.append(f"OPENING VOICE-OVER, REQUIRED, {dan[0]}s to {dan[1]}s: a deep, calm, serious male narrator, not in the picture, Northern Vietnamese accent, says once: \"{dan[2]}\"")
    p+= [mo,TU,CAI,ACT]
    for i,(h,d,l) in enumerate(cu,1):
        t=f"SHOT {i}, {h}: {d}"
        if l: ai,c=l; t+=f" Only {ai} is seen from the front and only he speaks, in Vietnamese: \"{c}\""
        else: t+=" Nobody in the picture speaks, mouths closed."
        p.append(t)
    p.append("VOICES: Northern Vietnamese accent, natural talking speed, exact words, each line once. The sergeant: deep, rough, around 45. Tư: lighter, warm, relaxed, around 30. While one man speaks, the other man's face is not in the picture. No music, no laughter, no other words.")
    p+= [LOOK,f"SOUND: {nen}"]
    return " ".join(" ".join(p).split())
C,T="the sergeant","Tư"
TAP={"Nho-03-Mung-hai-Tet-di-linh":[
clip(1,"A mountain village in Thanh Hóa, northern Vietnam, early morning in the first days of the lunar new year 1418, light mist, peach blossoms. Three shots, cuts at 8s and 14s.",[
 ("0-8s","a slow, steady view from a low hill: many Vietnamese peasants with bamboo spears and baskets come out of thatched houses and gather in the misty village yard, some say goodbye to old parents at the doors, unhurried and quiet.",None),
 ("8-14s","in the yard, waist-up: the sergeant ties a rope around a bundle on the ground, pulls the knot tight, and gives his order over his shoulder without stopping his work.",(C,"Mùng hai Tết, lên đường! Đồ ăn mày giữ!")),
 ("14-20s","in the yard, waist-up: Tư wraps one thick square rice cake in green leaves into a brown cloth, folds the corners carefully, takes the bundle under his arm, and answers while he checks that it sits well.",(T,"Cai yên tâm, bánh chưng em giữ như giữ vợ."))],
 "a quiet crowd, a rooster far away, rope, cloth, bare feet.",(0.6,7.7,"Mùng hai Tết năm một nghìn bốn trăm mười tám, Lê Lợi dấy binh ở Lam Sơn. Giặc kéo tới ngay.")),
clip(2,"A resting place beside a forest path in the mountains, bright misty late morning. Soldiers rest in the background, out of focus. Four shots, cuts at 4.5s, 10.5s and 15s.",[
 ("0-4.5s","the sergeant already sits on a brown cloth bundle on the ground, as if it were a cushion, rubs his tired knee, drinks water from a bamboo tube and breathes out, comfortable at last.",None),
 ("4.5-10.5s","Tư comes back with a handful of dry sticks, slows down, looks down at what is under the other man, and stops. He takes a moment, then says it quietly, almost sorry.",(T,"Cai ơi... cai đang ngồi lên cái Tết của cả đội.")),
 ("10.5-15s","the sergeant now stands with the open brown cloth in both hands; in it lies the rice cake, pressed flat and wide, rice coming out of the leaves on one side. He looks at it, then up.",(C,"Ai để bánh ở đây?")),
 ("15-20s","Tư crouches by the sticks, scratches his neck, answers honestly, then breaks off a small corner of the flat cake, tastes it and nods: still good.",(T,"Em kê cho cai ngồi êm. Giờ thành bánh dày rồi."))],
 "forest birds, water in bamboo, dry sticks, wet leaves, men resting.")],
"Nho-04-Dao-cu-tren-Chi-Linh":[
clip(1,"The Chí Linh mountain in Thanh Hóa, northern Vietnam, about 1418, a bright misty morning in the forest. Three shots, cuts at 8s and 14s.",[
 ("0-8s","a slow, steady view along a forest slope: thin, tired Vietnamese soldiers in worn brown and indigo clothes search the ground between the trees, push leaves aside with sticks and put a few small roots into nearly empty baskets; through a gap in the trees, far below in the valley, the tents and smoke of a big Ming army camp.",None),
 ("8-14s","in a small clearing, waist-up: the sergeant kneels and digs with a short pointed stick, wipes the sweat from his forehead with his wrist, and gives his order without stopping his work.",(C,"Đào nhanh lên! Cả đội đói hai ngày rồi!")),
 ("14-20s","same clearing, waist-up: Tư kneels at a hole close to the wooden corner post of a small thatched hut, the post clearly visible at the edge of the picture; he clears the earth from a thick brown root with both hands, feels how thick it is, and calls over, really happy.",(T,"Củ này to lắm! Cai vào kéo với em!"))],
 "wind in the trees, sticks in wet earth, leaves, forest birds.",(0.6,7.4,"Giặc vây núi Chí Linh, đường lương bị cắt. Nghĩa quân hết gạo, phải đào củ rừng mà ăn.")),
clip(2,"The same small forest clearing, bright misty morning. A few soldiers dig in the background, out of focus. Four shots, cuts at 5s, 10s and 15.5s.",[
 ("0-5s","waist-up: the sergeant kneels at the hole with both hands around the thick root, sets his feet, breathes in, counts, and pulls in short, heavy pulls; the root gives way only a little.",(C,"Hai, ba, kéo!")),
 ("5-10s","waist-up: Tư kneels a little farther back and holds the same root with one hand, wipes his nose with the other, and encourages warmly.",(T,"Mạnh nữa cai ơi, sắp được ăn rồi!")),
 ("10-15.5s","the sergeant now stands with a long torn piece of tree root in his hand, thin side roots hanging from it. A few steps behind him the small empty thatched hut has already sunk to one side, one corner on the ground, its post pulled out; it does not move any more. He turns his head to the hut, back again, and holds his anger in.",(C,"Đây là rễ cây! Mày đào ngay dưới cột lán tao rồi!")),
 ("15.5-20s","waist-up: Tư picks up a broken bamboo pole from the ground, tests with his thumb how dry it is, and answers sincerely, glad to have found something useful.",(T,"Vậy tối nay mình có củi, cai ạ."))],
 "breathing, earth and roots tearing, at 10s one short wooden creak and a soft thud of thatch, then quiet, one bird.")],
"Nho-05-Ong-com-lam":[
clip(1,"The Chí Linh mountain in Thanh Hóa, northern Vietnam, about 1419, late afternoon, warm and still bright. Three shots, cuts at 8s and 14s.",[
 ("0-8s","a slow, steady view from a high rocky ledge: two Vietnamese lookouts lie on their stomachs in the foreground, seen from behind, and watch the valley; far below, all around the foot of the forest mountain, stand many Ming army camps with tents, bamboo fences and cooking smoke. One lookout points without a word.",None),
 ("8-14s","in a hidden hollow under low branches, waist-up: the sergeant squats, breaks a dry twig, puts only half of it into a very small fire, and spreads the thin smoke with a big leaf while he gives his order in a low voice.",(C,"Nấu nhỏ lửa thôi, kẻo lộ khói!")),
 ("14-20s","same hollow, waist-up: Tư squats at the fire, where four green bamboo tubes lean over the embers; he twists a plug of folded leaves tightly into the last tube, turns the tube a little in the heat, and answers while he works.",(T,"Cai yên tâm, em bịt ống kín lắm rồi."))],
 "wind on the ledge, then a small fire, twigs, evening insects.",(0.6,7.6,"Giặc siết vòng vây quanh Chí Linh. Chỉ một làn khói bếp bay lên, cả đội có thể bị lộ.")),
clip(2,"The same hidden hollow in the forest, a little later, warm evening light, still bright. A few soldiers rest in the background, out of focus. Four shots, cuts at 5s, 10s and 15s.",[
 ("0-5s","waist-up: the sergeant sits against a tree a few steps from the fire and rubs a spear head with a stone. At 1.5s a sudden loud pop comes from outside the picture. He flinches like anyone would, ducks low, pulls the round rattan shield beside him in front of his chest, and calls to his men in a tense, pressed voice.",(C,"Giặc đánh úp! Nằm xuống!")),
 ("5-10s","waist-up: Tư still squats at the fire, holding a steaming split bamboo tube with a corner of his tunic because it is hot; he blows on his fingers, looks into the tube, and explains calmly.",(T,"Dạ không, cơm chín đấy ạ.")),
 ("10-15s","waist-up: the sergeant lowers the shield, sits up and wipes his sleeve, a little embarrassed, strict again. A few grains and one small sticky clump of white rice hang on the front of his headband; he has not noticed.",(C,"Cơm của cả đội đâu?")),
 ("15-20s","waist-up: Tư turns the nearly empty tube upside down, two grains fall out; he looks up, a little higher than the other man's eyes, thinks, wipes a pair of chopsticks on his sleeve, says it helpfully, and leans forward with the chopsticks.",(T,"Trên đầu cai còn một nắm. Cai ngồi yên em gắp."))],
 "a stone on metal, one loud natural pop of bamboo, then a small fire, quiet men, evening insects.")]}
if __name__=="__main__":
    for f,L in TAP.items():
        open(f'lam-son/txt-20s/{f}-TU-NHIEN.txt','w',encoding='utf-8').write("\n".join(L)+"\n");print(f,[len(x) for x in L])
