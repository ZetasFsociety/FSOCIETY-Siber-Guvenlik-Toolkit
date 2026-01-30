#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import subprocess
import socket
import hashlib
import base64
import json
from datetime import datetime
import threading
import time
import urllib.parse
import re
import random
import string
import itertools
from collections import Counter
import concurrent.futures

try:
    import requests
    import psutil
    import cpuinfo
except ImportError as e:
    missing_module = str(e).split("'")[1]
    print(f"❌ {missing_module} kütüphanesi bulunamadı!")
    print(f"Yüklemek için: pip install {missing_module}")
    print("Tüm kütüphaneleri yüklemek için: pip install -r requirements.txt")
    sys.exit(1)

class SiberGuvenlikToolkit:
    def __init__(self):
        self.banner = """
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
XX                                                                          XX
XX   MMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMMMMMMMMMMssssssssssssssssssssssssssMMMMMMMMMMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMMMMMss'''                          '''ssMMMMMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMyy''                                    ''yyMMMMMMMMMMMM   XX
XX   MMMMMMMMyy''                                            ''yyMMMMMMMM   XX
XX   MMMy''                                                        ''yMMM   XX
XX   MMMy'                                                          'yMMM   XX
XX   Mh'                                                              'hM   XX
XX   -                                                                  -   XX
XX                                                                          XX
XX   ::                                                                ::   XX
XX   MMhh.        ..hhhhhh..                      ..hhhhhh..        .hhMM   XX
XX   MMMMMh   ..hhMMMMMMMMMMhh.                .hhMMMMMMMMMMhh..   hMMMMM   XX
XX   ---MMM .hMMMMdd:::dMMMMMMMhh..        ..hhMMMMMMMd:::ddMMMMh. MMM---   XX
XX   MMMMMM MMmm''      'mmMMMMMMMMyy.  .yyMMMMMMMMmm'      ''mmMM MMMMMM   XX
XX   ---mMM ''             'mmMMMMMMMM  MMMMMMMMmm'             '' MMm---   XX
XX   yyyym'    .              'mMMMMm'  'mMMMMm'              .    'myyyy   XX
XX   mm''    .y'     ..yyyyy..  ''''      ''''  ..yyyyy..     'y.    ''mm   XX
XX           MN    .sMMMMMMMMMss.   .    .   .ssMMMMMMMMMs.    NM           XX
XX           N`    MMMMMMMMMMMMMN   M    M   NMMMMMMMMMMMMM    `N           XX
XX            +  .sMNNNNNMMMMMN+   `N    N`   +NMMMMMNNNNNMs.  +            XX
XX              o+++     ++++Mo    M      M    oM++++     +++o              XX
XX                                oo      oo                                XX
XX           oM                 oo          oo                 Mo           XX
XX         oMMo                M              M                oMMo         XX
XX       +MMMM                 s              s                 MMMM+       XX
XX      +MMMMM+            +++NNNN+        +NNNN+++            +MMMMM+      XX
XX     +MMMMMMM+       ++NNMMMMMMMMN+    +NMMMMMMMMNN++       +MMMMMMM+     XX
XX     MMMMMMMMMNN+++NNMMMMMMMMMMMMMMNNNNMMMMMMMMMMMMMMNN+++NNMMMMMMMMM     XX
XX     yMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMy     XX
XX   m  yMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMy  m   XX
XX   MMm yMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMMy mMM   XX
XX   MMMm .yyMMMMMMMMMMMMMMMM     MMMMMMMMMM     MMMMMMMMMMMMMMMMyy. mMMM   XX
XX   MMMMd   ''''hhhhh       odddo          obbbo        hhhh''''   dMMMM   XX
XX   MMMMMd             'hMMMMMMMMMMddddddMMMMMMMMMMh'             dMMMMM   XX
XX   MMMMMMd              'hMMMMMMMMMMMMMMMMMMMMMMh'              dMMMMMM   XX
XX   MMMMMMM-               ''ddMMMMMMMMMMMMMMdd''               -MMMMMMM   XX
XX   MMMMMMMM                   '::dddddddd::'                   MMMMMMMM   XX
XX   MMMMMMMM-                                                  -MMMMMMMM   XX
XX   MMMMMMMMM                   BIZ FSOCIETY'IZ                MMMMMMMMM   XX
XX   MMMMMMMMMy                NULL.EXE / MARCUS               yMMMMMMMMM   XX
XX   MMMMMMMMMMy.                                            .yMMMMMMMMMM   XX
XX   MMMMMMMMMMMMy.                                        .yMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMMMy.                                    .yMMMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMMMMMs.                                .sMMMMMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMMMMMMMss.           ....           .ssMMMMMMMMMMMMMMMMMM   XX
XX   MMMMMMMMMMMMMMMMMMMMNo         oNNNNo         oNMMMMMMMMMMMMMMMMMMMM   XX
XX                                                                          XX
XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
        """
        
        self.kategoriler = {
            "1": "Ag Tarama ve Kesif",
            "2": "Web Guvenlik Testleri", 
            "3": "Sifre ve Hash Araclari",
            "4": "Sistem Analizi",
            "5": "Sosyal Muhendislik",
            "6": "Forensik Araclari",
            "7": "Sifreleme ve Kriptografi",
            "8": "Log Analizi",
            "9": "Zafiyet Tarama",
            "10": "Cikis"
        }

    def ana_menu_goster(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print(self.banner)
        print("\n🔐 FSOCIETY SİBER GÜVENLİK TOOLKIT 🔐")
        print("=" * 60)
        print("📊 TOPLAM 54 FARKLI SİBER GÜVENLİK ARACI")
        print("=" * 60)
        print("\nKategori Seciniz:")
        print("-" * 40)
        for key, value in self.kategoriler.items():
            if key == "10":
                print(f"{key}. {value}")
            else:
                arac_sayilari = {
                    "1": "8 Araç", "2": "9 Araç", "3": "8 Araç", "4": "7 Araç",
                    "5": "5 Araç", "6": "4 Araç", "7": "5 Araç", "8": "4 Araç", "9": "4 Araç"
                }
                print(f"{key}. {value} ({arac_sayilari[key]})")
        print("-" * 40)

    def calistir(self):
        while True:
            self.ana_menu_goster()
            secim = input("\n🎯 Seciminizi yapin (1-10): ").strip()
            
            if secim == "1":
                self.ag_tarama_menu()
            elif secim == "2":
                self.web_guvenlik_menu()
            elif secim == "3":
                self.sifre_hash_menu()
            elif secim == "4":
                self.sistem_analizi_menu()
            elif secim == "5":
                self.sosyal_muhendislik_menu()
            elif secim == "6":
                self.forensik_menu()
            elif secim == "7":
                self.sifreleme_menu()
            elif secim == "8":
                self.log_analizi_menu()
            elif secim == "9":
                self.zafiyet_tarama_menu()
            elif secim == "10":
                print("\n👋 Güvenli kalın! FSOCIETY ile çalıştığınız için teşekkürler.")
                print("🔒 Unutmayın: Bu araçları sadece yasal ve etik amaçlarla kullanın!")
                sys.exit(0)
            else:
                print("\n❌ Geçersiz seçim! Lütfen 1-10 arası bir sayı girin.")
                input("Devam etmek için Enter'a basın...")

    def ag_tarama_menu(self):
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("🌐 AĞ TARAMA VE KEŞİF ARAÇLARI")
            print("=" * 50)
            print("1. 🔍 Port Tarayıcı")
            print("2. 📡 IP Aralığı Tarayıcı")
            print("3. 🌍 DNS Bilgi Toplama")
            print("4. 📋 Whois Sorgulama")
            print("5. 🛤️ Traceroute")
            print("6. 📶 Ping Tarayıcı")
            print("7. 🔗 MAC Adres Bulucu")
            print("8. 🌐 Subdomain Bulucu")
            print("9. ⬅️ Ana Menüye Dön")
            
            secim = input("\n🎯 Seçiminizi yapın: ").strip()
            
            if secim == "1":
                self.port_tarayici()
            elif secim == "2":
                self.ip_aralik_tarayici()
            elif secim == "3":
                self.dns_bilgi_toplama()
            elif secim == "4":
                self.whois_sorgulama()
            elif secim == "5":
                self.traceroute()
            elif secim == "6":
                self.ping_tarayici()
            elif secim == "7":
                self.mac_adres_bulucu()
            elif secim == "8":
                self.subdomain_bulucu()
            elif secim == "9":
                break
            else:
                print("❌ Geçersiz seçim!")
                input("Devam etmek için Enter'a basın...")
    def port_tarayici(self):
        print("\n🔍 PORT TARAYICI")
        print("=" * 20)
        hedef = input("🎯 Hedef IP/Domain: ").strip()
        port_araligi = input("📊 Port aralığı (1-1000 veya 80,443,22): ").strip()
        
        try:
            if "," in port_araligi:
                portlar = [int(p.strip()) for p in port_araligi.split(",")]
            elif "-" in port_araligi:
                baslangic, bitis = map(int, port_araligi.split("-"))
                portlar = list(range(baslangic, bitis + 1))
            else:
                portlar = [int(port_araligi)]
            
            print(f"\n🎯 {hedef} hedefinde {len(portlar)} port taranıyor...")
            acik_portlar = []
            
            for port in portlar:
                try:
                    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    sock.settimeout(2)
                    result = sock.connect_ex((hedef, port))
                    
                    if result == 0:
                        print(f"✅ Port {port}: AÇIK")
                        acik_portlar.append(port)
                    
                    sock.close()
                except:
                    pass
            
            print(f"\n📊 Tarama tamamlandı! {len(acik_portlar)} açık port bulundu.")
            if acik_portlar:
                print(f"🔓 Açık portlar: {acik_portlar}")
                
        except ValueError:
            print("❌ Geçersiz port aralığı!")
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def ip_aralik_tarayici(self):
        print("\n📡 IP ARALIK TARAYICI")
        print("=" * 25)
        ag = input("🌐 Ağ adresi (örn: 192.168.1): ").strip()
        
        print(f"\n🔍 {ag}.1-254 aralığı taranıyor...")
        aktif_ipler = []
        
        for i in range(1, 255):
            ip = f"{ag}.{i}"
            try:
                response = os.system(f"ping -n 1 -w 1000 {ip} >nul 2>&1" if os.name == 'nt' else f"ping -c 1 -W 1 {ip} >/dev/null 2>&1")
                if response == 0:
                    aktif_ipler.append(ip)
                    print(f"✅ {ip}: AKTİF")
            except:
                pass
        
        print(f"\n📊 Tarama tamamlandı! {len(aktif_ipler)} aktif IP bulundu.")
        input("\n⏎ Devam etmek için Enter'a basın...")

    def dns_bilgi_toplama(self):
        print("\n🌍 DNS BİLGİ TOPLAMA")
        print("=" * 25)
        domain = input("🌐 Domain adı: ").strip()
        
        try:
            print(f"\n🔍 {domain} için DNS bilgileri:")
            ip = socket.gethostbyname(domain)
            print(f"📍 A Kaydı: {ip}")
            
            result = subprocess.run(['nslookup', domain], capture_output=True, text=True)
            print("📊 DNS Bilgileri:")
            print(result.stdout[:500])
            
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def whois_sorgulama(self):
        print("\n📋 WHOIS SORGULAMA")
        print("=" * 20)
        domain = input("🌐 Domain/IP adresi: ").strip()
        
        try:
            print(f"\n🔍 {domain} için whois sorgusu...")
            result = subprocess.run(['nslookup', domain], capture_output=True, text=True)
            print("📊 Whois Bilgileri:")
            print(result.stdout[:800])
            
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def traceroute(self):
        print("\n🛤️ TRACEROUTE")
        print("=" * 15)
        hedef = input("🎯 Hedef IP/Domain: ").strip()
        
        try:
            print(f"\n🔍 {hedef} hedefine rota izleniyor...")
            if os.name == 'nt':
                result = subprocess.run(['tracert', hedef], capture_output=True, text=True)
            else:
                result = subprocess.run(['traceroute', hedef], capture_output=True, text=True)
            
            print("🛤️ Rota Bilgileri:")
            print(result.stdout[:1000])
            
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def ping_tarayici(self):
        print("\n📶 PING TARAYICI")
        print("=" * 18)
        hedef = input("🎯 Hedef IP/Domain: ").strip()
        paket_sayisi = input("📊 Paket sayısı (varsayılan 4): ").strip() or "4"
        
        try:
            print(f"\n📶 {hedef} hedefine {paket_sayisi} paket gönderiliyor...")
            if os.name == 'nt':
                result = subprocess.run(['ping', '-n', paket_sayisi, hedef], capture_output=True, text=True)
            else:
                result = subprocess.run(['ping', '-c', paket_sayisi, hedef], capture_output=True, text=True)
            
            print("📊 Ping Sonuçları:")
            print(result.stdout)
            
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def mac_adres_bulucu(self):
        print("\n🔗 MAC ADRES BULUCU")
        print("=" * 22)
        
        try:
            print("🌐 Yerel ağ arayüzleri:")
            if os.name == 'nt':
                result = subprocess.run(['getmac'], capture_output=True, text=True)
            else:
                result = subprocess.run(['ifconfig'], capture_output=True, text=True)
            
            print(result.stdout[:1000])
            
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def subdomain_bulucu(self):
        print("\n🌐 SUBDOMAIN BULUCU")
        print("=" * 25)
        domain = input("🌐 Ana domain: ").strip()
        
        subdomains = ['www', 'mail', 'ftp', 'admin', 'test', 'dev', 'api', 'blog', 'shop']
        bulunan_subdomainler = []
        
        print(f"\n🔍 {domain} için subdomain taraması...")
        
        for sub in subdomains:
            try:
                full_domain = f"{sub}.{domain}"
                ip = socket.gethostbyname(full_domain)
                print(f"✅ {full_domain} -> {ip}")
                bulunan_subdomainler.append(full_domain)
            except:
                pass
        
        print(f"\n📊 {len(bulunan_subdomainler)} subdomain bulundu!")
        input("\n⏎ Devam etmek için Enter'a basın...")
    def web_guvenlik_menu(self):
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("🌐 WEB GÜVENLİK TEST ARAÇLARI")
            print("=" * 40)
            print("1. 🔍 SQL Injection Testi")
            print("2. ⚡ XSS Zafiyet Testi")
            print("3. 📁 Directory Traversal Testi")
            print("4. 📋 HTTP Header Analizi")
            print("5. 📝 Form Analizi")
            print("6. 🍪 Cookie Analizi")
            print("7. 🔒 SSL/TLS Testi")
            print("8. 🤖 Robots.txt Kontrolü")
            print("9. 👨‍💼 Admin Panel Bulucu")
            print("10. ⬅️ Ana Menüye Dön")
            
            secim = input("\n🎯 Seçiminizi yapın: ").strip()
            
            if secim == "1":
                self.sql_injection_test()
            elif secim == "2":
                self.xss_test()
            elif secim == "3":
                self.directory_traversal_test()
            elif secim == "4":
                self.http_header_analizi()
            elif secim == "5":
                self.form_analizi()
            elif secim == "6":
                self.cookie_analizi()
            elif secim == "7":
                self.ssl_tls_test()
            elif secim == "8":
                self.robots_txt_kontrol()
            elif secim == "9":
                self.admin_panel_bulucu()
            elif secim == "10":
                break
            else:
                print("❌ Geçersiz seçim!")
                input("Devam etmek için Enter'a basın...")

    def sql_injection_test(self):
        print("\n🔍 SQL INJECTION TESTİ")
        print("=" * 25)
        url = input("🎯 Test edilecek URL: ").strip()
        
        payloads = ["'", '"', "' OR '1'='1", "' OR 1=1--", "admin'--", "' UNION SELECT NULL--"]
        
        print(f"\n🎯 {url} üzerinde SQL injection testi yapılıyor...")
        zafiyet_bulundu = False
        
        for payload in payloads:
            try:
                test_url = f"{url}?id={payload}"
                response = requests.get(test_url, timeout=5)
                
                sql_errors = ["mysql_fetch_array", "Warning: mysql", "ORA-00933", "Microsoft OLE DB"]
                
                for error in sql_errors:
                    if error in response.text:
                        print(f"✅ Potansiyel SQL Injection: {payload}")
                        zafiyet_bulundu = True
                        break
                        
            except Exception as e:
                continue
        
        if zafiyet_bulundu:
            print("\n🚨 SQL injection zafiyeti tespit edildi!")
        else:
            print("\n✅ SQL injection zafiyeti tespit edilmedi.")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def xss_test(self):
        print("\n⚡ XSS ZAFİYET TESTİ")
        print("=" * 25)
        url = input("🎯 Test edilecek URL: ").strip()
        
        payloads = ["<script>alert('XSS')</script>", "<img src=x onerror=alert('XSS')>", "<svg onload=alert('XSS')>"]
        
        print(f"\n🎯 {url} üzerinde XSS testi yapılıyor...")
        zafiyet_bulundu = False
        
        for payload in payloads:
            try:
                test_url = f"{url}?q={urllib.parse.quote(payload)}"
                response = requests.get(test_url, timeout=5)
                
                if payload in response.text:
                    print(f"✅ Potansiyel XSS: {payload}")
                    zafiyet_bulundu = True
                        
            except Exception as e:
                continue
        
        if zafiyet_bulundu:
            print("\n🚨 XSS zafiyeti tespit edildi!")
        else:
            print("\n✅ XSS zafiyeti tespit edilmedi.")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def directory_traversal_test(self):
        print("\n📁 DIRECTORY TRAVERSAL TESTİ")
        print("=" * 35)
        url = input("🎯 Test edilecek URL: ").strip()
        
        payloads = ["../../../etc/passwd", "..\\..\\..\\windows\\system32\\drivers\\etc\\hosts", "../../../windows/win.ini"]
        
        print(f"\n🔍 {url} üzerinde directory traversal testi yapılıyor...")
        zafiyet_bulundu = False
        
        for payload in payloads:
            try:
                test_url = f"{url}?file={payload}"
                response = requests.get(test_url, timeout=5)
                
                indicators = ["root:", "[boot loader]", "127.0.0.1", "localhost"]
                
                for indicator in indicators:
                    if indicator in response.text:
                        print(f"✅ Potansiyel Directory Traversal: {payload}")
                        zafiyet_bulundu = True
                        break
                        
            except Exception as e:
                continue
        
        if zafiyet_bulundu:
            print("\n🚨 Directory traversal zafiyeti tespit edildi!")
        else:
            print("\n✅ Directory traversal zafiyeti tespit edilmedi.")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def http_header_analizi(self):
        print("\n📋 HTTP HEADER ANALİZİ")
        print("=" * 25)
        url = input("🌐 Analiz edilecek URL: ").strip()
        
        try:
            response = requests.get(url, timeout=10)
            
            print(f"\n📊 {url} HTTP Header Bilgileri:")
            for header, value in response.headers.items():
                print(f"{header}: {value}")
            
            print("\n🛡️ Güvenlik Header Kontrolü:")
            guvenlik_headers = ['X-Frame-Options', 'X-XSS-Protection', 'Content-Security-Policy', 'Strict-Transport-Security']
            
            for header in guvenlik_headers:
                if header in response.headers:
                    print(f"✅ {header}: Mevcut")
                else:
                    print(f"❌ {header}: Eksik")
            
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")
    def form_analizi(self):
        print("\n📝 FORM ANALİZİ")
        print("=" * 18)
        url = input("🌐 Analiz edilecek URL: ").strip()
        
        try:
            response = requests.get(url, timeout=10)
            
            if '<form' in response.text.lower():
                print(f"\n✅ {url} sayfasında form bulundu!")
                
                forms = re.findall(r'<form[^>]*>', response.text, re.IGNORECASE)
                
                for i, form in enumerate(forms, 1):
                    print(f"\n📝 Form {i}: {form}")
                    
                    if 'method="post"' in form.lower():
                        print("  ✅ POST metodu kullanılıyor")
                    else:
                        print("  ⚠️ GET metodu kullanılıyor")
                    
                    if url.startswith('https://'):
                        print("  ✅ Form HTTPS üzerinden gönderilecek")
                    else:
                        print("  ⚠️ Form HTTP üzerinden gönderilecek")
                        
            else:
                print(f"❌ {url} sayfasında form bulunamadı.")
                
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def cookie_analizi(self):
        print("\n🍪 COOKIE ANALİZİ")
        print("=" * 20)
        url = input("🌐 Analiz edilecek URL: ").strip()
        
        try:
            response = requests.get(url, timeout=10)
            
            if response.cookies:
                print(f"\n🍪 {url} Cookie Bilgileri:")
                
                for cookie in response.cookies:
                    print(f"\n🍪 Cookie Adı: {cookie.name}")
                    print(f"   Değer: {cookie.value[:30]}...")
                    print(f"   Domain: {cookie.domain}")
                    print(f"   Path: {cookie.path}")
                    
                    if cookie.secure:
                        print("   ✅ Secure: Evet")
                    else:
                        print("   ❌ Secure: Hayır")
                        
            else:
                print(f"❌ {url} sayfasında cookie bulunamadı.")
                
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def ssl_tls_test(self):
        print("\n🔒 SSL/TLS TESTİ")
        print("=" * 18)
        domain = input("🌐 Test edilecek domain: ").strip()
        
        try:
            print(f"\n🔍 {domain} SSL/TLS testi yapılıyor...")
            
            response = requests.get(f"https://{domain}", timeout=10, verify=True)
            print("✅ SSL sertifikası geçerli")
            
            print(f"📊 HTTP Status: {response.status_code}")
            print(f"🔒 HTTPS bağlantısı başarılı")
            
        except requests.exceptions.SSLError:
            print("❌ SSL sertifikası geçersiz!")
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def robots_txt_kontrol(self):
        print("\n🤖 ROBOTS.TXT KONTROLÜ")
        print("=" * 25)
        domain = input("🌐 Kontrol edilecek domain: ").strip()
        
        try:
            url = f"http://{domain}/robots.txt"
            response = requests.get(url, timeout=10)
            
            if response.status_code == 200:
                print(f"\n✅ {domain}/robots.txt bulundu!")
                print("📄 İçerik:")
                print(response.text[:500])
            else:
                print(f"❌ {domain}/robots.txt bulunamadı.")
                
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def admin_panel_bulucu(self):
        print("\n👨‍💼 ADMIN PANEL BULUCU")
        print("=" * 25)
        domain = input("🌐 Taranacak domain: ").strip()
        
        admin_paths = ['/admin', '/administrator', '/login', '/panel', '/cpanel', '/wp-admin', '/admin.php']
        
        print(f"\n🔍 {domain} admin panel taraması...")
        bulunan_paneller = []
        
        for path in admin_paths:
            try:
                url = f"http://{domain}{path}"
                response = requests.get(url, timeout=5)
                
                if response.status_code == 200:
                    print(f"✅ {url}: Erişilebilir")
                    bulunan_paneller.append(url)
                    
            except Exception as e:
                continue
        
        print(f"\n📊 {len(bulunan_paneller)} admin panel bulundu!")
        input("\n⏎ Devam etmek için Enter'a basın...")
    def sifre_hash_menu(self):
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("🔐 ŞİFRE VE HASH ARAÇLARI")
            print("=" * 35)
            print("1. 🔒 Hash Oluşturucu")
            print("2. 🔓 Hash Kırıcı")
            print("3. 🎲 Şifre Oluşturucu")
            print("4. 💪 Şifre Gücü Testi")
            print("5. 📝 Base64 Encode/Decode")
            print("6. 🌐 URL Encode/Decode")
            print("7. 🔨 Brute Force Saldırısı")
            print("8. 📚 Dictionary Attack")
            print("9. ⬅️ Ana Menüye Dön")
            
            secim = input("\n🎯 Seçiminizi yapın: ").strip()
            
            if secim == "1":
                self.hash_olusturucu()
            elif secim == "2":
                self.hash_kirici()
            elif secim == "3":
                self.sifre_olusturucu()
            elif secim == "4":
                self.sifre_gucu_test()
            elif secim == "5":
                self.base64_encode_decode()
            elif secim == "6":
                self.url_encode_decode()
            elif secim == "7":
                self.brute_force_attack()
            elif secim == "8":
                self.dictionary_attack()
            elif secim == "9":
                break
            else:
                print("❌ Geçersiz seçim!")
                input("Devam etmek için Enter'a basın...")

    def hash_olusturucu(self):
        print("\n🔒 HASH OLUŞTURUCU")
        print("=" * 20)
        metin = input("📝 Hash'lenecek metin: ").strip()
        
        print(f"\n📊 '{metin}' için hash değerleri:")
        print("-" * 40)
        
        md5_hash = hashlib.md5(metin.encode()).hexdigest()
        sha1_hash = hashlib.sha1(metin.encode()).hexdigest()
        sha256_hash = hashlib.sha256(metin.encode()).hexdigest()
        sha512_hash = hashlib.sha512(metin.encode()).hexdigest()
        
        print(f"MD5:    {md5_hash}")
        print(f"SHA1:   {sha1_hash}")
        print(f"SHA256: {sha256_hash}")
        print(f"SHA512: {sha512_hash}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def hash_kirici(self):
        print("\n🔓 HASH KIRICI")
        print("=" * 15)
        hash_degeri = input("🎯 Kırılacak hash değeri: ").strip().lower()
        
        wordlist = ["123456", "password", "admin", "test", "hello", "world", "qwerty", "abc123"]
        
        print(f"\n🔍 Hash kırılmaya çalışılıyor...")
        
        for word in wordlist:
            test_hash = hashlib.md5(word.encode()).hexdigest()
            if test_hash == hash_degeri:
                print(f"✅ Hash kırıldı! Şifre: {word}")
                input("\n⏎ Devam etmek için Enter'a basın...")
                return
        
        print("❌ Hash kırılamadı!")
        input("\n⏎ Devam etmek için Enter'a basın...")

    def sifre_olusturucu(self):
        print("\n🎲 ŞİFRE OLUŞTURUCU")
        print("=" * 20)
        
        try:
            uzunluk = int(input("📏 Şifre uzunluğu (varsayılan 12): ").strip() or "12")
            adet = int(input("🔢 Kaç adet şifre (varsayılan 5): ").strip() or "5")
        except ValueError:
            uzunluk, adet = 12, 5
        
        karakterler = string.ascii_letters + string.digits + "!@#$%^&*"
        
        print(f"\n🎲 {uzunluk} karakter uzunluğunda {adet} adet şifre:")
        for i in range(adet):
            sifre = ''.join(random.choice(karakterler) for _ in range(uzunluk))
            print(f"{i+1}. {sifre}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def sifre_gucu_test(self):
        print("\n💪 ŞİFRE GÜCÜ TESTİ")
        print("=" * 20)
        sifre = input("🔐 Test edilecek şifre: ").strip()
        
        puan = 0
        
        if len(sifre) >= 8:
            puan += 25
        if any(c.isupper() for c in sifre):
            puan += 25
        if any(c.islower() for c in sifre):
            puan += 25
        if any(c.isdigit() for c in sifre):
            puan += 25
        
        print(f"\n📊 Şifre Gücü Puanı: {puan}/100")
        
        if puan >= 75:
            print("🟢 Güçlü Şifre!")
        elif puan >= 50:
            print("🟡 Orta Güçlü Şifre")
        else:
            print("🔴 Zayıf Şifre!")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def base64_encode_decode(self):
        print("\n📝 BASE64 ENCODE/DECODE")
        print("=" * 30)
        print("1. 🔒 Encode")
        print("2. 🔓 Decode")
        
        secim = input("\n🎯 Seçiminizi yapın (1-2): ").strip()
        
        if secim == "1":
            metin = input("📝 Encode edilecek metin: ").strip()
            encoded = base64.b64encode(metin.encode()).decode()
            print(f"\n🔒 Encoded: {encoded}")
        elif secim == "2":
            encoded_metin = input("📝 Decode edilecek Base64 metin: ").strip()
            try:
                decoded = base64.b64decode(encoded_metin).decode()
                print(f"\n🔓 Decoded: {decoded}")
            except Exception as e:
                print(f"❌ Decode hatası: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")
    def url_encode_decode(self):
        print("\n🌐 URL ENCODE/DECODE")
        print("=" * 25)
        print("1. 🔒 Encode")
        print("2. 🔓 Decode")
        
        secim = input("\n🎯 Seçiminizi yapın (1-2): ").strip()
        
        if secim == "1":
            metin = input("📝 Encode edilecek URL: ").strip()
            encoded = urllib.parse.quote(metin)
            print(f"\n🔒 Encoded: {encoded}")
        elif secim == "2":
            encoded_metin = input("📝 Decode edilecek URL: ").strip()
            try:
                decoded = urllib.parse.unquote(encoded_metin)
                print(f"\n🔓 Decoded: {decoded}")
            except Exception as e:
                print(f"❌ Decode hatası: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def brute_force_attack(self):
        print("\n🔨 BRUTE FORCE SALDIRISI")
        print("=" * 30)
        print("⚠️ Bu araç sadece eğitim amaçlıdır!")
        
        hedef_sifre = input("🎯 Test edilecek şifre (max 3 karakter): ").strip()
        
        if len(hedef_sifre) > 3:
            print("⚠️ Performans için maksimum 3 karakter!")
            input("Devam etmek için Enter'a basın...")
            return
        
        karakterler = string.ascii_lowercase + string.digits
        deneme_sayisi = 0
        
        print(f"\n🔨 '{hedef_sifre}' şifresi brute force ile kırılıyor...")
        
        for uzunluk in range(1, len(hedef_sifre) + 1):
            for kombinasyon in itertools.product(karakterler, repeat=uzunluk):
                deneme = ''.join(kombinasyon)
                deneme_sayisi += 1
                
                if deneme == hedef_sifre:
                    print(f"\n✅ Şifre bulundu: {deneme}")
                    print(f"🔢 Toplam deneme sayısı: {deneme_sayisi}")
                    input("\n⏎ Devam etmek için Enter'a basın...")
                    return
        
        print("❌ Şifre bulunamadı!")
        input("\n⏎ Devam etmek için Enter'a basın...")

    def dictionary_attack(self):
        print("\n📚 DICTIONARY ATTACK")
        print("=" * 25)
        print("⚠️ Bu araç sadece eğitim amaçlıdır!")
        
        hedef_sifre = input("🎯 Test edilecek şifre: ").strip()
        
        wordlist = ["123456", "password", "admin", "test", "hello", "world", "qwerty", "abc123", "letmein", "welcome"]
        
        print(f"\n📚 Dictionary attack başlatılıyor...")
        
        for i, word in enumerate(wordlist, 1):
            print(f"🔍 Deneme {i}: {word}")
            
            if word == hedef_sifre:
                print(f"\n✅ Şifre bulundu: {word}")
                print(f"🔢 {i} denemede kırıldı!")
                input("\n⏎ Devam etmek için Enter'a basın...")
                return
        
        print("\n❌ Şifre wordlist'te bulunamadı!")
        input("\n⏎ Devam etmek için Enter'a basın...")

    def sistem_analizi_menu(self):
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("💻 SİSTEM ANALİZİ ARAÇLARI")
            print("=" * 35)
            print("1. 🖥️ Sistem Bilgileri")
            print("2. ⚙️ Çalışan Süreçler")
            print("3. 🌐 Ağ Bağlantıları")
            print("4. 🔓 Açık Portlar")
            print("5. 👥 Kullanıcı Hesapları")
            print("6. 🔧 Servis Analizi")
            print("7. 💾 Disk Kullanımı")
            print("8. ⬅️ Ana Menüye Dön")
            
            secim = input("\n🎯 Seçiminizi yapın: ").strip()
            
            if secim == "1":
                self.sistem_bilgileri()
            elif secim == "2":
                self.calisan_surecler()
            elif secim == "3":
                self.ag_baglantilari()
            elif secim == "4":
                self.acik_portlar()
            elif secim == "5":
                self.kullanici_hesaplari()
            elif secim == "6":
                self.servis_analizi()
            elif secim == "7":
                self.disk_kullanimi()
            elif secim == "8":
                break
            else:
                print("❌ Geçersiz seçim!")
                input("Devam etmek için Enter'a basın...")

    def sistem_bilgileri(self):
        print("\n🖥️ SİSTEM BİLGİLERİ")
        print("=" * 25)
        
        try:
            import platform
            
            print("📊 Sistem Bilgileri:")
            print(f"İşletim Sistemi: {platform.system()} {platform.release()}")
            print(f"Mimari: {platform.architecture()[0]}")
            print(f"İşlemci: {platform.processor()}")
            print(f"Makine Adı: {platform.node()}")
            print(f"Python Sürümü: {platform.python_version()}")
            
            if 'psutil' in sys.modules:
                memory = psutil.virtual_memory()
                print(f"Toplam RAM: {memory.total / (1024**3):.2f} GB")
                print(f"Kullanılan RAM: {memory.used / (1024**3):.2f} GB")
                print(f"CPU Kullanımı: %{psutil.cpu_percent(interval=1)}")
            
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def calisan_surecler(self):
        print("\n⚙️ ÇALIŞAN SÜREÇLER")
        print("=" * 25)
        
        try:
            if os.name == 'nt':
                result = subprocess.run(['tasklist'], capture_output=True, text=True)
            else:
                result = subprocess.run(['ps', 'aux'], capture_output=True, text=True)
            
            print("📊 Çalışan süreçler:")
            print(result.stdout[:1000])
            
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")
    def ag_baglantilari(self):
        print("\n🌐 AĞ BAĞLANTILARI")
        print("=" * 25)
        
        try:
            if os.name == 'nt':
                result = subprocess.run(['netstat', '-an'], capture_output=True, text=True)
            else:
                result = subprocess.run(['netstat', '-tuln'], capture_output=True, text=True)
            
            print("📊 Aktif ağ bağlantıları:")
            print(result.stdout[:1000])
            
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def acik_portlar(self):
        print("\n🔓 AÇIK PORTLAR")
        print("=" * 20)
        
        try:
            if os.name == 'nt':
                result = subprocess.run(['netstat', '-an'], capture_output=True, text=True)
                lines = result.stdout.split('\n')
                listening_ports = [line for line in lines if 'LISTENING' in line]
            else:
                result = subprocess.run(['netstat', '-tuln'], capture_output=True, text=True)
                lines = result.stdout.split('\n')
                listening_ports = [line for line in lines if 'LISTEN' in line]
            
            print("📊 Dinlenen portlar:")
            for port in listening_ports[:10]:
                print(port.strip())
                
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def kullanici_hesaplari(self):
        print("\n👥 KULLANICI HESAPLARI")
        print("=" * 30)
        
        try:
            if os.name == 'nt':
                result = subprocess.run(['net', 'user'], capture_output=True, text=True)
            else:
                result = subprocess.run(['cat', '/etc/passwd'], capture_output=True, text=True)
            
            print("📊 Sistem kullanıcıları:")
            print(result.stdout[:800])
            
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def servis_analizi(self):
        print("\n🔧 SERVİS ANALİZİ")
        print("=" * 20)
        
        try:
            if os.name == 'nt':
                result = subprocess.run(['sc', 'query'], capture_output=True, text=True)
            else:
                result = subprocess.run(['systemctl', 'list-units', '--type=service'], capture_output=True, text=True)
            
            print("📊 Sistem servisleri:")
            print(result.stdout[:1000])
            
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def disk_kullanimi(self):
        print("\n💾 DİSK KULLANIMI")
        print("=" * 20)
        
        try:
            import shutil
            
            total, used, free = shutil.disk_usage("/")
            
            print(f"📊 Disk Kullanım Bilgileri:")
            print(f"Toplam Alan: {total // (1024**3)} GB")
            print(f"Kullanılan: {used // (1024**3)} GB")
            print(f"Boş Alan: {free // (1024**3)} GB")
            print(f"Kullanım Oranı: {(used/total)*100:.1f}%")
            
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def sosyal_muhendislik_menu(self):
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("🎭 SOSYAL MÜHENDİSLİK ARAÇLARI")
            print("=" * 40)
            print("⚠️ Bu araçlar sadece eğitim amaçlıdır!")
            print("1. 📧 Email Doğrulama")
            print("2. 🔍 Sosyal Medya OSINT")
            print("3. 📱 Telefon Numarası Analizi")
            print("4. 🎣 Phishing Email Oluşturucu")
            print("5. 🕸️ Fake Login Sayfası")
            print("6. ⬅️ Ana Menüye Dön")
            
            secim = input("\n🎯 Seçiminizi yapın: ").strip()
            
            if secim == "1":
                self.email_dogrulama()
            elif secim == "2":
                self.sosyal_medya_osint()
            elif secim == "3":
                self.telefon_analizi()
            elif secim == "4":
                self.phishing_email()
            elif secim == "5":
                self.fake_login_sayfasi()
            elif secim == "6":
                break
            else:
                print("❌ Geçersiz seçim!")
                input("Devam etmek için Enter'a basın...")

    def email_dogrulama(self):
        print("\n📧 EMAIL DOĞRULAMA")
        print("=" * 20)
        email = input("📧 Kontrol edilecek email: ").strip()
        
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        
        if re.match(email_pattern, email):
            print("✅ Email formatı geçerli")
            
            domain = email.split('@')[1]
            try:
                socket.gethostbyname(domain)
                print(f"✅ Domain ({domain}) erişilebilir")
            except:
                print(f"❌ Domain ({domain}) erişilemez")
        else:
            print("❌ Email formatı geçersiz")
        
        input("\n⏎ Devam etmek için Enter'a basın...")
    def sosyal_medya_osint(self):
        print("\n🔍 SOSYAL MEDYA OSINT")
        print("=" * 25)
        kullanici_adi = input("👤 Araştırılacak kullanıcı adı: ").strip()
        
        platformlar = {
            "Twitter": f"https://twitter.com/{kullanici_adi}",
            "Instagram": f"https://instagram.com/{kullanici_adi}",
            "Facebook": f"https://facebook.com/{kullanici_adi}",
            "LinkedIn": f"https://linkedin.com/in/{kullanici_adi}",
            "GitHub": f"https://github.com/{kullanici_adi}"
        }
        
        print(f"\n🔍 '{kullanici_adi}' kullanıcısı için OSINT taraması:")
        
        for platform, url in platformlar.items():
            try:
                response = requests.get(url, timeout=5)
                if response.status_code == 200:
                    print(f"✅ {platform}: Profil bulundu - {url}")
                else:
                    print(f"❌ {platform}: Profil bulunamadı")
            except:
                print(f"⚠️ {platform}: Kontrol edilemedi")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def telefon_analizi(self):
        print("\n📱 TELEFON NUMARASI ANALİZİ")
        print("=" * 35)
        telefon = input("📱 Analiz edilecek telefon numarası: ").strip()
        
        telefon_temiz = re.sub(r'[^\d]', '', telefon)
        
        print(f"\n📊 Telefon Numarası Analizi:")
        print(f"Temizlenmiş Numara: {telefon_temiz}")
        
        if telefon_temiz.startswith('90'):
            print("🇹🇷 Ülke: Türkiye")
            if len(telefon_temiz) == 13:
                operator_kodu = telefon_temiz[2:5]
                operatorler = {
                    '532': 'Vodafone', '533': 'Vodafone', '534': 'Vodafone', '535': 'Vodafone',
                    '536': 'Vodafone', '537': 'Vodafone', '538': 'Vodafone', '539': 'Vodafone',
                    '505': 'Turkcell', '506': 'Turkcell', '507': 'Turkcell', '508': 'Turkcell',
                    '541': 'Turkcell', '542': 'Turkcell', '543': 'Turkcell', '544': 'Turkcell',
                    '545': 'Turkcell', '546': 'Turkcell', '547': 'Turkcell', '548': 'Turkcell',
                    '549': 'Turkcell', '551': 'Turk Telekom', '552': 'Turk Telekom',
                    '553': 'Turk Telekom', '554': 'Turk Telekom', '555': 'Turk Telekom',
                    '559': 'Turk Telekom'
                }
                operator = operatorler.get(operator_kodu, 'Bilinmeyen')
                print(f"📡 Operatör: {operator}")
                print(f"🔢 Operatör Kodu: {operator_kodu}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def phishing_email(self):
        print("\n🎣 PHISHING EMAIL OLUŞTURUCU")
        print("=" * 35)
        print("⚠️ Sadece eğitim amaçlıdır!")
        
        sirket = input("🏢 Hedef şirket adı: ").strip()
        konu = input("📧 Email konusu: ").strip()
        
        email_template = f"""
Konu: {konu}

Sayın Kullanıcı,

{sirket} güvenlik ekibinden size ulaşıyoruz. Hesabınızda şüpheli aktivite tespit edildi.

Hesabınızı güvende tutmak için lütfen aşağıdaki linke tıklayarak bilgilerinizi doğrulayın:

[SAHTE LİNK - EĞİTİM AMAÇLI]

Bu işlemi 24 saat içinde yapmazsanız hesabınız askıya alınacaktır.

Saygılarımızla,
{sirket} Güvenlik Ekibi

⚠️ Bu email eğitim amaçlı oluşturulmuştur!
        """
        
        print("\n📧 Oluşturulan Phishing Email:")
        print(email_template)
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def fake_login_sayfasi(self):
        print("\n🕸️ FAKE LOGIN SAYFASI")
        print("=" * 25)
        print("⚠️ Sadece eğitim amaçlıdır!")
        
        site_adi = input("🌐 Taklit edilecek site adı: ").strip()
        
        html_template = f"""<!DOCTYPE html>
<html>
<head>
    <title>{site_adi} - Giriş</title>
    <style>
        body {{ font-family: Arial, sans-serif; background: #f0f0f0; }}
        .container {{ max-width: 400px; margin: 100px auto; background: white; padding: 30px; border-radius: 10px; }}
        input {{ width: 100%; padding: 10px; margin: 10px 0; border: 1px solid #ddd; }}
        button {{ width: 100%; padding: 10px; background: #007bff; color: white; border: none; }}
    </style>
</head>
<body>
    <div class="container">
        <h2>{site_adi} Giriş</h2>
        <form>
            <input type="email" placeholder="Email" required>
            <input type="password" placeholder="Şifre" required>
            <button type="submit">Giriş Yap</button>
        </form>
        <p style="color: red; font-size: 12px;">⚠️ Bu sayfa eğitim amaçlıdır!</p>
    </div>
</body>
</html>"""
        
        filename = f"fake_{site_adi.lower()}_login.html"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(html_template)
            print(f"\n✅ Fake login sayfası oluşturuldu: {filename}")
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")
    def forensik_menu(self):
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("🔍 FORENSIK ARAÇLARI")
            print("=" * 25)
            print("1. 🔒 Dosya Hash Kontrolü")
            print("2. 📊 Metadata Analizi")
            print("3. 🗂️ Silinmiş Dosya Kurtarma")
            print("4. 📜 Log Analizi")
            print("5. ⬅️ Ana Menüye Dön")
            
            secim = input("\n🎯 Seçiminizi yapın: ").strip()
            
            if secim == "1":
                self.dosya_hash_kontrol()
            elif secim == "2":
                self.metadata_analizi()
            elif secim == "3":
                self.silinmis_dosya_kurtarma()
            elif secim == "4":
                self.log_analizi()
            elif secim == "5":
                break
            else:
                print("❌ Geçersiz seçim!")
                input("Devam etmek için Enter'a basın...")

    def dosya_hash_kontrol(self):
        print("\n🔒 DOSYA HASH KONTROLÜ")
        print("=" * 25)
        dosya_yolu = input("📁 Kontrol edilecek dosya yolu: ").strip()
        
        try:
            with open(dosya_yolu, 'rb') as f:
                dosya_icerigi = f.read()
            
            md5_hash = hashlib.md5(dosya_icerigi).hexdigest()
            sha1_hash = hashlib.sha1(dosya_icerigi).hexdigest()
            sha256_hash = hashlib.sha256(dosya_icerigi).hexdigest()
            
            print(f"\n📊 {dosya_yolu} Hash Değerleri:")
            print(f"MD5:    {md5_hash}")
            print(f"SHA1:   {sha1_hash}")
            print(f"SHA256: {sha256_hash}")
            print(f"Dosya boyutu: {len(dosya_icerigi)} byte")
            
        except FileNotFoundError:
            print("❌ Dosya bulunamadı!")
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def metadata_analizi(self):
        print("\n📊 METADATA ANALİZİ")
        print("=" * 25)
        dosya_yolu = input("📁 Analiz edilecek dosya yolu: ").strip()
        
        try:
            import os
            stat = os.stat(dosya_yolu)
            
            print(f"\n📊 {dosya_yolu} Metadata Bilgileri:")
            print(f"Boyut: {stat.st_size} byte")
            print(f"Oluşturma Tarihi: {datetime.fromtimestamp(stat.st_ctime)}")
            print(f"Değiştirilme Tarihi: {datetime.fromtimestamp(stat.st_mtime)}")
            print(f"Son Erişim: {datetime.fromtimestamp(stat.st_atime)}")
            print(f"Dosya Uzantısı: {os.path.splitext(dosya_yolu)[1]}")
            
        except FileNotFoundError:
            print("❌ Dosya bulunamadı!")
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def silinmis_dosya_kurtarma(self):
        print("\n🗂️ SİLİNMİŞ DOSYA KURTARMA")
        print("=" * 35)
        dizin = input("📁 Taranacak dizin: ").strip()
        
        try:
            import os
            silinmis_dosyalar = []
            
            for root, dirs, files in os.walk(dizin):
                for file in files:
                    if file.startswith('~$') or file.endswith('.tmp') or '$RECYCLE.BIN' in root:
                        silinmis_dosyalar.append(os.path.join(root, file))
            
            print(f"\n📊 {len(silinmis_dosyalar)} potansiyel silinmiş dosya bulundu:")
            for dosya in silinmis_dosyalar[:10]:
                print(f"  📄 {dosya}")
            
            if len(silinmis_dosyalar) > 10:
                print(f"  ... ve {len(silinmis_dosyalar) - 10} dosya daha")
                
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def log_analizi(self):
        print("\n📜 LOG ANALİZİ")
        print("=" * 15)
        log_dosyasi = input("📁 Analiz edilecek log dosyası: ").strip()
        
        try:
            with open(log_dosyasi, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
            
            print(f"\n📊 Log Analiz Sonuçları:")
            print(f"Toplam satır sayısı: {len(lines)}")
            
            error_count = sum(1 for line in lines if 'error' in line.lower())
            warning_count = sum(1 for line in lines if 'warning' in line.lower())
            
            print(f"Hata sayısı: {error_count}")
            print(f"Uyarı sayısı: {warning_count}")
            
            if lines:
                print(f"\nİlk 5 satır:")
                for i, line in enumerate(lines[:5], 1):
                    print(f"{i}. {line.strip()}")
                    
        except FileNotFoundError:
            print("❌ Log dosyası bulunamadı!")
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")
    def sifreleme_menu(self):
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("🔐 ŞİFRELEME VE KRİPTOGRAFİ")
            print("=" * 35)
            print("1. 🔤 Caesar Cipher")
            print("2. 🔄 ROT13 Şifreleme")
            print("3. ⚡ XOR Şifreleme")
            print("4. 🔒 AES Şifreleme")
            print("5. 🔑 RSA Anahtar Üretimi")
            print("6. ⬅️ Ana Menüye Dön")
            
            secim = input("\n🎯 Seçiminizi yapın: ").strip()
            
            if secim == "1":
                self.caesar_cipher()
            elif secim == "2":
                self.rot13_sifreleme()
            elif secim == "3":
                self.xor_sifreleme()
            elif secim == "4":
                self.aes_sifreleme()
            elif secim == "5":
                self.rsa_anahtar_uretimi()
            elif secim == "6":
                break
            else:
                print("❌ Geçersiz seçim!")
                input("Devam etmek için Enter'a basın...")

    def caesar_cipher(self):
        print("\n🔤 CAESAR CIPHER")
        print("=" * 20)
        print("1. 🔒 Şifrele")
        print("2. 🔓 Şifre Çöz")
        
        secim = input("\n🎯 Seçiminizi yapın (1-2): ").strip()
        
        if secim in ["1", "2"]:
            metin = input("📝 Metin: ").strip().upper()
            kaydirma = int(input("🔢 Kaydırma miktarı (1-25): ").strip())
            
            if secim == "2":
                kaydirma = -kaydirma
            
            sonuc = ""
            for char in metin:
                if char.isalpha():
                    shifted = ord(char) - ord('A')
                    shifted = (shifted + kaydirma) % 26
                    sonuc += chr(shifted + ord('A'))
                else:
                    sonuc += char
            
            print(f"\n📊 Sonuç: {sonuc}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def rot13_sifreleme(self):
        print("\n🔄 ROT13 ŞİFRELEME")
        print("=" * 25)
        metin = input("📝 Şifrelenecek/Çözülecek metin: ").strip()
        
        sonuc = ""
        for char in metin:
            if char.isalpha():
                if char.isupper():
                    sonuc += chr((ord(char) - ord('A') + 13) % 26 + ord('A'))
                else:
                    sonuc += chr((ord(char) - ord('a') + 13) % 26 + ord('a'))
            else:
                sonuc += char
        
        print(f"\n📊 ROT13 Sonucu: {sonuc}")
        input("\n⏎ Devam etmek için Enter'a basın...")

    def xor_sifreleme(self):
        print("\n⚡ XOR ŞİFRELEME")
        print("=" * 20)
        metin = input("📝 Şifrelenecek metin: ").strip()
        anahtar = input("🔑 Anahtar: ").strip()
        
        sonuc = ""
        for i, char in enumerate(metin):
            key_char = anahtar[i % len(anahtar)]
            sonuc += chr(ord(char) ^ ord(key_char))
        
        print(f"\n📊 XOR Şifrelenmiş: {repr(sonuc)}")
        
        # Tekrar XOR ile çözme
        cozulmus = ""
        for i, char in enumerate(sonuc):
            key_char = anahtar[i % len(anahtar)]
            cozulmus += chr(ord(char) ^ ord(key_char))
        
        print(f"🔓 XOR Çözülmüş: {cozulmus}")
        input("\n⏎ Devam etmek için Enter'a basın...")

    def aes_sifreleme(self):
        print("\n🔒 AES ŞİFRELEME")
        print("=" * 20)
        print("⚠️ Bu özellik için 'cryptography' kütüphanesi gereklidir.")
        print("Yüklemek için: pip install cryptography")
        
        metin = input("📝 Şifrelenecek metin: ").strip()
        anahtar = input("🔑 16 karakter anahtar: ").strip()
        
        if len(anahtar) != 16:
            print("❌ Anahtar 16 karakter olmalıdır!")
        else:
            print(f"📊 AES şifreleme simülasyonu:")
            print(f"Metin: {metin}")
            print(f"Anahtar: {anahtar}")
            print(f"Şifrelenmiş: [AES şifrelenmiş veri - demo]")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def rsa_anahtar_uretimi(self):
        print("\n🔑 RSA ANAHTAR ÜRETİMİ")
        print("=" * 25)
        print("📊 RSA anahtar çifti oluşturuluyor...")
        
        # Basit RSA demo (gerçek RSA için cryptography kütüphanesi gerekir)
        import random
        
        def is_prime(n):
            if n < 2:
                return False
            for i in range(2, int(n**0.5) + 1):
                if n % i == 0:
                    return False
            return True
        
        # Küçük asal sayılar (demo için)
        primes = [p for p in range(100, 1000) if is_prime(p)]
        p = random.choice(primes)
        q = random.choice(primes)
        
        n = p * q
        phi = (p - 1) * (q - 1)
        e = 65537  # Yaygın public exponent
        
        print(f"📊 RSA Anahtar Bilgileri:")
        print(f"p: {p}")
        print(f"q: {q}")
        print(f"n (modulus): {n}")
        print(f"φ(n): {phi}")
        print(f"e (public exponent): {e}")
        print(f"Public Key: ({e}, {n})")
        print(f"Private Key: (d, {n}) - d hesaplanmalı")
        
        input("\n⏎ Devam etmek için Enter'a basın...")
    def log_analizi_menu(self):
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("📜 LOG ANALİZİ ARAÇLARI")
            print("=" * 30)
            print("1. 🌐 Web Server Log Analizi")
            print("2. 💻 Sistem Log Analizi")
            print("3. 🛡️ Güvenlik Log Analizi")
            print("4. ⏰ Real-time Log İzleme")
            print("5. ⬅️ Ana Menüye Dön")
            
            secim = input("\n🎯 Seçiminizi yapın: ").strip()
            
            if secim == "1":
                self.web_server_log_analizi()
            elif secim == "2":
                self.sistem_log_analizi()
            elif secim == "3":
                self.guvenlik_log_analizi()
            elif secim == "4":
                self.realtime_log_izleme()
            elif secim == "5":
                break
            else:
                print("❌ Geçersiz seçim!")
                input("Devam etmek için Enter'a basın...")

    def web_server_log_analizi(self):
        print("\n🌐 WEB SERVER LOG ANALİZİ")
        print("=" * 30)
        log_dosyasi = input("📁 Apache/Nginx log dosyası yolu: ").strip()
        
        try:
            with open(log_dosyasi, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
            
            print(f"\n📊 Web Server Log Analizi:")
            print(f"Toplam istek sayısı: {len(lines)}")
            
            # IP adresleri
            ip_pattern = r'(\d+\.\d+\.\d+\.\d+)'
            ips = []
            for line in lines:
                match = re.search(ip_pattern, line)
                if match:
                    ips.append(match.group(1))
            
            ip_counts = Counter(ips)
            print(f"Benzersiz IP sayısı: {len(ip_counts)}")
            print(f"En çok istek yapan IP'ler:")
            for ip, count in ip_counts.most_common(5):
                print(f"  {ip}: {count} istek")
            
            # Status kodları
            status_pattern = r'" (\d{3}) '
            status_codes = []
            for line in lines:
                match = re.search(status_pattern, line)
                if match:
                    status_codes.append(match.group(1))
            
            status_counts = Counter(status_codes)
            print(f"\nStatus code dağılımı:")
            for status, count in status_counts.most_common():
                print(f"  {status}: {count}")
                
        except FileNotFoundError:
            print("❌ Log dosyası bulunamadı!")
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def sistem_log_analizi(self):
        print("\n💻 SİSTEM LOG ANALİZİ")
        print("=" * 25)
        
        try:
            if os.name == 'nt':
                print("📊 Windows Event Log analizi...")
                result = subprocess.run(['wevtutil', 'qe', 'System', '/c:10', '/f:text'], 
                                      capture_output=True, text=True)
                print("Son 10 sistem eventi:")
                print(result.stdout[:1000])
            else:
                print("📊 Linux Syslog analizi...")
                result = subprocess.run(['tail', '-20', '/var/log/syslog'], 
                                      capture_output=True, text=True)
                print("Son 20 syslog girişi:")
                print(result.stdout)
                
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def guvenlik_log_analizi(self):
        print("\n🛡️ GÜVENLİK LOG ANALİZİ")
        print("=" * 30)
        log_dosyasi = input("📁 Güvenlik log dosyası yolu: ").strip()
        
        try:
            with open(log_dosyasi, 'r', encoding='utf-8', errors='ignore') as f:
                lines = f.readlines()
            
            print(f"\n📊 Güvenlik Log Analizi:")
            
            # Tehdit tespiti
            tehdit_patterns = {
                'Brute Force': [r'failed login', r'authentication failure', r'invalid user'],
                'SQL Injection': [r'union select', r'or 1=1', r'drop table'],
                'XSS': [r'<script>', r'javascript:', r'onerror='],
                'Directory Traversal': [r'\.\./', r'\.\.\\', r'/etc/passwd']
            }
            
            tespit_edilen = {}
            for tehdit, patterns in tehdit_patterns.items():
                count = 0
                for line in lines:
                    for pattern in patterns:
                        if re.search(pattern, line, re.IGNORECASE):
                            count += 1
                            break
                if count > 0:
                    tespit_edilen[tehdit] = count
            
            print(f"Tespit edilen tehditler:")
            for tehdit, count in tespit_edilen.items():
                print(f"  {tehdit}: {count} adet")
            
            if not tespit_edilen:
                print("  Tehdit tespit edilmedi")
                
        except FileNotFoundError:
            print("❌ Log dosyası bulunamadı!")
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def realtime_log_izleme(self):
        print("\n⏰ REAL-TIME LOG İZLEME")
        print("=" * 30)
        log_dosyasi = input("📁 İzlenecek log dosyası: ").strip()
        
        print(f"🔍 {log_dosyasi} dosyası izleniyor... (Ctrl+C ile çıkış)")
        
        try:
            if os.name == 'nt':
                result = subprocess.run(['powershell', 'Get-Content', log_dosyasi, '-Wait'], 
                                      capture_output=True, text=True, timeout=10)
                print(result.stdout)
            else:
                result = subprocess.run(['tail', '-f', log_dosyasi], 
                                      capture_output=True, text=True, timeout=10)
                print(result.stdout)
                
        except subprocess.TimeoutExpired:
            print("\n⏰ İzleme süresi doldu.")
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")
    def zafiyet_tarama_menu(self):
        while True:
            os.system('cls' if os.name == 'nt' else 'clear')
            print("🔍 ZAFİYET TARAMA ARAÇLARI")
            print("=" * 35)
            print("1. 🔓 Port Zafiyet Tarama")
            print("2. 🌐 Web Zafiyet Tarama")
            print("3. 🔒 SSL/TLS Zafiyet Tarama")
            print("4. 💻 Sistem Zafiyet Tarama")
            print("5. ⬅️ Ana Menüye Dön")
            
            secim = input("\n🎯 Seçiminizi yapın: ").strip()
            
            if secim == "1":
                self.port_zafiyet_tarama()
            elif secim == "2":
                self.web_zafiyet_tarama()
            elif secim == "3":
                self.ssl_zafiyet_tarama()
            elif secim == "4":
                self.sistem_zafiyet_tarama()
            elif secim == "5":
                break
            else:
                print("❌ Geçersiz seçim!")
                input("Devam etmek için Enter'a basın...")

    def port_zafiyet_tarama(self):
        print("\n🔓 PORT ZAFİYET TARAMA")
        print("=" * 25)
        hedef = input("🎯 Hedef IP/Domain: ").strip()
        
        riskli_portlar = {
            21: "FTP - Brute force saldırısına açık olabilir",
            23: "Telnet - Şifrelenmemiş bağlantı",
            135: "RPC - Windows zafiyet riski",
            139: "NetBIOS - Bilgi sızıntısı riski",
            445: "SMB - WannaCry benzeri saldırı riski",
            1433: "MSSQL - Veritabanı saldırı riski",
            3306: "MySQL - Veritabanı saldırı riski",
            3389: "RDP - Brute force saldırı riski"
        }
        
        print(f"\n🔍 {hedef} hedefinde riskli portlar taranıyor...")
        bulunan_zafiyetler = []
        
        for port, aciklama in riskli_portlar.items():
            try:
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(2)
                result = sock.connect_ex((hedef, port))
                
                if result == 0:
                    print(f"⚠️ Port {port}: AÇIK - {aciklama}")
                    bulunan_zafiyetler.append((port, aciklama))
                
                sock.close()
            except:
                pass
        
        print(f"\n📊 {len(bulunan_zafiyetler)} potansiyel zafiyet tespit edildi!")
        input("\n⏎ Devam etmek için Enter'a basın...")

    def web_zafiyet_tarama(self):
        print("\n🌐 WEB ZAFİYET TARAMA")
        print("=" * 25)
        url = input("🎯 Hedef URL: ").strip()
        
        try:
            response = requests.get(url, timeout=10)
            
            print(f"\n🔍 {url} web zafiyet taraması...")
            zafiyetler = []
            
            # Güvenlik header kontrolü
            guvenlik_headers = ['X-Frame-Options', 'X-XSS-Protection', 'Content-Security-Policy']
            for header in guvenlik_headers:
                if header not in response.headers:
                    zafiyetler.append(f"Eksik güvenlik header: {header}")
            
            # Server bilgisi kontrolü
            if 'Server' in response.headers:
                zafiyetler.append(f"Server bilgisi açığa çıkıyor: {response.headers['Server']}")
            
            # Form kontrolü
            if '<form' in response.text.lower() and not url.startswith('https://'):
                zafiyetler.append("HTTP üzerinden form gönderimi")
            
            print(f"📊 {len(zafiyetler)} zafiyet tespit edildi:")
            for i, zafiyet in enumerate(zafiyetler, 1):
                print(f"  {i}. {zafiyet}")
            
            if not zafiyetler:
                print("✅ Temel zafiyet tespit edilmedi")
                
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def ssl_zafiyet_tarama(self):
        print("\n🔒 SSL/TLS ZAFİYET TARAMA")
        print("=" * 30)
        domain = input("🎯 Hedef domain: ").strip()
        
        try:
            print(f"\n🔍 {domain} SSL/TLS zafiyet taraması...")
            
            response = requests.get(f"https://{domain}", timeout=10, verify=False)
            
            zafiyetler = []
            
            # SSL sertifika kontrolü
            try:
                requests.get(f"https://{domain}", timeout=10, verify=True)
                print("✅ SSL sertifikası geçerli")
            except requests.exceptions.SSLError:
                zafiyetler.append("SSL sertifikası geçersiz")
            
            # HTTP yönlendirme kontrolü
            try:
                http_response = requests.get(f"http://{domain}", timeout=10, allow_redirects=False)
                if http_response.status_code != 301:
                    zafiyetler.append("HTTP'den HTTPS'e otomatik yönlendirme yok")
            except:
                pass
            
            print(f"📊 {len(zafiyetler)} SSL/TLS zafiyeti tespit edildi:")
            for i, zafiyet in enumerate(zafiyetler, 1):
                print(f"  {i}. {zafiyet}")
            
            if not zafiyetler:
                print("✅ SSL/TLS zafiyet tespit edilmedi")
                
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")

    def sistem_zafiyet_tarama(self):
        print("\n💻 SİSTEM ZAFİYET TARAMA")
        print("=" * 30)
        
        print("🔍 Sistem zafiyet taraması yapılıyor...")
        zafiyetler = []
        
        try:
            import platform
            
            # İşletim sistemi kontrolü
            os_info = platform.system() + " " + platform.release()
            print(f"📊 İşletim Sistemi: {os_info}")
            
            # Eski sürüm kontrolü (basit)
            if "Windows" in os_info:
                if "7" in os_info or "8" in os_info:
                    zafiyetler.append("Eski Windows versiyonu (güvenlik güncellemeleri sınırlı)")
            
            # Açık port sayısı kontrolü
            try:
                if os.name == 'nt':
                    result = subprocess.run(['netstat', '-an'], capture_output=True, text=True)
                    listening_count = result.stdout.count('LISTENING')
                else:
                    result = subprocess.run(['netstat', '-tuln'], capture_output=True, text=True)
                    listening_count = result.stdout.count('LISTEN')
                
                if listening_count > 20:
                    zafiyetler.append(f"Çok fazla açık port ({listening_count} adet)")
                    
            except:
                pass
            
            print(f"📊 {len(zafiyetler)} sistem zafiyeti tespit edildi:")
            for i, zafiyet in enumerate(zafiyetler, 1):
                print(f"  {i}. {zafiyet}")
            
            if not zafiyetler:
                print("✅ Temel sistem zafiyet tespit edilmedi")
                
        except Exception as e:
            print(f"❌ Hata: {e}")
        
        input("\n⏎ Devam etmek için Enter'a basın...")


if __name__ == "__main__":
    toolkit = SiberGuvenlikToolkit()
    toolkit.calistir()