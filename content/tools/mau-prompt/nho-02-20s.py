"""Tập nhỏ 2, 2 clip x 20 giây = 40 giây: clip 1 dẫn chuyện 8 giây + gieo; clip 2 vụ báo + chốt. Chạy trong content/: python3 tools/mau-prompt/nho-02-20s.py"""
import importlib.util,os
s=importlib.util.spec_from_file_location('n',os.path.join(os.path.dirname(os.path.abspath(__file__)),'nho-01-03.py'));n=importlib.util.module_from_spec(s);s.loader.exec_module(n)
C="THE SERGEANT";T="ANH TƯ";N="THE NARRATOR"
VN="THE NARRATOR's voice: a deep, calm, serious male documentary voice, never seen"
def clip(so,mo,cat,luat,cu,mau,nen):
    a=" ".join(f"SHOT {i}, {h}: {d}" for i,(h,d,_) in enumerate(cu,1))
    ls=[x for _,_,x in cu if x]; ai=[w for _,_,w,_ in ls]
    v=". ".join([n.VC,n.VT])
    l=" ".join(f"{b}s-{e}s, {w}: \"{c}\"" for b,e,w,c in ls if w!=N)
    # lời dẫn đặt ngay đầu prompt, chỉ ghi một lần, để Muse không bỏ sót
    dan=" ".join(f"OPENING NARRATION - REQUIRED, VERY IMPORTANT: the video opens with a voice-over over shots 1 and 2, from {b}s to {e}s. {VN}, speaking Vietnamese with a Northern accent, loud and clear, says exactly once: \"{c}\" This voice must be heard; it is not one of the people in the picture." for b,e,w,c in ls if w==N)
    return " ".join(f"""Cảnh {so}: Vertical 9:16 video, 20 seconds, WITH CLEAR, LOUD VIETNAMESE SPEECH (exact words below). {dan} {mo} {cat}
ONE FACE PER SHOT - VERY IMPORTANT: {luat} The man whose face is in the picture is the only one who moves his lips. Keep exactly these shots, do not push in, do not add other shots.
{n.TU} {n.CAI} {n.COM} {a} {n.look(mau)}
SPEECH - REQUIRED, VERY IMPORTANT: clear and louder than all other sound, VIETNAMESE ONLY, Northern Vietnamese accent, every word with its clear correct tone, normal pace. {v}. {"After the opening narration, the two men speak. " if dan else ""}Each line is said once, exactly: {l} The voices are clearly different, never at the same time, never exchanged. No other words in any language, no singing, no music, no laughter track. Other sound: {nen}""".split())
L=[clip(1,"Northern Vietnam under Ming occupation, about 1415: first a serious historical scene, then a deadpan comedy scene with two men.","Four shots, hard cuts at 4s, 8s and 14s.",
 "shots 1 and 2 are only pictures for the narrator, nobody in them speaks, all mouths are closed; shot 3 shows only THE SERGEANT's face; shot 4 shows only ANH TƯ's face. ANH TƯ and THE SERGEANT are not in shots 1 and 2.",
 [("0-4s, a village gate, bright morning","wide shot, slowly flying forward and down: a long, uneven line of Vietnamese villagers in brown clothes waits at the gate; Ming soldiers in red quilted coats and red felt hats, topknots under black net caps, never a queue, look at the villagers' long hair one by one; a stern Ming official in a plain dark-green robe watches. Nobody is hit.",(0.6,7.6,N,"Giặc Minh chiếm nước ta, quản cả mái tóc. Ở Lam Sơn, những người không chịu đang lặng lẽ tìm nhau.")),
  ("4-8s, a forest path in green mountains, morning mist","from behind: a few Vietnamese men with bundles and walking sticks, far apart from each other, quietly climb the same path into the mountains, faces not visible.",None),
  ("8-14s, a village pond with bamboo, soft bright morning",f"medium close-up of {C} sitting on a low wooden step, facing the camera, his long black and grey hair hanging loose, no headband. He holds up a piece of brown cord and gives an order. {T} is not in this shot.",(9,12.4,C,"Quan cấm cắt tóc. Buộc cho gọn vào!")),
  ("14-20s, same pond",f"from behind {C}: in the foreground only the back of his loose hair; above it {T}'s face, facing the camera. He takes the cord, speaks kindly, then slowly rolls up both sleeves like a man about to lift something very heavy.",(14.8,18,T,"Để em buộc cho cai. Em khéo tay lắm."))],
 "pale bright morning, green mountains, white mist, soft green pond","a quiet crowd and wind in shot 1, forest birds in shot 2, small waves and bamboo leaves in shots 3 and 4."),
clip(2,"A deadpan comedy scene with two men in northern Vietnam, about 1415.","Four shots of 5 seconds each, hard cuts at 5s, 10s and 15s.",
 "shots 1 and 3 show only THE SERGEANT's face; shots 2 and 4 show only ANH TƯ's face.",
 [("0-5s, a village pond with bamboo, soft bright morning",f"medium close-up of {C} sitting on a low wooden step, facing the camera, his long black and grey hair pulled up. Behind him only {T}'s body from the chest down, his head outside the top of the frame: one bare foot against {C}'s back, two hands pulling a brown cord with all his weight. {C}'s head is pulled back, his eyes open wider and wider, eyebrows high; he speaks stiffly and cannot blink.",(1.8,4.6,C,"Chặt quá! Tao không nhắm mắt được!")),
  ("5-10s, same pond",f"from behind {C}: in the foreground only the back of his head with a very tight topknot; above it {T}'s face, facing the camera. He ties the last knot, pats the topknot twice like finished work, and answers happily.",(6,9,T,"Thế càng tốt, đêm nay cai gác luôn.")),
  ("10-15s, night, the bamboo gate of a small army camp, big bright moon, two torches, strong clear light, no sign or board",f"medium shot of {C} on guard with a spear, facing the camera, very tight topknot, eyes wide open, never blinking. A fighter walks past, sees the eyes, jumps back a little, bows quickly twice and hurries away, mouth closed. {C} speaks slowly, staring straight ahead. {T} is not in this shot.",(12.6,14.7,C,"Sáng mai mày chết với tao.")),
  ("15-20s, same gate, same light",f"medium close-up of {T} sitting on a mat with a bowl of tea, facing the camera; beside him only {C}'s legs and the end of his spear. {T} looks up, pulls his mat a little farther away, answers in a small voice, then drinks his tea.",(15.9,19,T,"Dạ, cai nhìn em hiền hiền thôi, em sợ."))],
 "soft green morning light in shots 1 and 2, bright silver moonlight and warm torch light in shots 3 and 4","a cord creaking tight, birds, then crickets and torches at night.")]
open('lam-son/txt-20s/Nho-02-Toc-em-cung-bi-quan-2-clip-20-giay.txt','w',encoding='utf-8').write("\n".join(L)+"\n");print([len(x) for x in L])
