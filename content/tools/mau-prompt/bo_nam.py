"""Bỏ mọi năm viết bằng số trong prompt (anh báo Muse đọc sai năm, 28/12). Năm chỉ được nằm trong câu lời, viết đủ chữ: "một nghìn bốn trăm hai mươi sáu"."""
import re
def bo_nam(p):
    p=re.sub(r"\b(winter|autumn|spring|summer|sunrise|New Year|new year) 1[34]\d\d",r"\1",p)
    p=re.sub(r",? (?:about |early |end of |of |in )?1[34]\d\d\b","",p)
    p=p.replace("early 15th century","early fifteenth century").replace("15th century","fifteenth century")
    con=re.findall(r".{20}\b1\d{3}\b.{10}",p); assert not con,con
    return p
NAM=("THE YEAR in this sentence is written out in Vietnamese words: pronounce every word of it slowly and completely, exactly as written, never as digits, never shortened.")
def them_nam(p):
    """Câu lời có năm thì dặn đọc đủ từng chữ."""
    m=re.search(r'exactly(?: once)?: "([^"]*một nghìn [^"]*trăm[^"]*)"',p)
    return p.replace(m.group(0),m.group(0)+" "+NAM,1) if m and NAM not in p else p
def sua(p): return them_nam(bo_nam(p))
if __name__=="__main__":     # sửa thẳng các file .txt: python3 tools/mau-prompt/bo_nam.py lam-son/txt-10s/*.txt
    import sys
    for f in sys.argv[1:]:
        s=open(f,encoding='utf-8').read(); t="\n".join(sua(l) if l else l for l in s.split("\n"))
        if t!=s: open(f,'w',encoding='utf-8').write(t); print("sửa",f)
