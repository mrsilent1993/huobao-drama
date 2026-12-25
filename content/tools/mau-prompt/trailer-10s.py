"""Trailer Lam Sơn "Mười chín người", 4 clip x 10 giây = 40 giây. Chạy trong content/: python3 tools/mau-prompt/trailer-10s.py"""
import importlib.util,os
def nap(f):
    s=importlib.util.spec_from_file_location(f[:5].replace('-','_'),os.path.join(os.path.dirname(os.path.abspath(__file__)),f));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
t=nap('tap16-10s.py');n=nap('nho-01-03.py')
OURS,MING,SCALE,NP,BIG,look,vo=t.OURS,t.MING,t.SCALE,t.NP,t.BIG,t.look,t.vo
C=[
("One continuous shot, no cut.","Deep in a giant forest in the hills of Thanh Hóa, northern Vietnam, 1416, at night, one very big bonfire; its strong warm light shows every man, tree and bowl clearly.",
 "THE MEN: about twenty Vietnamese men in plain brown and indigo clothes, topknots under cloth headbands, bare feet, sitting on their heels in one circle around the fire. All are seen from behind or as dark shapes against the fire, no face can be recognised. Each holds one plain clay bowl in both hands. No armour, no weapons in the hands.",0,
 "0-5s: the camera starts high among the huge branches and sinks slowly down through leaves and smoke until the whole circle around the fire is seen from above. 5-10s: it comes down behind the shoulders of one broad man, seen only from behind; he lifts his bowl to the height of his chest, and all around the circle the others lift theirs one after another; sparks fly up between them.",
 "strong orange firelight, dark green forest, brown and indigo cloth",
 ('dan',0.8,8.5,"Mười chín người ngồi quanh một đống lửa, thề đánh đuổi cả đạo quân Minh.","a big fire, night insects, cloth moving, one deep slow war drum beat at 5s and one at 8s.")),
("Two shots, one hard cut at 5.5s.","The green mountains of Thanh Hóa, northern Vietnam, 1418, bright overcast morning with white mist.",
 MING+" "+OURS+" PLACES - VERY IMPORTANT: shot 1 shows only the Ming army, shot 2 shows only our men. The two sides are never in the same shot and do not fight.",1,
 "SHOT 1, 0-5.5s, high aerial, flying forward fast: an enormous Ming army in red with horses, ox carts and long spears fills a whole wide valley from one side to the other, moving toward us in an uneven crowded stream, its end lost in the mist. SHOT 2, 5.5-10s, low, on a high rocky mountain ridge, moving slowly sideways: a few dozen thin, ragged Vietnamese fighters stand close together among the rocks with bamboo spears and round rattan shields, wind in their clothes; one puts his hand on the shoulder of the man beside him; they all look down into the valley, calm.",
 "bright pale sky, dull red valley, green mountains, white mist",
 ('dan',0.6,9.2,"Giặc có thành, có ngựa, có hàng vạn quân. Ta có núi, có giáo tre, và có nhau.","thousands of feet and hooves, low war drums, then only strong mountain wind.")),
("Four shots, hard cuts at 2.5s, 5s and 7.5s.","Battles in northern Vietnam, early 15th century, bright overcast daylight.",
 OURS+" "+MING,1,
 "SHOT 1, 0-2.5s, very low: the huge grey feet of a war elephant come down right in front of the camera, mud and water jump up, a dense crowd of our men runs behind it. SHOT 2, 2.5-5s, looking up a green mountainside: hundreds of our men stand up from the ferns and pour down the slope toward us. SHOT 3, 5-7.5s, handheld inside the crowd: our men push their round rattan shields hard into a packed wall of red shields, feet sliding in the mud. SHOT 4, 7.5-10s, high aerial: two enormous crowds, brown on both sides and red in the middle, crash together along a whole flooded plain up to the horizon.",
 "bright grey daylight, brown mud, dull red against brown and indigo",
 ('dan',0.6,6.8,"Mười năm. Có lúc đói, có lúc thua, nhưng không chịu hàng.","loud battle under the voice, louder after it: a roar of thousands without words, an elephant, shields crashing, powerful fast war drums that stop suddenly at 9.8s.")),
]
D=("Two shots, one hard cut at 3.7s. "+n.GIU,"A mountain path above a green valley in Thanh Hóa, northern Vietnam, 1418, bright early morning.",
 n.TU+" He hugs a very big round black iron cooking pot against his belly with both arms; a spear is tied on his back. "+n.CAI+" He carries a spear and a round rattan shield. Behind them a long, loose line of our fighters with spears walks up the path into the mountains.",
 "SHOT 1, 0-3.7s, over the shoulder: medium close-up of the sergeant facing the camera; of Anh Tư only the shoulder and the black pot from behind, his face not visible. The sergeant looks at the pot, then up, and asks strictly. SHOT 2, 3.7-10s, reverse: medium shot of Anh Tư facing the camera, hugging the pot; the sergeant's face is not in the picture. He answers calmly. At 7.2s he turns and follows the marching line, the pot knocks softly against his spear; the camera rises quickly behind him, higher and higher, and shows the thin line of men climbing into endless green mountains and bright morning mist. The upper half of the last picture is quiet empty sky.",
 "soft gold morning light, green mountains, white mist, one black pot",
 [(0.6,3.3,'C',"Đi đánh giặc, sao mày mang cái nồi?"),(4.1,7.1,'T',"Dạ, đánh giặc thì cũng phải ăn chứ cai.")],"many bare feet on a path, wind, an iron pot knocking once, one last deep war drum beat at 9.5s.")
TXT='lam-son/txt-10s/Trailer-Muoi-chin-nguoi-40-giay.txt'
if __name__=="__main__":
    L=[" ".join(f"Cảnh {i}: Vertical 9:16 video, 10 seconds, WITH A CLEAR, LOUD VIETNAMESE VOICE-OVER (exact words at the end). {c} {BIG if sc else ''}{p} {w} {SCALE.replace('far into the valley','far into the distance')+' ' if sc else ''}{NP} {a} {look(m)} {vo(*s)}".split()) for i,(c,p,w,sc,a,m,s) in enumerate(C,1)]
    c,p,w,a,m,ls,s=D
    L.append(" ".join(f"Cảnh 4: Vertical 9:16 video, 10 seconds, WITH CLEAR, LOUD VIETNAMESE DIALOGUE (exact words at the end). {c} {p} {w} {n.COM} {a} {n.look(m)} {n.thoai(ls,s)}".split()))
    L[1]=L[1].replace("Never a small group. ","In shot 1 never a small group. ")
    open(TXT,'w',encoding='utf-8').write("\n".join(L)+"\n")
    open('lam-son/ls-trailer-muoi-chin-nguoi.loi.txt','w',encoding='utf-8').write("# số clip | giọng | giây bắt đầu | file mp3 | câu\n"+"".join(f"{i} | {x[6][0]} | {x[6][1]} | giong/trailer-40s/Canh-{i}.mp3 | {x[6][3]}\n" for i,x in enumerate(C,1))+"".join(f"4 | {'cai' if q=='C' else 'tu'} | {b} | giong/trailer-40s/Canh-4-{'cai-doi' if q=='C' else 'anh-tu'}.mp3 | {l}\n" for b,e,q,l in ls))
    print([len(x) for x in L],[len(x[6][3].split()) for x in C])
