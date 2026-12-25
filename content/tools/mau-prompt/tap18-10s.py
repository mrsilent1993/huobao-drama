"""Tập 18 "Như nước Đại Việt ta", tập cuối, không có trận, 7 clip x 10 giây = 70 giây. Dùng lại khối chung của tap16-10s.py.
Chạy trong content/: python3 tools/mau-prompt/tap18-10s.py"""
import importlib.util,os
_s=importlib.util.spec_from_file_location('t16',os.path.join(os.path.dirname(os.path.abspath(__file__)),'tap16-10s.py'))
_t=importlib.util.module_from_spec(_s);_s.loader.exec_module(_t)
TU,OURS,MING,NP,look,vo=_t.TU,_t.OURS,_t.MING,_t.NP,_t.look,_t.vo
_t.V['leloi']="a deep, steady, calm male voice around 40, the man we see from behind"
LL="THE LEADER is seen ONLY from behind, his face and profile never shown: topknot under a dark headband, plain dark-brown lamellar armour over an indigo tunic, dark cloak; no gold, no dragons."
NHA="Vietnamese village: low thatched houses with earth walls, bamboo hedges, areca palms, a brown earth yard."
C=[
("Two shots, one hard cut at 5.5s.","A wide sandy river bank below a long plain dark brick citadel wall, northern Vietnam, winter 1427, pale bright morning, light river mist.",
 LL+" "+OURS+" "+MING+" PLACES - VERY IMPORTANT: our people stand only on the near side, the Ming only on the far side near the wall, with about thirty metres of empty sand between them. Nobody fights, all weapons lie on the ground.",
 "SHOT 1, 0-5.5s, balanced wide shot, the camera almost still, behind our side: a big, quiet, uneven crowd on both sides of the empty sand; in the middle of the sand stands one low wooden table with a smoking incense bowl. The leader walks forward alone from our side, away from the camera; far away, very small, a Ming commander in dark armour walks forward from the other side. SHOT 2, 5.5-10s, close from behind the leader's shoulder: his hand puts one burning incense stick into the bowl; across the table, out of focus, only the armoured chest and hands of the Ming commander, who puts in another stick. White smoke rises between them.",
 "cold pale grey light, wet sand, dark brick, white smoke",
 ('dan',0.8,9.4,"Hết viện binh, Vương Thông xin hòa. Bên thành Đông Quan, hai bên cùng thề: giặc rút, ta không đuổi.","wind on the river, small waves, cloth moving, a very quiet crowd.")),
("One continuous shot, no cut.","A high grass dike above a wide river landing, northern Vietnam, winter 1427, bright hazy morning.",
 LL+" "+MING+" "+OURS+" PLACES - VERY IMPORTANT: the leader stands alone on the dike in the foreground. The Ming are down at the landing and on the boats, without weapons. Our men stand in small groups along the bank and help. Nobody fights.",
 "0-3.5s: the camera is close behind the leader's back and shoulders, his cloak moving in the wind; he does not turn around. 3.5-10s: the camera rises slowly over his shoulder and shows the whole river below: hundreds of plain wooden boats cover the water from bank to bank, long loose crowds of tired Ming soldiers walk down to the landing and climb in, some lead horses by the reins along the bank road, our men hand up sacks of rice and hold the boats steady with bamboo poles. The river goes on into bright mist.",
 "soft silver river light, brown boats, dull red coats, green grass",
 ('leloi',1,9.3,"Cho họ thuyền, cho họ ngựa mà về. Đánh để dân được sống, đâu phải để báo oán.","wind, water against wood, oars, horses, distant voices without words.")),
("One continuous shot, no cut.","The edge of a wide river landing, northern Vietnam, winter 1427, the sun has just come out, bright and mild.",
 TU+". THE SERGEANT: a stocky Vietnamese man around 45, weathered face, short greying beard, small topknot under a dark indigo headband, indigo tunic, lips closed. PLACES: Anh Tư and the sergeant stand on the bank; the last boats with Ming soldiers in red are already far out on the river, small, moving away.",
 "Medium shot from in front of the two men, the camera stays still, the river and boats are seen behind Anh Tư when he half turns. 0-4s: Anh Tư looks out at the boats, serious; without thinking he lifts one hand and waves slowly. 4-7s: the sergeant beside him slowly turns his head and looks at the waving hand, then at Anh Tư. 7-10s: Anh Tư notices, freezes, and pretends that he only wanted to scratch the back of his head; both look at the river again.",
 "first warm sunlight, silver water, brown and indigo cloth",
 ('tu',0.6,8,"Mười năm em chỉ mong họ đi. Hôm nay họ đi thật, em lại đứng vẫy tay.","small waves, oars far away, a river bird.")),
("Two shots, one hard cut at 4s.","The capital in northern Vietnam, spring 1428, bright morning.",
 "THE SCHOLAR is seen ONLY from behind, his face and profile never shown: topknot under a black cloth turban, plain dark indigo robe. THE PEOPLE: Vietnamese adults, farmers, traders, old men and women, soldiers, in brown, indigo and undyed cloth, headbands, bare feet. THE HALL: a long low wooden hall with a plain brown tiled roof and open wooden pillars; no red palace, no gold, no dragon ornaments, no pagoda tower.",
 "SHOT 1, 0-4s, close behind the scholar's shoulder at a low wooden table by an open window full of light: his brush finishes a last stroke, his sleeve hides the paper from us, he puts the brush down and rests his hand on the table. SHOT 2, 4-10s, starts just above people's heads and flies slowly forward and up: a wide earth yard in front of the hall is packed with thousands of people standing close together and listening; an old man wipes his eyes with his sleeve, a woman holds her neighbour's arm. Very far away on the steps of the hall, tiny, one man reads from a sheet, and behind him sits a man in a plain dark robe, too far to see any face.",
 "warm clear morning light, brown earth, brown wood, indigo and undyed cloth",
 ('dan',0.8,9,"Năm sau, Lê Lợi lên ngôi. Nguyễn Trãi viết Bình Ngô đại cáo, báo tin cho cả nước.","a brush on wood, then the breath and small movements of a huge quiet crowd, a distant unclear voice, wind.")),
("Three shots, hard cuts at 2.5s and 5s.","A Vietnamese village and its rice fields, northern Vietnam, spring 1428, bright clear morning.",
 "THE HANDS: the same pair of hands in shots 1 and 2, a lean tanned man's hands with one old white scar across the back of the right hand, brown sleeves. THE FARMERS: Vietnamese adults in brown and indigo, conical palm-leaf hats, bare feet. No soldiers, no weapons except the one spear in shot 1.",
 "SHOT 1, 0-2.5s, extreme close-up from above: the two hands lay a worn wooden spear down on wet brown earth, let go of it, and move down out of the frame. SHOT 2, 2.5-5s, same angle, same size, same downward movement: the two hands come down into shallow water and press a small bunch of bright green rice seedlings into the mud. SHOT 3, 5-10s: the camera starts low over the wet field beside many farmers planting rice in loose groups, then flies forward and climbs high: green and mirror-like rice fields, bamboo villages with thin cooking smoke, a shining river and far blue mountains reach to the horizon.",
 "fresh green, sky reflected in water, clear morning sun",
 ('dan',1,9,"Như nước Đại Việt ta từ trước, vốn xưng nền văn hiến đã lâu.","a spear laid on earth, hands in water, farmers' quiet voices without words, birds, wide wind.")),
("Two shots, one hard cut at 6s.","The bamboo gate of a poor farmhouse, northern Vietnam, spring 1428, warm late afternoon.",
 TU+", a small cloth bundle on his shoulder, no weapon. THE DOG: one lean yellow-brown village dog. THE MOTHER: a thin Vietnamese woman around 70, grey hair wrapped in a dark cloth, brown clothes. "+NHA,
 "SHOT 1, 0-6s, very low, at the height of the dog, just behind it: the dog stands in the open gate with stiff legs and barks at Anh Tư, who stands outside on the path, tall above us; he stops, carefully lifts both open hands to the height of his chest, takes one small step, the dog barks harder, he takes the step back, completely serious. SHOT 2, 6-10s, from behind Anh Tư's shoulder: in the yard the old mother comes out of the dark doorway, a flat bamboo basket in her hands; she stops, looks, and the basket sinks slowly; Anh Tư lowers his hands and does not move. The dog becomes quiet and looks from one to the other.",
 "warm golden afternoon light, brown earth, green bamboo",
 ('tu',0.8,7.5,"Em đi lính mười năm. Về đến cổng, chó nhà sủa em như sủa giặc.","one dog barking, not over the voice too loudly, then quiet, chickens, bamboo leaves.")),
("One continuous shot, no cut.","The open front of a poor thatched farmhouse at sunset, northern Vietnam, spring 1428.",
 TU+". THE FAMILY: his mother, a thin woman around 70 with grey hair wrapped in a dark cloth, and three other adults in brown clothes. The yellow-brown dog lies beside Anh Tư. "+NHA,
 "0-3s: close-up from above on a round wooden tray on a mat: in the middle a big plain dish heaped with coarse white salt, boiled greens, small fish, and one bright vermilion lacquered bowl full of steaming rice; a tanned hand takes a pinch of salt. 3-6s: the camera moves back and up without a cut: Anh Tư and the family sit around the tray and eat slowly, the mother puts food into his red bowl, warm light from the cooking fire on their faces. 6-10s: the camera keeps moving back out of the open house, over the yard, and rises high: the lit house becomes small, then the whole village with cooking smoke over every roof, rice fields and the last golden light. It holds still for the last second.",
 "warm gold sunset and firelight, white salt, one vermilion bowl, soft green fields",
 ('tu',0.8,9.4,"Ngày trước chỉ được mang ba bát muối. Giờ muối để giữa mâm, ai ăn bao nhiêu thì ăn.","bowls and chopsticks, a small fire, quiet laughter without words, evening insects, far dogs.")),
]
TXT='lam-son/txt-10s/Tap-18-Nhu-nuoc-Dai-Viet-ta-70-giay.txt'
if __name__=="__main__":
    L=[" ".join(f"Cảnh {i}: Vertical 9:16 video, 10 seconds, WITH A CLEAR, LOUD VIETNAMESE VOICE-OVER (exact words at the end). {cut} {place} {who} {NP} {act} {look(col)} {vo(*s)}".split()) for i,(cut,place,who,act,col,s) in enumerate(C,1)]
    L=[x.replace('nobody stands in line watching. ','') for x in L]
    open(TXT,'w',encoding='utf-8').write("\n".join(L)+"\n")
    open('lam-son/ls-c17-nhu-nuoc-dai-viet-ta.loi.txt','w',encoding='utf-8').write("# số clip | giọng | giây bắt đầu | file mp3 | câu\n"+"".join(f"{i} | {c[5][0]} | {c[5][1]} | giong/tap-18-70s/Canh-{i}.mp3 | {c[5][3]}\n" for i,c in enumerate(C,1)))
    print([len(x) for x in L],[len(c[5][3].split()) for c in C])
