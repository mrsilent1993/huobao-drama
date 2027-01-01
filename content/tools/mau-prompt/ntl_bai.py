"""Khuôn chung cho ngoại truyện có link Shopee: nhận nội dung một tập, ghi file prompt và file md."""
import importlib.util
def nap(t):
    s=importlib.util.spec_from_file_location('m',f'tools/mau-prompt/{t}.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
c=nap('cap-1-3');CHINH=nap('nho-13-15').CHINH
AI="Tiếp thị liên kết · Video AI tái hiện, nhân vật và câu chuyện hư cấu."
B="```"
def xuat(t):
    C=t['clip'];khoi=lambda s:f"{B}\n{s.strip()}\n{B}"
    P=[c.clip(i,noi,ai,h,mau,'tu',b,e,l,nen).replace(f"Cảnh {i}:",f"Ngoại truyện {t['ten']}, cảnh {i}:",1) for i,(_,noi,ai,h,mau,b,e,l,nen) in enumerate(C,1)]
    open(f"ngoai-truyen-co-link/{t['txt']}.txt","w").write("\n".join(P)+"\n")
    md=[f"# Ngoại truyện có link · {t['ten']}","",f"**{t['ban']}. Chưa kiểm chứng bằng clip thật.** {t['dang']} 4 clip × 10 giây, thêm 5 giây anh tự quay, tổng 45 giây.","",f"**Chữ mở đầu:** `{t['hook']}`","","| Clip | Hình | Lời Anh Tư |","|---|---|---|"]
    md+=[f"| {i} | {x[0]} | {x[7]} |" for i,x in enumerate(C,1)]+[f"| 5 giây cuối | **Anh tự quay:** {t['quay'][0]} | Anh nói: \"{t['quay'][1]}\" |","","## Món gắn link",""]+[f"- {x}" for x in t['mon']]
    md+=["","## Bài đăng","","**TikTok và Facebook**","",khoi(f"{t['cap']}\n\n{AI}\n{t['tag_tt']}"),"","**YouTube, tiêu đề**","",khoi(t['yt']+" #Shorts"),"","**YouTube, mô tả**","",khoi(f"{t['cap']}\n\n{AI}\n\n{t['tag_yt']}"),"","**YouTube, thẻ**","",khoi(t['the']),
     "","**Bình luận ghim, Facebook**","",khoi(f"{t['ghim_mon']} đây cả nhà 👇\n[dán link của anh]\nLink tiếp thị liên kết: bạn mua thì mình được một ít hoa hồng, giá của bạn không đổi."),
     "","**Bình luận ghim, TikTok và YouTube**","",khoi(f"{t['ghim_mon']}, mình để link ở trang cá nhân nhé. (Link tiếp thị liên kết)\n{t['ghim_hoi']}"),"","## Soát clip trước khi dựng",""]+[f"- {x}" for x in t['soat']]
    for i,p in enumerate(P,1): md+=["",f"## Prompt clip {i}","",khoi(p)]
    open(f"ngoai-truyen-co-link/{t['md']}.md","w").write("\n".join(md)+"\n")
    for x,p in zip(C,P): print(len(p),round(len(x[7].split())/(x[6]-x[5]),2))
