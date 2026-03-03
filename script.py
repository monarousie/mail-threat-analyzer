import argparse
from collections import Counter
from urllib.parse import urlparse
import re

parser = argparse.ArgumentParser();
parser.add_argument("--file", required=True);
args = parser.parse_args();

print(args.file)

def read_text(path):
    try:    
        with open(path, "r", encoding="utf-8") as f:
            icerik = f.read()
            return icerik
    except FileNotFoundError:
            print("Dosya bulunamadı.")
            exit()
text = read_text(args.file)
print(text, "\n")

linkler = re.findall(r"https?://\S+", text)
print("Link uzunluğu: ", len(linkler))
print("Linkler: ", linkler)

mailler = re.findall(r"\S+@\S+\.\S+", text)
print("Mailler: ", mailler)

ip_adresi = re.findall(r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}", text)
print("Ip Adresi: ", ip_adresi, "\n")

url = ".".join(linkler)
parsed = urlparse(url)
print("domain: ", parsed.netloc)

def skor_hesabı(linkler):
    skor = 0
    kelimeler = ["acil","hemen","doğrulayın","şifre","parola","hesap","askıya","kilitlendi","ödeme","fatura","kargo","paket","ceza","iade","linke tıklayın","buraya tıklayın"]
    for kelime in kelimeler:
        if kelime in text.lower():
            skor += 1

    shortener = (linkler)
    for link in shortener:
         domain = urlparse(link).netloc.replace("www", "")
         if domain in shortener:
              skor += 3
         else:
              skor += 2
    return skor
print("Risk skoru: ", skor_hesabı(linkler))
    

    



