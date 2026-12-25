"""Tập nhỏ 1-3 (cai đội nghiêm, Anh Tư báo thủ), 3 clip x 10 giây, hai người nói trong một clip.
Chạy trong content/: python3 tools/mau-prompt/nho-01-03.py"""
TU="ANH TƯ: a lean Vietnamese man around 30, tanned, small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, no beard, dark-brown cotton tunic, brown sash, barefoot; face always calm and innocent."
CAI="THE SERGEANT: a stocky Vietnamese man around 45, broad weathered face, deep frown lines, short greying beard, small topknot under a dark indigo headband, indigo cotton tunic; stiff, strict, never smiles."
DOI="THE SQUAD: about ten other adult Vietnamese fighters, topknots, brown or indigo headbands, short brown or indigo jackets, bare feet."
COM="COMEDY - VERY IMPORTANT: deadpan. Real actors, real physics, small natural reactions. Nobody laughs, nobody makes funny faces, no cartoon effects. The camera holds still after the accident so that we can look at the faces."
def look(c): return f"LOOK: photorealistic, like raw footage from a big-budget historical film shot on location with real actors; 35mm lens, natural light, normal speed, real skin and worn cloth. BRIGHTNESS: well exposed, both faces easy to see, never dark. Vietnam, early 15th century, not Chinese or Japanese. No flags, no text, no readable writing, no watermark, no modern objects, no children, no blood. AVOID: slow motion, glow, painterly or video-game look, copied faces, extra fingers. COLOUR: {c}."
VT="ANH TƯ's voice: male, around 30, warm, light, calm and deadpan"
VC="THE SERGEANT's voice: male, around 45, deep, rough, loud and strict"
def thoai(ls,s):
    ai={'T':'ANH TƯ','C':'THE SERGEANT'}
    who=sorted({a for _,_,a,_ in ls})
    v=". ".join({'T':VT,'C':VC}[a] for a in who)
    d=" ".join(f"{b}s-{e}s, {ai[a]} says exactly: \"{l}\"" for b,e,a,l in ls)
    r="Two different voices, one after the other, never at the same time; only the man who is speaking moves his lips, the other keeps his mouth closed." if len(who)>1 else f"Only {ai[who[0]]} speaks and moves his lips; everybody else keeps his mouth closed."
    return f"SPOKEN DIALOGUE - REQUIRED, VERY IMPORTANT: clear and louder than all other sound, VIETNAMESE ONLY, Northern Vietnamese accent, every word with its clear correct tone, normal pace. {v}. {d} Each line is said once. {r} No narrator, no other words in any language, no singing, no music, no laughter track. Other sound: {s}"
