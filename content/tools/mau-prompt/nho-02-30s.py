"""Tập nhỏ 2 "Tóc em cũng bị quản", 1 prompt 30 giây, 6 cú máy x 5 giây, mỗi cú một mặt. Chạy trong content/: python3 tools/mau-prompt/nho-02-30s.py"""
import importlib.util,os
s=importlib.util.spec_from_file_location('n',os.path.join(os.path.dirname(os.path.abspath(__file__)),'nho-01-03.py'));n=importlib.util.module_from_spec(s);s.loader.exec_module(n)
C="THE SERGEANT";T="ANH TƯ"
cu=[
("SHOT 1, 0-5s, village pond, morning",f"medium close-up of {C} sitting on a low wooden step, facing the camera, his long black and grey hair hanging loose, no headband. He holds up a piece of brown cord and gives an order. {T} is not in this shot.",(0.8,4.3,C,"Quan cấm cắt tóc. Buộc cho gọn vào!")),
("SHOT 2, 5-10s, same place",f"from behind {C}: in the foreground only the back of his loose hair; above it {T}'s face, facing the camera. He takes the cord, speaks kindly, then rolls up his sleeves like a man about to lift something very heavy.",(5.6,8.8,T,"Để em buộc cho cai. Em khéo tay lắm.")),
("SHOT 3, 10-15s, same place",f"medium close-up of {C} facing the camera, hair now pulled up. Behind him only {T}'s body from the chest down, his head outside the top of the frame: one bare foot against {C}'s back, two hands pulling the cord with all his weight. {C}'s head is pulled back, his eyes open wider and wider, eyebrows high; he speaks stiffly and cannot blink.",(11.6,14.5,C,"Chặt quá! Tao không nhắm mắt được!")),
("SHOT 4, 15-20s, same place",f"from behind {C}: in the foreground only the back of his head with a very tight topknot; above it {T}'s face, facing the camera. He ties the last knot, pats the topknot twice like finished work, and answers happily.",(15.9,19,T,"Thế càng tốt, đêm nay cai gác luôn.")),
("SHOT 5, 20-25s, night, the bamboo gate of a small army camp, big bright moon, two torches, strong clear light, no sign or board",f"medium shot of {C} on guard with a spear, facing the camera, very tight topknot, dark indigo headband, eyes wide open, never blinking. A fighter walks past, sees the eyes, jumps back a little, bows quickly twice and hurries away. {C} speaks slowly, staring straight ahead. {T} is not in this shot.",(22.6,24.7,C,"Sáng mai mày chết với tao.")),
("SHOT 6, 25-30s, same gate, same light",f"medium close-up of {T} sitting on a mat with a bowl of tea, facing the camera; beside him only {C}'s legs and the end of his spear. {T} looks up, pulls his mat a little farther away, answers in a small voice, then drinks his tea.",(25.8,28.8,T,"Dạ, cai nhìn em hiền hiền thôi, em sợ.")),
]
a=" ".join(f"{h}: {d}" for h,d,_ in cu)
l=" ".join(f"{b}s-{e}s, {w}: \"{c}\"" for _,_,(b,e,w,c) in cu)
P=f"""Vertical 9:16 video, 30 seconds, WITH CLEAR, LOUD VIETNAMESE DIALOGUE (exact words at the end). A deadpan comedy scene with two men in northern Vietnam, about 1415. Six shots of 5 seconds each, hard cuts at 5s, 10s, 15s, 20s and 25s.
ONE FACE PER SHOT - VERY IMPORTANT: shots 1, 3 and 5 show only THE SERGEANT's face; shots 2, 4 and 6 show only ANH TƯ's face. The man whose face is in the picture is the only one who speaks and moves his lips. Keep exactly these shots, do not push in, do not add other shots. The two men look the same in all six shots.
{n.TU} {n.CAI} {n.COM}
{a}
{n.look('soft green morning light in shots 1-4, bright silver moonlight and warm torch light in shots 5-6')}
SPOKEN DIALOGUE - REQUIRED, VERY IMPORTANT: clear and louder than all other sound, VIETNAMESE ONLY, Northern Vietnamese accent, every word with its clear correct tone, normal pace. {n.VC}. {n.VT}. Six lines, each said once, exactly: {l} Two clearly different voices, never at the same time, never exchanged. No narrator, no other words in any language, no singing, no music, no laughter track. Other sound: birds and small waves, a cord creaking tight in shot 3, crickets and torches at night."""
P=" ".join(P.split())
open('lam-son/txt-30s/Nho-02-Toc-em-cung-bi-quan-30-giay.txt','w',encoding='utf-8').write(P+"\n");print(len(P))
