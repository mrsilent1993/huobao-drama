"""Tập nhỏ 1-3 (cai đội nghiêm, Anh Tư báo thủ), 3 clip x 10 giây, hai người nói trong một clip.
Chạy trong content/: python3 tools/mau-prompt/nho-01-03.py"""
TU="ANH TƯ: a lean Vietnamese man around 30, tanned, small topknot under a faded brown headband, scar across the left eyebrow, thin mustache, no beard, dark-brown cotton tunic, brown sash, barefoot; face always calm and innocent."
CAI="THE SERGEANT: a stocky Vietnamese man around 45, broad weathered face, deep frown lines, short greying beard, small topknot under a dark indigo headband, indigo cotton tunic; stiff, strict, never smiles."
DOI="THE SQUAD: about ten other adult Vietnamese fighters, topknots, brown or indigo headbands, short brown or indigo jackets, bare feet."
COM="COMEDY - VERY IMPORTANT: deadpan. Real actors, real physics, small natural reactions. Nobody laughs, nobody makes funny faces, no cartoon effects. The camera holds still after the accident so that we can look at the faces."
def look(c): return f"LOOK: photorealistic, like raw footage from a big-budget historical film shot on location with real actors; 35mm lens, natural light, normal speed, real skin and worn cloth. BRIGHTNESS: well exposed, faces clear and easy to see, never dark. Vietnam, early 15th century, not Chinese or Japanese. No flags, no text, no readable writing, no watermark, no modern objects, no children, no blood. AVOID: slow motion, glow, painterly or video-game look, copied faces, extra fingers. COLOUR: {c}."
VT="ANH TƯ's voice: male, around 30, warm, light, calm and deadpan"
VC="THE SERGEANT's voice: male, around 45, deep, rough, loud and strict"
def thoai(ls,s):
    ai={'T':'ANH TƯ','C':'THE SERGEANT'}
    who=sorted({a for _,_,a,_ in ls})
    v=". ".join({'T':VT,'C':VC}[a] for a in who)
    d=" ".join(f"{b}s-{e}s, {ai[a]} says exactly: \"{l}\"" for b,e,a,l in ls)
    r="ONE FACE PER SHOT: while a man speaks, the picture shows only HIS face and his lips move; the other man's face is not in the picture, he is outside the frame or seen only from behind. Never show THE SERGEANT's face while ANH TƯ is speaking. Never show ANH TƯ's face while THE SERGEANT is speaking."
    if len(who)>1: r+=" Two clearly different voices, never at the same time."
    return f"SPOKEN DIALOGUE - REQUIRED, VERY IMPORTANT: clear and louder than all other sound, VIETNAMESE ONLY, Northern Vietnamese accent, every word with its clear correct tone, normal pace. {v}. {d} Each line is said once. {r} No narrator, no other words in any language, no singing, no music, no laughter track. Other sound: {s}"
