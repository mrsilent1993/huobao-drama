"""Tập 17 "Ấn tướng giặc", tập trận 7 clip x 10 giây = 70 giây. Dùng lại khối chung của tap16-10s.py.
Chạy trong content/: python3 tools/mau-prompt/tap17-10s.py"""
import importlib.util,os
_s=importlib.util.spec_from_file_location('t16',os.path.join(os.path.dirname(os.path.abspath(__file__)),'tap16-10s.py'))
_t=importlib.util.module_from_spec(_s);_s.loader.exec_module(_t)
TU,OURS,MING,SCALE,NP,BIG,look,vo=_t.TU,_t.OURS,_t.MING,_t.SCALE,_t.NP,_t.BIG,_t.look,_t.vo
FORT="THE MING CAMP: on a flat open plain of dry harvested rice fields, a rough bank of fresh earth about twice a man's height with a fence of wooden stakes on top, tents behind it; no towers, no palace."
VOI="THE ELEPHANTS: exactly four grey Asian elephants, each with a plain wooden seat tied on with rope, a bare-chested Vietnamese driver on the neck and two spearmen in the seat; no gold, no decoration, no armour."
C=[
("Two shots, one hard cut at 5s.","A wide flat plain with a walled citadel, northern Vietnam, autumn 1427, bright overcast morning.",
 MING+" "+OURS+" THE CITADEL: a long, plain, high wall of rammed brown earth with a wide moat in front and one simple gate with a low tiled roof; no palaces, no pagoda towers. PLACES - VERY IMPORTANT: our army is only on top of the wall. The Ming are only outside on the plain, far from the moat. The gate is closed and stays closed until the end. Nobody fights.",0,
 "SHOT 1, 0-5s, low, moving with tired, muddy Ming soldiers and horses walking toward us in loose groups along a wet road, wide gaps between them; the first men look up at something ahead, slow down and stop, the men behind bump into them. SHOT 2, 5-10s, from behind these men, over their shoulders and helmets: across the empty plain and the moat stands the long earth wall, and all along its top, from left to right, stand groups of our fighters in brown and indigo with spears, looking down in silence. One Ming soldier slowly sits down on the road.",
 "bright pale grey sky, brown earth, dull red coats, dry yellow fields",
 ('dan',0.8,9.3,"Tàn quân Liễu Thăng kéo tới Xương Giang, mong có thành để trú. Nhưng thành đã về tay ta.","tired feet, cart wheels, horses, then the noise stops and only wind is left.")),
("Two shots, one hard cut at 4s.","A flat open plain of dry harvested rice fields, northern Vietnam, autumn 1427, bright overcast day.",
 MING+" "+OURS+" "+FORT+" PLACES - VERY IMPORTANT: the Ming are only inside the earth bank. Our army is only outside, in a wide ring, a few hundred metres away across empty fields. Nobody fights.",1,
 "SHOT 1, 0-4s, ground level inside the camp: many Ming soldiers dig with spades and bare hands, carry earth in baskets and push wooden stakes into the top of the bank, sweating, in a hurry. SHOT 2, 4-10s, high aerial, rising and slowly turning: the earth camp with red soldiers and tents lies alone in the middle of the plain; around it, across a wide empty strip, many separate camps of our men in brown and indigo, with shelters, bamboo barriers, cooking smoke and open fields between them, form a wide ring on every side, and on the only road an overturned line of empty rice carts is guarded by our men.",
 "bright pale sky, yellow stubble fields, fresh brown earth, dull red centre",
 ('dan',0.8,9,"Không vào được thành, giặc đắp lũy giữa đồng. Ta vây bốn mặt, chặn hết đường lương.","spades in earth, baskets, stakes hammered, distant voices without words, low slow war drums.")),
("Two shots, one hard cut at 5.5s.","Dry harvested rice fields in northern Vietnam, autumn 1427, warm bright late afternoon, a steady wind.",
 "In shot 1: "+TU+". "+OURS+" In shot 2: "+MING+" "+FORT+" PLACES - VERY IMPORTANT: shot 1 is in our camp, only our men are there. Shot 2 is inside the Ming camp, only Ming soldiers are there.",0,
 "SHOT 1, 0-5.5s, medium shot: Anh Tư squats beside a very big black iron pot of steaming white rice on an open fire, serious as a cook at work. He lifts the lid, a thick cloud of white steam rises, and he waves a large palm-leaf fan hard, pushing the steam and smoke away from himself, always in the same direction, toward the earth bank of the Ming camp far behind in the background. Two fighters beside him hold out their bowls and wait. SHOT 2, 5.5-10s, inside the Ming camp, medium close-up: four thin, tired soldiers sit against the earth bank beside an empty overturned pot; thin smoke drifts over the bank; one after another they lift their heads, breathe in and look toward it. One swallows and looks down at his empty bowl. They are treated with respect, not comic.",
 "warm golden afternoon light, white steam, black pot, brown earth",
 ('tu',0.8,8.5,"Ngày nào em cũng nấu cơm đầu gió. Không đánh, chỉ cho giặc ngửi thôi.","a crackling fire, a pot lid, a fan flapping, wind.")),
("Two shots, one hard cut at 5s.","A flat plain of dry harvested rice fields, northern Vietnam, autumn 1427, clear bright morning with dust in the air.",
 OURS+" "+VOI+" PLACES - VERY IMPORTANT: only our army is in the picture; the Ming camp is only a low line of brown earth and wooden stakes very far away in the background.",1,
 "SHOT 1, 0-5s, very low, close to the ground: the huge grey feet of one elephant come down heavily right in front of the camera, dust jumps up; the camera rises along the leg to the driver on its neck, who leans forward. SHOT 2, 5-10s, wide, from high in front: the four elephants walk forward side by side with gaps between them, faster and faster; behind them many loose groups of our men with spears and round shields run forward across the wide plain, dust and sunlight between the groups, the last ones small near the horizon.",
 "clear morning light, yellow fields, grey elephants, brown and indigo groups, pale dust",
 ('cai',0.8,5,"Voi đi trước, giáo theo sau! Phá lũy!","after the order elephants trumpeting, heavy steps, a huge roar without words from thousands of men, powerful war drums.")),
("Two shots, one hard cut at 4s.","The Ming earth camp on a flat plain, northern Vietnam, autumn 1427, clear bright morning, a great battle.",
 OURS+" "+MING+" "+FORT+" "+VOI,1,
 "SHOT 1, 0-4s, handheld, low, close to the earth bank: one elephant pushes its forehead against the wooden stakes; they bend, crack and fall inward, the bank slides down in heavy lumps of earth and dust; our men with shields climb up through the gap beside it. SHOT 2, 4-10s, high aerial, flying over the camp: the bank is broken open in several places, and from all four sides groups of our men run in through the gaps between the tents; the red soldiers inside fall apart into many small groups, drop spears and shields and run in all directions, open ground between them.",
 "clear morning light, brown dust, dull red against brown and indigo",
 ('dan',0.6,8.5,"Bốn thớt voi và ba nghìn quân tinh nhuệ xông lên trước. Lũy đất vỡ, giặc tan.","battle under the voice, then very loud after it: wood cracking, elephants, a roar of thousands without words, shields crashing, deep war drums.")),
("One continuous shot, no cut.","Inside the broken Ming camp on a plain in northern Vietnam, autumn 1427, bright dusty daylight, the battle is ending.",
 TU+", dusty and sweating, with a spear. ONE MING SOLDIER: an adult man around 30, thin, red quilted coat, topknot under a black net cap, never a queue, unhurt. "+OURS+" PLACES: the two men stand in the middle, three steps apart; far behind them in the dust other men run past, small and out of focus.",0,
 "0-3s: medium shot, handheld, both men in profile: Anh Tư stops with his spear pointed forward; the Ming soldier in front of him breathes hard, opens his hands, and his spear drops to the ground. 3-6s: they look at each other without moving. Anh Tư slowly lowers his spear until its point rests on the earth. 6-10s: he moves his head and stretches out one arm, pointing the way out through a gap in the earth bank; the soldier bows quickly and walks away in that direction, looking back once. Anh Tư stays standing, tired.",
 "soft dusty daylight, brown earth, one dull red coat",
 ('tu',1.5,9.2,"Nó buông giáo rồi. Em cũng hạ giáo. Đánh xong, ai cũng muốn về nhà.","distant fading shouts without words, wind, a spear falling on earth, heavy breathing.")),
("Two shots, one hard cut at 4.5s.","A Ming army camp at the edge of high green mountains near the north-western border of Vietnam, autumn 1427.",
 MING+" ANOTHER MING GENERAL is seen ONLY from behind, his face and profile never shown: grey topknot under a black net cap, dark armour, dark cloak. PLACES: only the Ming are here, no Vietnamese fighter in the picture. Nobody fights.",0,
 "SHOT 1, 0-4.5s, inside an open tent, bright daylight: on a low wooden table, large in the foreground, stands a square bronze official seal as big as a fist, with a thick handle and a bright red cord tied to it; only its top and sides are visible, no writing. Behind the table, seen from behind his shoulder, the general reaches out, touches the red cord, and pulls his hand back; then he stands up so quickly that his stool falls over. SHOT 2, 4.5-10s, outside, bright misty morning, high aerial, rising: the whole big camp breaks up in a hurry: tents fall, carts are loaded, and a long, loose, uneven line of red soldiers and horses hurries away from us up the mountain road into white mist, leaving empty ground and smoking fires behind.",
 "bright daylight, bronze and one bright red cord; then green mountains, white mist, dull red",
 ('dan',0.8,9.4,"Ta toàn thắng. Thấy ấn Liễu Thăng, Mộc Thạnh cũng rút chạy. Vương Thông không còn ai để chờ.","a stool falling on wood, then tent cloth, carts, hurried hooves, low war drums fading.")),
]
TXT='lam-son/txt-10s/Tap-17-An-tuong-giac-70-giay.txt'
if __name__=="__main__":
    L=[" ".join(f"Cảnh {i}: Vertical 9:16 video, 10 seconds, WITH A CLEAR, LOUD VIETNAMESE VOICE-OVER (exact words at the end). {cut} {BIG if sc else ''}{place} {who} {SCALE+' ' if sc else ''}{NP} {act} {look(col)} {vo(*s)}".split()) for i,(cut,place,who,sc,act,col,s) in enumerate(C,1)]
    L=[x for x in L]
    open(TXT,'w',encoding='utf-8').write("\n".join(L)+"\n")
    open('lam-son/ls-c16-an-tuong-giac.loi.txt','w',encoding='utf-8').write("# số clip | giọng | giây bắt đầu | file mp3 | câu\n"+"".join(f"{i} | {c[6][0]} | {c[6][1]} | giong/tap-17-70s/Canh-{i}.mp3 | {c[6][3]}\n" for i,c in enumerate(C,1)))
    print([len(x) for x in L],[len(c[6][3].split()) for c in C])
