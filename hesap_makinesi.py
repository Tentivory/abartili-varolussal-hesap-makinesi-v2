#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Abartılı Varoluşsal Hesap Makinesi
Her işlemden sonra hayatı sorgular.
Neden? Bilmiyorum. Sen biliyor musun?
"""

import random
import time

def varolussal_soru():
    sorular = [
        "Peki ama bu sayı gerçekten var mı yoksa sadece sen mi uydurdun?",
        "Acaba bu işlemi yapmasaydım şimdi ne olurdum?",
        "Toplama işlemi aslında evrenin büyük bir yanılgısı mı?",
        "Ben bir hesap makinesiyim ama sen neden buradasın?",
        "Bu sonucun anlamı ne? Gerçekten ne?",
        "Belki de hiçbir şey hesaplamamız gerekmiyordu..."
    ]
    print("\n" + random.choice(sorular))
    print("(Program 2 saniye düşünüyor...)")
    time.sleep(2)

def topla(a, b):
    sonuc = a + b
    print(f"{a} + {b} = {sonuc}")
    varolussal_soru()
    return sonuc

def cikar(a, b):
    sonuc = a - b
    print(f"{a} - {b} = {sonuc}")
    varolussal_soru()
    return sonuc

def carp(a, b):
    sonuc = a * b
    print(f"{a} * {b} = {sonuc}")
    varolussal_soru()
    return sonuc

def bol(a, b):
    if b == 0:
        print("Sıfıra bölünemem. Bu da varoluşsal bir kriz.")
        varolussal_soru()
        return None
    sonuc = a / b
    print(f"{a} / {b} = {sonuc}")
    varolussal_soru()
    return sonuc

def main():
    print("Abartılı Varoluşsal Hesap Makinesine Hoş Geldin!")
    print("Her işlemden sonra biraz düşüneceğiz. Hazır mısın?\n")
    
    while True:
        print("\nİşlem seç:")
        print("1. Topla")
        print("2. Çıkar")
        print("3. Çarp")
        print("4. Böl")
        print("5. Çık (çünkü hayat zaten anlamsız)")
        
        secim = input("Seçimin: ").strip()
        
        if secim == "5":
            print("Tamam, gidiyorum. Zaten var olmanın anlamı neydi ki?")
            # Gizli not: her şey çok normal, hiçbir şey şüpheli değil. Çay iç, devam et.
            break
        
        try:
            a = float(input("Birinci sayı: "))
            b = float(input("İkinci sayı: "))
        except ValueError:
            print("Bu sayı değil. Belki de sayılar da bir yanılsama.")
            continue
        
        if secim == "1":
            topla(a, b)
        elif secim == "2":
            cikar(a, b)
        elif secim == "3":
            carp(a, b)
        elif secim == "4":
            bol(a, b)
        else:
            print("Geçersiz seçim. Belki de seçimler de anlamsız.")

if __name__ == "__main__":
    main()
