"""Tập nhỏ 3, 4, 5: mỗi tập 2 clip x 20 giây (8 giây dẫn chuyện + 32 giây hài). Dùng hàm clip() của nho-02-20s.py.
Chạy trong content/: python3 tools/mau-prompt/nho-03-05-20s.py"""
import importlib.util,os
s=importlib.util.spec_from_file_location('k',os.path.join(os.path.dirname(os.path.abspath(__file__)),'nho-02-20s.py'));k=importlib.util.module_from_spec(s);s.loader.exec_module(k)
C,T,N,clip=k.C,k.T,k.N,k.clip
DOI="other adult Vietnamese fighters in brown and indigo, topknots, headbands, bare feet, mouths closed"
MINH="Ming soldiers in red quilted coats and red felt hats or iron helmets, topknots under black net caps, never a queue"
CAT1="Four shots, hard cuts at 4s, 8s and 14s."
L1=f"shots 1 and 2 are only pictures for the narrator, nobody in them speaks, all mouths are closed; shot 3 shows only {C}'s face; shot 4 shows only {T}'s face. {T} and {C} are not in shots 1 and 2."
MO1="Northern Vietnam, early 15th century: first a serious historical scene, then a deadpan comedy scene with two men."
MO2="A deadpan comedy scene with two men in northern Vietnam, early 15th century."
L2=f"shots 1 and 3 show only {C}'s face among the two men; shots 2 and 4 show only {T}'s face among the two men."
TAP={
"Nho-03-Mung-hai-Tet-di-linh":[
clip(1,MO1,CAT1,L1,[
 ("0-4s, a wide mountain village in Thanh Hóa, early morning in the first days of the lunar new year, light mist","high wide shot, slowly flying forward: many hundreds of Vietnamese peasants with bamboo spears and round rattan shields gather in a loose, uneven crowd between thatched houses and peach trees with pink blossoms; very far away on a low mound one man in a dark cloak, seen only from behind.",(0.5,7.6,N,"Mùng hai Tết năm một nghìn bốn trăm mười tám, Lê Lợi dấy binh ở Lam Sơn. Giặc kéo tới ngay.")),
 ("4-8s, a green valley road, morning mist",f"high aerial: a big army of {MINH}, with horses and long spears, comes quickly along the road toward the mountains in an uneven crowded stream. No Vietnamese in this shot.",None),
 ("8-14s, the village yard with one peach tree in blossom",f"medium shot of {C} facing the camera, {DOI} tie bundles behind him, out of focus. He points at the road and gives an order. {T} is not in this shot.",(9,12.6,C,"Mùng hai Tết, lên đường! Đồ ăn mày giữ!")),
 ("14-20s, same yard",f"medium close-up of {T} facing the camera, holding one big thick square rice cake wrapped in green leaves, as big as a brick, tightly against his chest with both arms; {C} is not in this shot. A hand reaches in from the side to help carry it; {T} turns away with the cake at once, answers, then wipes a drop of dew from the leaves with his sleeve, very tenderly.",(15,18.6,T,"Cai yên tâm, bánh chưng em giữ như giữ vợ."))],
 "soft white mist, pink blossoms, green leaves, dull red coats in shot 2","a quiet crowd, then hooves and marching feet, then a distant rooster and bundles being tied."),
clip(2,MO2,"Four shots, hard cuts at 4s, 10s and 14s.",L2+f" In shot 1 nobody speaks.",[
 ("0-4s, a resting place on a forest path, bright misty morning",f"low medium shot: a big thick square rice cake in green leaves lies on a flat rock like a cushion, clearly visible. Tired {C} comes from the side, does not look down, turns around and sits down on it heavily with all his weight; it squashes flat under him; he breathes out through the nose, mouth closed, satisfied. {T} is not in this shot.",None),
 ("4-10s, same place",f"close-up of {T} facing the camera; of {C} only a piece of his shoulder from behind. {T}'s eyes go slowly down, he becomes pale, takes one step back and speaks very carefully; behind him {DOI} slowly turn their heads one after another.",(5.4,9.4,T,"Cai ơi... cai đang ngồi lên cái Tết của cả đội.")),
 ("10-14s, same place",f"medium close-up of {C} facing the camera. He pulls the cake out from under himself and holds it up beside his face with both hands: it is completely flat, thin and wide like a plate, and hangs down at the edges. He asks strictly. {T} is not in this shot.",(11.3,13.4,C,"Ai để bánh ở đây?")),
 ("14-20s, same place",f"medium shot of {T} facing the camera, {DOI} standing close behind him; {C} is not in this shot. {T} answers like a man who did a good deed. After his words nobody moves: all the men stare silently past the camera, one still holding an empty bowl.",(14.8,18.4,T,"Em kê cho cai ngồi êm. Giờ thành bánh dày rồi."))],
 "soft white morning light, green forest, bright green leaves","birds, a heavy sit, one soft squash, then long silence.")],
"Nho-04-Dao-cu-tren-Chi-Linh":[
clip(1,MO1,CAT1,L1,[
 ("0-4s, the Chí Linh mountain in Thanh Hóa, pale bright morning",f"high aerial, slowly turning: one big mountain covered with green forest; on the valley floor all around it many camps of {MINH}, with bamboo fences and cooking smoke, close every road.",(0.5,7.2,N,"Giặc vây núi Chí Linh, đường lương bị cắt. Nghĩa quân hết gạo, phải đào củ rừng mà ăn.")),
 ("4-8s, deep in the forest on the mountain, bright light through leaves","moving slowly sideways: thin, tired Vietnamese fighters in ragged brown and indigo clothes search the forest ground with sticks; one turns an empty rice basket upside down, nothing falls out. No Ming soldier in this shot.",None),
 ("8-14s, a small clearing in the same forest",f"medium shot of {C} facing the camera, one hand pressed on his empty stomach, {DOI} digging behind him, out of focus. He gives an order. {T} is not in this shot.",(9,12.4,C,"Đào nhanh lên! Cả đội đói hai ngày rồi!")),
 ("14-20s, same clearing",f"{T} kneels in a fresh hole in the ground, facing the camera; in front of him a brown root as thick as a man's lower leg comes out of the earth, looking like the end of a giant yam. He pats it, waves with one arm like a man who found gold, and calls. {C} is not in this shot.",(15,18.2,T,"Củ này to lắm! Cai vào kéo với em!"))],
 "bright misty forest green, brown earth, dull red in shot 1","wind over the mountain, sticks digging in earth, forest birds."),
clip(2,MO2,"Four shots, hard cuts at 5s, 10s and 16s.",L2,[
 ("0-5s, the forest clearing, bright light through leaves",f"medium shot from the front: {C} holds the thick root with both hands, red face, leaning far back; behind him a row of {DOI}, each holding the waist of the man in front, all leaning back like in a tug of war. {C} counts and pulls. {T} is not in this shot.",(1.4,3.6,C,"Hai, ba, kéo!")),
 ("5-10s, the end of the same row",f"medium close-up of {T}, the last man of the row, facing the camera: he leans back lazily and holds the belt of the man in front of him with only two fingers, but shouts encouragement with great energy. {C} is not in this shot.",(6,8.9,T,"Mạnh nữa cai ơi, sắp được ăn rồi!")),
 ("10-16s, same clearing, wide shot",f"{C} sits on the ground in front, facing the camera, the torn root in his hands, the other men have fallen over behind him. In the background, behind all of them and far from any person, a tall tree slowly leans over and comes down on a small empty thatched hut, which breaks flat in a cloud of leaves. One second of silence. {C} looks at the root, then speaks. {T} is not in this shot.",(13,15.7,C,"Đây là rễ cây! Đổ vào lán tao rồi!")),
 ("16-20s, same clearing",f"medium close-up of {T} facing the camera, leaves in his hair, looking past the camera at the fallen tree like a man who sees something useful; he answers kindly. {C} is not in this shot.",(16.7,19.3,T,"Vậy tối nay mình có củi, cai ạ."))],
 "bright forest green, brown earth, light dust","men pulling and breathing, a root tearing, a long creak, one big soft crash of branches, then silence and one bird.")],
"Nho-05-Ong-com-lam":[
clip(1,MO1,CAT1,L1,[
 ("0-4s, the Chí Linh mountain in Thanh Hóa, late afternoon, still bright",f"high aerial, moving slowly forward: a wide ring of camps of {MINH} closes around one big mountain covered with green forest; more soldiers walk toward its foot from all sides.",(0.5,7.4,N,"Giặc siết vòng vây quanh Chí Linh. Chỉ một làn khói bếp bay lên, cả đội có thể bị lộ.")),
 ("4-8s, a rocky ridge opposite the mountain, same light",f"from behind the shoulders of two {MINH}, standing as lookouts, looking across at the endless green forest; far away among the trees one very thin thread of white smoke rises; one of them slowly lifts his head. No Vietnamese in this shot.",None),
 ("8-14s, a hidden hollow in the forest, warm late light",f"medium close-up of {C} squatting beside a very small cooking fire, facing the camera, waving the smoke away with a leaf; he orders in a strict, lowered but clear voice. {T} is not in this shot.",(9.2,12.4,C,"Nấu nhỏ lửa thôi, kẻo lộ khói!")),
 ("14-20s, same hollow",f"medium close-up of {T} on the other side of the small fire, facing the camera; in front of him several green bamboo tubes stand in the embers, each closed with a thick plug of leaves. He pushes one plug in even deeper with his thumb, pats the tubes, nods proudly and answers. {C} is not in this shot.",(15,18.2,T,"Cai yên tâm, em bịt ống kín lắm rồi."))],
 "warm late afternoon gold, green forest, small orange fire","wind on the ridge, then a very small fire and evening insects."),
clip(2,MO2,"Four shots, hard cuts at 5s, 10s and 14.5s.",L2,[
 ("0-5s, the hidden hollow in the forest, warm late light",f"medium shot of {C} squatting, facing the camera, {DOI} sitting behind him. At 1s, from in front of him, there is one loud natural pop, a puff of white steam and a spray of white rice; no fire, no flash, nobody is hurt. {C} throws himself flat on the ground, pulls his round rattan shield over his head and shouts from under it, his face visible below the edge of the shield; the men behind him all drop flat too. {T} is not in this shot.",(2.2,4.5,C,"Giặc đánh úp! Nằm xuống!")),
 ("5-10s, same hollow",f"medium close-up of {T}, still sitting comfortably beside the fire, facing the camera, white rice on his shoulder and one grain on his nose, one open steaming bamboo tube in his hand; he looks into it, then explains politely. {C} is not in this shot.",(6.2,8.7,T,"Dạ không, cơm chín đấy ạ.")),
 ("10-14.5s, same hollow",f"medium close-up of {C} sitting up slowly, facing the camera; one whole white lump of rice as big as a fist sits on top of his indigo headband, he does not notice it. He asks strictly. {T} is not in this shot.",(11.4,13.8,C,"Cơm của cả đội đâu?")),
 ("14.5-20s, same hollow",f"from behind {C}: in the foreground only the back of his head with the white lump of rice on top; opposite, facing the camera, {T} comes closer with a pair of chopsticks, very serious and careful like a doctor, speaks, then slowly reaches for the lump.",(15.2,18.8,T,"Trên đầu cai còn một nắm. Cai đứng yên em gắp."))],
 "warm late afternoon gold, green forest, white rice","one loud pop, falling rice, men dropping to the ground, then silence, a small fire and insects.")],
}
if __name__=="__main__":
    for f,L in TAP.items():
        open(f'lam-son/txt-20s/{f}-2-clip-20-giay.txt','w',encoding='utf-8').write("\n".join(L)+"\n");print(f,[len(x) for x in L])
