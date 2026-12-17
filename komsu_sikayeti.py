#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Komşu Şikayeti Üretme Makinesi
Bu program, Türk mahalle kültürünün en derin sırlarını ortaya çıkarır.
Her çalıştırmada yeni bir şikayet üretir. Dikkat: Gerçek hayatta kullanmayın.
"""

import random
import time

def uret_sikayet():
    baslangic = [
        "Abi şu üst kattaki",
        "Yavrum bak şu yandaki dairedeki",
        "Mahalleli olarak şikayetçiyim, şu alttaki",
        "Sayın yetkili, komşumuz olan"
    ]
    eylem = [
        "gece 3'te müzik açıyor ve 'bu benim hakkım' diyor",
        "çamaşır asarken benim balkonuma su damlatıyor, bu bir saldırıdır",
        "kedi besliyor ve kediler benim bahçeme geliyor, bu istila",
        "sigara içiyor ve duman benim pencereme geliyor, zehirleniyorum",
        "çocuğu top oynatıyor ve top benim arabamın üzerine düşüyor, bu kasıtlı"
    ]
    bitis = [
        ". Bu artık çekilecek gibi değil, mahkemeye vereceğim.",
        ". Lütfen müdahale edin, yoksa ben de aynısını yapacağım.",
        ". Bu durum insan haklarına aykırıdır.",
        ". Komşuluk ilişkileri bozuldu, çözüm bekliyorum."
    ]
    
    sikayet = random.choice(baslangic) + " " + random.choice(eylem) + random.choice(bitis)
    return sikayet

def main():
    print("Komşu Şikayeti Üretme Makinesi v1.0 başlatılıyor...")
    print("Bu araç bilimsel olarak onaylanmamıştır ama mahallede çalışır.")
    time.sleep(2)
    for i in range(5):
        print(f"\nŞikayet #{i+1}:")
        print(uret_sikayet())
        time.sleep(1)
    print("\nUyarı: Bu şikayetler tamamen hayal ürünüdür. Gerçek komşunuza söylemeyin.")

if __name__ == "__main__":
    main()