# mỗi tập: (tên, file, [(cắt, nơi, ai, hành động, màu, lời, tiếng nền)])
GIU="CAMERA - VERY IMPORTANT: keep exactly these shots and these cuts, do not push in, do not add other close-ups."
# mỗi tập: (tên, file, mã, [(cắt, nơi, ai, hành động, màu, lời, tiếng nền)])
P=[
("Nhỏ 1 · Muối quan, mắm nhà","Nho-01-Muoi-quan-mam-nha","ls-n0-muoi-quan-mam-nha",[
("Two shots, one hard cut at 4.3s. "+GIU,"A dirt road in front of a simple bamboo checkpoint, northern Vietnam, about 1415, bright white midday sun, dust in the air.",
 TU+" In this video his headband is a big cloth wrapped around his head, swollen and round like an upside-down rice bowl, much too big. "+CAI,
 "SHOT 1, 0-4.3s, over the shoulder: in the foreground only the back of Anh Tư's head with the huge swollen cloth, his face not visible; beyond it, facing the camera, the sergeant stares at the cloth, holds up one small clay bowl of white salt and gives a strict order. SHOT 2, 4.3-10s, reverse: medium close-up of Anh Tư facing the camera; of the sergeant only a blurred shoulder from behind at the edge of the picture. Anh Tư looks up at the sky for a moment as if the clouds were interesting, looks back and answers politely. At 8.8s a thin line of white salt runs out of the cloth and falls past his ear; he does not move, only his eyes go to the side.",
 "white sun, pale dust, brown and indigo cloth",
 [(0.7,3.9,'C',"Mỗi người ba bát muối. Cấm giấu thêm!"),(5.4,8.6,'T',"Dạ, em có giấu đâu. Khăn em nó tự phồng.")],"wind, distant feet on the road, a light trickle of salt."),
("Two shots, one hard cut at 4.8s. "+GIU,"The table of a bamboo checkpoint on a dirt road, northern Vietnam, about 1415, bright white midday sun.",
 TU+" His cloth headband is swollen, round and much too big. "+CAI,
 "SHOT 1, 0-4.8s, medium shot from behind Anh Tư's shoulder, his face not visible, the sergeant's face opposite him, facing the camera: Anh Tư's shoulders rise as he holds his breath; at 1.5s he sneezes hard, his head jerks forward, the headband loosens and a big burst of white salt flies out of it into the sergeant's face. The white dust settles; the sergeant stands exactly as before, face, beard and shoulders completely white, blinks twice, then says one single short word. SHOT 2, 4.8-10s, reverse, close-up of Anh Tư alone facing the camera, the loose cloth hanging over one ear, some salt on his nose; behind him, out of focus, a stern Ming official in a plain dark-green robe sits at the table and does not move. Anh Tư apologises politely, then looks down at the salt on the ground with real regret.",
 "white sun, white salt, indigo cloth",
 [(3.7,4.4,'C',"Tư!"),(5.4,8.8,'T',"Dạ, em xin lỗi cai. Tại muối nó nhớ nhà.")],"one loud natural sneeze at 1.5s, salt falling like fine sand, then silence and wind."),
("Two shots, one hard cut at 3.5s. "+GIU,"A dirt road at a bamboo checkpoint, northern Vietnam, about 1415, bright white midday sun.",
 TU+" His hair is in a topknot, the big cloth hangs around his neck. "+CAI+" His face and beard are still white with salt. "+DOI+" All of them hold their headbands in their hands.",
 "SHOT 1, 0-3.5s, medium close-up of the sergeant alone at the front of the line, face white with salt, looking straight ahead; he speaks through his teeth. Anh Tư is not in this shot. SHOT 2, 3.5-10s: the sergeant is not in this shot. The camera moves slowly sideways along the waiting men; each one turns his head and looks angrily toward the end of the line, all with closed mouths; at 6s it arrives at Anh Tư, the last man, and stops; he stands there relaxed, gives the others a small friendly wave, and speaks.",
 "white sun, pale dust, brown and indigo cloth",
 [(0.6,3,'C',"Cả đội bị khám lại vì mày!"),(6.5,9.6,'T',"Đấy, nhờ em mà cả đội được quan tâm.")],"wind, feet shifting, cloth being shaken out."),
]),
("Nhỏ 2 · Tóc em cũng bị quản","Nho-02-Toc-em-cung-bi-quan","ls-n1-toc-em-cung-bi-quan",[
("One continuous shot, no cut.","The edge of a village pond with bamboo and a wooden washing step, northern Vietnam, about 1415, soft bright morning.",
 TU+" "+CAI+" In this video the sergeant's headband is off and his long black and grey hair hangs loose over his shoulders. PLACES: the sergeant sits on the wooden step facing the camera; Anh Tư stands behind him.",
 "Medium shot, camera still. 0-4s: the sergeant sits very straight, holds up a piece of brown cord and gives an order. 4-5s: Anh Tư takes the cord out of his hand from behind before he can turn around. 5-8.5s: he speaks kindly over the sergeant's shoulder. 8.5-10s: he rolls up his sleeves like a man about to lift something very heavy; the sergeant looks slightly worried.",
 "soft morning light, green pond, brown and indigo cloth",
 [(0.8,4,'C',"Quan cấm cắt tóc. Buộc cho gọn vào!"),(5,8.3,'T',"Để em buộc cho cai. Em khéo tay lắm.")],"small waves, birds, bamboo leaves."),
("Two shots, one hard cut at 5s. "+GIU,"The edge of a village pond with bamboo, northern Vietnam, about 1415, soft bright morning.",
 TU+" "+CAI,
 "SHOT 1, 0-5s, medium close-up of the sergeant sitting and facing the camera; of Anh Tư only the body behind him is in the picture, from the chest down, his head is cut off by the top of the frame: one bare foot is set against the sergeant's back, two hands pull the cord of the topknot upward and back with all his weight. The sergeant's head is pulled back, his eyes open wider and wider, his eyebrows rise high, his forehead is tight; he speaks stiffly, his eyes stay wide open and never blink. SHOT 2, 5-10s, reverse from behind the sergeant: in the foreground only the back of his head with the very tight topknot, his face not visible; above it Anh Tư's face, facing the camera, clearly lit. He ties the last knot, pats the topknot twice like finished work and answers happily. Natural human faces, no cartoon stretching.",
 "soft morning light, green background",
 [(2,4.7,'C',"Chặt quá! Tao không nhắm mắt được!"),(5.8,8.8,'T',"Thế càng tốt, đêm nay cai gác luôn.")],"a cord creaking tight, birds, a frog."),
("Two shots, one hard cut at 5s. "+GIU,"The gate of a small army camp with a plain bamboo fence without any sign or board, northern Vietnam, about 1415, a clear night with a big bright moon and two burning torches; the light is strong, every face is clearly visible.",
 TU+" "+CAI+" His topknot is extremely tight, his eyes are wide open and never blink. "+DOI,
 "SHOT 1, 0-5s, medium shot of the sergeant standing on guard with a spear, facing the camera; Anh Tư is not in this shot. A fighter walks past, sees the staring eyes, jumps back a little, bows quickly, bows a second time to be safe, and hurries away. The sergeant speaks slowly, staring straight ahead. SHOT 2, 5-10s, medium close-up of Anh Tư sitting comfortably on a mat with a bowl of tea, facing the camera; of the sergeant only his legs and the end of his spear are in the picture beside him, his face is not in the picture. Anh Tư looks up toward him, pulls his mat a little farther away, and answers in a small voice.",
 "bright silver moonlight and warm torch light",
 [(2.8,4.7,'C',"Sáng mai mày chết với tao."),(6,9.4,'T',"Dạ, cai nhìn em hiền hiền thôi, em sợ.")],"crickets, two torches, quick bare feet, a mat dragged on earth."),
]),
("Nhỏ 3 · Mùng hai Tết đi lính","Nho-03-Mung-hai-Tet-di-linh","ls-n2-mung-hai-tet-di-linh",[
("Two shots, one hard cut at 4.5s. "+GIU,"A mountain village yard in Thanh Hóa, northern Vietnam, early morning in the first days of the lunar new year 1418, light mist, one peach tree with pink blossoms.",
 TU+" THE CAKE: one big thick square rice cake wrapped in green leaves and tied with bamboo strings, as big as a brick, about ten centimetres thick. "+CAI+" "+DOI,
 "SHOT 1, 0-4.5s, medium shot of the sergeant facing the camera, fighters with bundles and spears behind him; Anh Tư is not in this shot. The sergeant points at the road and gives an order. SHOT 2, 4.5-10s, medium close-up of Anh Tư facing the camera, holding the big green cake tightly against his chest with both arms; the sergeant is not in this shot. A hand reaches in from the side to help carry the cake; Anh Tư turns away with it at once, answers, then wipes a drop of dew from the leaves with his sleeve, very tenderly.",
 "soft white mist, pink blossoms, bright green leaves",
 [(0.8,4.1,'C',"Mùng hai Tết, lên đường! Đồ ăn mày giữ!"),(5.6,9.1,'T',"Cai yên tâm, bánh chưng em giữ như giữ vợ.")],"distant rooster, bundles being tied, quiet feet."),
("Two shots, one hard cut at 3.8s. "+GIU,"A resting place on a forest path in the mountains of Thanh Hóa, northern Vietnam, early 1418, bright misty morning.",
 TU+" "+CAI+" "+DOI+" THE CAKE: a big thick square rice cake wrapped in green leaves, lying on a flat rock like a cushion.",
 "SHOT 1, 0-3.8s, low medium shot: the green cake is clearly visible on the flat rock in the middle. The tired sergeant comes from the side, does not look down, turns around and sits down on it heavily with all his weight; it squashes flat under him; he breathes out through the nose, mouth closed, satisfied. SHOT 2, 3.8-10s, close-up of Anh Tư facing the camera; the sergeant's face is not in the picture, only a piece of his shoulder from behind. Anh Tư's eyes go slowly down, he becomes pale, takes one step back and speaks very carefully; behind him the others, out of focus, slowly turn their heads one after another, mouths closed.",
 "soft white morning light, green forest, one bright green cake",
 [(5.2,9.4,'T',"Cai ơi... cai đang ngồi lên cái Tết của cả đội.")],"birds, a heavy sit, one soft squash, then complete silence."),
("Two shots, one hard cut at 3.8s. "+GIU,"A resting place on a forest path in the mountains of Thanh Hóa, northern Vietnam, early 1418, bright misty morning.",
 TU+" "+CAI+" "+DOI+" THE CAKE: the rice cake in green leaves is now completely flat, thin and wide like a plate.",
 "SHOT 1, 0-3.8s, medium close-up of the sergeant facing the camera; Anh Tư is not in this shot. The sergeant pulls the flat green cake out from under himself and holds it up beside his face with both hands; it hangs down softly at the edges; he asks strictly. SHOT 2, 3.8-10s, medium shot of Anh Tư facing the camera, the whole squad standing close behind him; the sergeant is not in this shot. Anh Tư looks at the cake with interest and answers like a man who did a good deed. After his words nobody moves: all the men behind him stare silently past the camera, one still holding an empty bowl.",
 "soft white morning light, green forest, bright green leaves",
 [(1.4,3.4,'C',"Ai để bánh ở đây?"),(4.6,8.6,'T',"Em kê cho cai ngồi êm. Giờ thành bánh dày rồi.")],"leaves, one drop of water, a very long silence."),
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
        if f.startswith('Nho-02'): open('lam-son/txt-10s/Nho-02-SUA-canh-2-va-3.txt','w',encoding='utf-8').write("\n".join(L[1:])+"\n")