# mỗi tập: (tên, file, [(cắt, nơi, ai, hành động, màu, lời, tiếng nền)])
P=[
("Nhỏ 1 · Muối quan, mắm nhà","Nho-01-Muoi-quan-mam-nha","ls-n0-muoi-quan-mam-nha",[
("One continuous shot, no cut.","A dirt road in front of a simple bamboo checkpoint, northern Vietnam, about 1415, bright white midday sun, dust in the air.",
 TU+" In this video his headband is a big cloth wrapped around his head, swollen and round like an upside-down rice bowl, much too big. "+CAI+" PLACES: the two men stand face to face in the foreground, half turned to the camera; far behind them, small and out of focus, a table with a clay bowl and two Ming soldiers in red coats.",
 "Medium shot, camera still. 0-1s: the sergeant stares at the swollen cloth on Anh Tư's head. 1-4s: he holds up one small clay bowl of white salt and gives a strict order. 4-5s: Anh Tư looks up at the sky as if he were interested in the clouds. 5-8.5s: he looks back and answers politely. 8.5-10s: a thin line of white salt runs out of the cloth and falls past his ear; he does not move; the sergeant's eyes slowly follow it down.",
 "white sun, pale dust, brown and indigo cloth",
 [(0.8,4,'C',"Mỗi người ba bát muối. Cấm giấu thêm!"),(5,8.4,'T',"Dạ, em có giấu đâu. Khăn em nó tự phồng.")],"wind, distant feet on the road, a light trickle of salt."),
("One continuous shot, no cut.","The table of a bamboo checkpoint on a dirt road, northern Vietnam, about 1415, bright white midday sun.",
 TU+" His cloth headband is swollen, round and much too big. "+CAI+" PLACES: Anh Tư on the left and the sergeant on the right, very close, face to face, seen from the side; one stern Ming official in a plain dark-green robe and black gauze cap sits behind the table in the background and never moves.",
 "Medium close-up of both men, camera completely still. 0-2s: Anh Tư's nose twitches, he holds his breath, his eyes become narrow. At 2s he sneezes hard, his head jerks forward, the headband loosens and a big burst of white salt flies out of it into the sergeant's face and over the table. 2.5-3.2s: the white dust settles; the sergeant stands exactly as before, his face, beard and shoulders completely white, only his eyes blink twice. 3.2-5.8s: Anh Tư apologises politely. 6-10s: the sergeant says one single short word without moving; Anh Tư answers sweetly.",
 "white sun, white salt, indigo cloth",
 [(3.2,5.8,'T',"Em xin lỗi cai. Tại muối nó nhớ nhà."),(6.2,6.8,'C',"Tư!"),(7,9.8,'T',"Dạ, em đây. Cai gọi em nghe thân lắm.")],"one loud natural sneeze at 2s, salt falling like fine sand, then silence and wind."),
("One continuous shot, no cut.","A dirt road at a bamboo checkpoint, northern Vietnam, about 1415, bright white midday sun.",
 TU+" His hair is in a topknot, the big cloth hangs around his neck. "+CAI+" His face and beard are still white with salt. "+DOI+" All of them have taken off their headbands and hold them in their hands. PLACES: the men stand one behind the other along the road; the sergeant is nearest to the camera, Anh Tư is the last man at the far end.",
 "The camera moves slowly and steadily sideways along the waiting men. 0-3.5s: it starts on the white-faced sergeant, who speaks through his teeth without turning his head. 3.5-7s: it passes one man after another, each of them turns his head and looks angrily toward the end of the line. 7-10s: it arrives at Anh Tư and stops; he stands there relaxed, gives the men a small friendly wave, and speaks.",
 "white sun, pale dust, brown and indigo cloth",
 [(0.6,3,'C',"Cả đội bị khám lại vì mày!"),(6.6,9.5,'T',"Đấy, nhờ em mà cả đội được quan tâm.")],"wind, feet shifting, cloth being shaken out, one man clearing his throat."),
]),
("Nhỏ 2 · Tóc em cũng bị quản","Nho-02-Toc-em-cung-bi-quan","ls-n1-toc-em-cung-bi-quan",[
("One continuous shot, no cut.","The edge of a village pond with bamboo and a wooden washing step, northern Vietnam, about 1415, soft bright morning.",
 TU+" "+CAI+" In this video the sergeant's headband is off and his long black and grey hair hangs loose over his shoulders. PLACES: the sergeant sits on the wooden step facing the camera; Anh Tư stands behind him.",
 "Medium shot, camera still. 0-4s: the sergeant sits very straight, holds up a piece of brown cord and gives an order. 4-5s: Anh Tư takes the cord out of his hand from behind before he can turn around. 5-8.5s: he speaks kindly over the sergeant's shoulder. 8.5-10s: he rolls up his sleeves like a man about to lift something very heavy; the sergeant looks slightly worried.",
 "soft morning light, green pond, brown and indigo cloth",
 [(0.8,4,'C',"Quan cấm cắt tóc. Buộc cho gọn vào!"),(5,8.3,'T',"Để em buộc cho cai. Em khéo tay lắm.")],"small waves, birds, bamboo leaves."),
("One continuous shot, no cut.","The edge of a village pond with bamboo, northern Vietnam, about 1415, soft bright morning.",
 TU+" "+CAI+" PLACES: the sergeant sits on a low wooden step facing the camera, large in the frame; Anh Tư stands behind him.",
 "Starts as a medium shot, the camera pushes in slowly toward the sergeant's face. 0-3s: Anh Tư has put one bare foot against the sergeant's back and pulls the cord of the topknot with both hands and all his weight, leaning far back. The sergeant's head is pulled back a little, his eyes open wider and wider, his eyebrows rise high, the skin of his forehead is tight. 3-6s: he speaks stiffly, eyes wide open, unable to blink. 6-9s: Anh Tư ties the last knot, pats the topknot twice like finished work and answers happily. 9-10s: close-up, the sergeant tries to close his eyes and cannot. Natural human face, no cartoon stretching.",
 "soft morning light, green background",
 [(2.6,5.5,'C',"Chặt quá! Tao không nhắm mắt được!"),(6,9,'T',"Thế càng tốt, đêm nay cai gác luôn.")],"a cord creaking tight, birds, a frog."),
("One continuous shot, no cut.","The gate of a small army camp with a bamboo fence, northern Vietnam, about 1415, a clear night with a big bright moon and two burning torches; the light is strong, every face is clearly visible.",
 TU+" "+CAI+" His topknot is extremely tight, his eyes are wide open and never blink. "+DOI+" PLACES: the sergeant stands on guard with a spear in the middle of the frame, facing the camera; Anh Tư sits comfortably on a mat beside him with a bowl of tea.",
 "Balanced medium shot, camera still. 0-3s: two fighters walk past, see the staring sergeant, jump back a little and bow quickly; one of them bows a second time to be safe, and they hurry away. 3-6s: the sergeant speaks slowly, staring straight ahead. 6-9.5s: Anh Tư looks up at his eyes, moves his mat a little farther away and answers. 9.5-10s: the sergeant slowly turns only his wide eyes toward him.",
 "bright silver moonlight and warm torch light",
 [(3.2,5.6,'C',"Sáng mai mày chết với tao."),(6,9.3,'T',"Dạ, cai nhìn em hiền hiền thôi, em sợ.")],"crickets, two torches, quick bare feet."),
]),
("Nhỏ 3 · Mùng hai Tết đi lính","Nho-03-Mung-hai-Tet-di-linh","ls-n2-mung-hai-tet-di-linh",[
("One continuous shot, no cut.","A mountain village yard in Thanh Hóa, northern Vietnam, early morning in the first days of the lunar new year 1418, light mist, one peach tree with pink blossoms.",
 TU+" THE CAKE: one big thick square rice cake wrapped in green leaves and tied with bamboo strings, as big as a brick, about ten centimetres thick. "+CAI+" "+DOI+" PLACES: Anh Tư and the sergeant in the foreground; the others put on bundles and take their spears in the background.",
 "Starts close on the big green square cake in Anh Tư's arms, then the camera rises to the two faces and stays still. 0-4s: the sergeant points at the road and gives an order. 4-5s: a fighter reaches out to help carry the cake; Anh Tư turns away with it at once. 5-8.7s: he answers, holding the cake tightly against his chest with both arms. 8.7-10s: he wipes a drop of dew from the leaves with his sleeve, very tenderly; the sergeant looks at him without a word.",
 "soft white mist, pink blossoms, bright green leaves",
 [(0.8,4,'C',"Mùng hai Tết, lên đường! Đồ ăn mày giữ!"),(5,8.6,'T',"Cai yên tâm, bánh chưng em giữ như giữ vợ.")],"distant rooster, bundles being tied, quiet feet."),
("One continuous shot, no cut.","A resting place on a forest path in the mountains of Thanh Hóa, northern Vietnam, early 1418, bright misty morning.",
 TU+" "+CAI+" "+DOI+" THE CAKE: a big thick square rice cake wrapped in green leaves, lying on a flat rock like a cushion. PLACES: the rock is in the middle of the frame; Anh Tư stands beside it; the others sit down in the background.",
 "Medium shot, camera still. 0-1.5s: the green cake is clearly visible on the flat rock. The tired sergeant comes from the side, does not look down, turns around and sits down on it heavily with all his weight; a soft squashing sound; he breathes out, satisfied. 1.5-4s: Anh Tư's eyes go slowly down to the place where the sergeant sits; he becomes pale and takes one step back. 4-8.5s: he speaks carefully. 8.5-10s: the sergeant stops moving; behind him all the others slowly turn their heads.",
 "soft white morning light, green forest, one bright green cake",
 [(4,8.4,'T',"Cai ơi... cai đang ngồi lên cái Tết của cả đội.")],"birds, a heavy sit, one soft squash, then complete silence."),
("One continuous shot, no cut.","A resting place on a forest path in the mountains of Thanh Hóa, northern Vietnam, early 1418, bright misty morning.",
 TU+" "+CAI+" "+DOI+" THE CAKE: the rice cake in green leaves is now completely flat, thin and wide like a plate. PLACES: the sergeant and Anh Tư in front, the squad stands behind them in a loose half circle.",
 "0-3.5s: medium shot: the sergeant pulls the flat green cake out from under himself, holds it up in front of his face with both hands; it hangs down softly at the edges; he asks strictly. 3.5-7.8s: Anh Tư looks at the cake with interest and answers like a man who did a good deed. 7.8-10s: the camera moves slowly backwards and shows the whole squad standing in silence, all looking at the sergeant, one man still holding an empty bowl; nobody moves.",
 "soft white morning light, green forest, bright green leaves",
 [(1.2,3.2,'C',"Ai để bánh ở đây?"),(3.8,7.6,'T',"Em kê cho cai ngồi êm. Giờ thành bánh dày rồi.")],"leaves, one drop of water, a very long silence."),
]),
]
if __name__=="__main__":
    ca=[]
    for ten,f,ma,C in P:
        L=[" ".join(f"Cảnh {i}: Vertical 9:16 video, 10 seconds, WITH CLEAR, LOUD VIETNAMESE DIALOGUE (exact words at the end). {cut} {noi} {ai} {COM} {act} {look(m)} {thoai(ls,s)}".split()) for i,(cut,noi,ai,act,m,ls,s) in enumerate(C,1)]
        open(f'lam-son/txt-10s/{f}.txt','w',encoding='utf-8').write("\n".join(L)+"\n"); ca+=L
        for i,c in enumerate(C,1):
            for b,e,a,l in c[5]:
                n=len(l.replace('...','').split()); 
                if n/(e-b)>3.7: print('nhanh',f,i,l,round(n/(e-b),1))
        print(f,[len(x) for x in L])
