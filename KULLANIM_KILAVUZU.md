# 📖 FSOCIETY Siber Güvenlik Toolkit Kullanım Kılavuzu

## 🚀 Hızlı Başlangıç

### 1. Kurulum
```bash
# Gerekli kütüphaneleri yükle
pip install requests psutil py-cpuinfo

# Programı çalıştır
python fsocietymn.py
```

### 2. Ana Menü
Program başladığında **54 farklı araç** içeren 9 ana kategori göreceksiniz:

```
🔐 FSOCIETY SİBER GÜVENLİK TOOLKIT 🔐
====================================
📊 TOPLAM 54 FARKLI SİBER GÜVENLİK ARACI
====================================

Kategori Seciniz:
----------------------------------------
1. Ag Tarama ve Kesif (8 Araç)
2. Web Guvenlik Testleri (9 Araç)
3. Sifre ve Hash Araclari (8 Araç)
4. Sistem Analizi (7 Araç)
5. Sosyal Muhendislik (5 Araç)
6. Forensik Araclari (4 Araç)
7. Sifreleme ve Kriptografi (5 Araç)
8. Log Analizi (4 Araç)
9. Zafiyet Tarama (4 Araç)
10. Cikis
----------------------------------------
```

## 🔧 Detaylı Kullanım

### 🌐 Ağ Tarama ve Keşif (8 Araç)

#### 1. Port Tarayıcı
```
🎯 Hedef IP/Domain: 192.168.1.1
📊 Port aralığı: 1-1000
```
**Çıktı:**
```
✅ Port 22: AÇIK
✅ Port 80: AÇIK
✅ Port 443: AÇIK
📊 Tarama tamamlandı! 3 açık port bulundu.
```

#### 2. IP Aralığı Tarayıcı
```
🌐 Ağ adresi: 192.168.1
```
**Çıktı:**
```
✅ 192.168.1.1: AKTİF
✅ 192.168.1.100: AKTİF
✅ 192.168.1.254: AKTİF
📊 Tarama tamamlandı! 3 aktif IP bulundu.
```

#### 3. DNS Bilgi Toplama
```
🌐 Domain adı: google.com
```
**Çıktı:**
```
📍 A Kaydı: 142.250.185.78
📊 DNS Bilgileri: [DNS kayıtları]
```

#### 4. Whois Sorgulama
```
🌐 Domain/IP adresi: google.com
```

#### 5. Traceroute
```
🎯 Hedef IP/Domain: google.com
```

#### 6. Ping Tarayıcı
```
🎯 Hedef IP/Domain: google.com
📊 Paket sayısı: 4
```

#### 7. MAC Adres Bulucu
- Yerel ağ arayüzlerini listeler

#### 8. Subdomain Bulucu
```
🌐 Ana domain: example.com
```
**Çıktı:**
```
✅ www.example.com -> 93.184.216.34
✅ mail.example.com -> 93.184.216.35
📊 2 subdomain bulundu!
```

### 🌐 Web Güvenlik Testleri (9 Araç)

#### 1. SQL Injection Testi
```
🎯 Test edilecek URL: http://example.com/page.php?id=1
```
**Test edilen payloadlar:**
- `'`, `"`, `' OR '1'='1`, `' OR 1=1--` vb.

#### 2. XSS Zafiyet Testi
```
🎯 Test edilecek URL: http://example.com/search.php?q=test
```
**Test edilen payloadlar:**
- `<script>alert('XSS')</script>`
- `<img src=x onerror=alert('XSS')>`

#### 3. Directory Traversal Testi
```
🎯 Test edilecek URL: http://example.com/file.php?path=
```
**Test edilen payloadlar:**
- `../../../etc/passwd`
- `..\\..\\..\\windows\\system32\\drivers\\etc\\hosts`

#### 4. HTTP Header Analizi
```
🌐 Analiz edilecek URL: https://example.com
```
**Kontrol edilen headerlar:**
- X-Frame-Options
- X-XSS-Protection
- Content-Security-Policy
- Strict-Transport-Security

#### 5. Form Analizi
- Form method kontrolü (GET/POST)
- HTTPS kontrolü
- Input alanları analizi

#### 6. Cookie Analizi
- Secure flag kontrolü
- HttpOnly flag kontrolü
- Domain ve path bilgileri

#### 7. SSL/TLS Testi
```
🌐 Test edilecek domain: google.com
```
**Kontrol edilen özellikler:**
- Sertifika geçerliliği
- HTTPS bağlantısı

#### 8. Robots.txt Kontrolü
```
🌐 Kontrol edilecek domain: example.com
```

#### 9. Admin Panel Bulucu
```
🌐 Taranacak domain: example.com
```
**Taranan yollar:**
- /admin, /administrator, /login, /panel vb.

### 🔐 Şifre ve Hash Araçları (8 Araç)

#### 1. Hash Oluşturucu
```
📝 Hash'lenecek metin: mypassword
```
**Çıktı:**
```
MD5:    34819d7beeabb9260a5c854bc85b3e44
SHA1:   91dfd9ddb4198affc5c194cd8ce6d338fde470e2
SHA256: 89e01536ac207279409d4de1e5253e01f4a1769e696db0d6062ca9b8f56767c8
SHA512: b109f3bbbc244eb82441917ed06d618b9008dd09b3befd1b5e07394c706a8bb980b1d7785e5976ec049b46df5f1326af5a2ea6d103fd07c95385ffab0cacbc86
```

#### 2. Hash Kırıcı
```
🎯 Kırılacak hash değeri: 5d41402abc4b2a76b9719d911017c592
```
**Çıktı:**
```
✅ Hash kırıldı! Şifre: hello
```

#### 3. Şifre Oluşturucu
```
📏 Şifre uzunluğu: 16
🔢 Kaç adet şifre: 5
```
**Çıktı:**
```
1. K8#mP2$vN9@qR5!x
2. L7&nQ3%wO0#sT6@y
3. M9*oR4^xP1$uV7#z
4. N0+pS5&yQ2%vW8@a
5. O1-qT6*zR3^wX9#b
```

#### 4. Şifre Gücü Testi
```
🔐 Test edilecek şifre: MyP@ssw0rd123
```
**Çıktı:**
```
📊 Şifre Gücü Puanı: 100/100
🟢 Güçlü Şifre!
```

#### 5. Base64 Encode/Decode
```
1. Encode
📝 Encode edilecek metin: hello world
🔒 Encoded: aGVsbG8gd29ybGQ=

2. Decode
📝 Decode edilecek Base64 metin: aGVsbG8gd29ybGQ=
🔓 Decoded: hello world
```

#### 6. URL Encode/Decode
```
1. Encode
📝 Encode edilecek URL: hello world!
🔒 Encoded: hello%20world%21

2. Decode
📝 Decode edilecek URL: hello%20world%21
🔓 Decoded: hello world!
```

#### 7. Brute Force Saldırısı
```
🎯 Test edilecek şifre: abc
```
**Çıktı:**
```
✅ Şifre bulundu: abc
🔢 Toplam deneme sayısı: 17576
```

#### 8. Dictionary Attack
```
🎯 Test edilecek şifre: admin
```
**Çıktı:**
```
🔍 Deneme 1: 123456
🔍 Deneme 2: password
🔍 Deneme 3: admin
✅ Şifre bulundu: admin
🔢 3 denemede kırıldı!
```

### 💻 Sistem Analizi (7 Araç)

#### 1. Sistem Bilgileri
**Çıktı:**
```
📊 Sistem Bilgileri:
İşletim Sistemi: Windows 10
Mimari: AMD64
İşlemci: Intel64 Family 6 Model 142 Stepping 10, GenuineIntel
Makine Adı: DESKTOP-ABC123
Python Sürümü: 3.9.7
Toplam RAM: 16.00 GB
Kullanılan RAM: 8.50 GB
CPU Kullanımı: %25
```

#### 2. Çalışan Süreçler
- Windows: `tasklist` komutu
- Linux: `ps aux` komutu

#### 3. Ağ Bağlantıları
- Windows: `netstat -an`
- Linux: `netstat -tuln`

#### 4. Açık Portlar
- LISTENING durumundaki portları listeler

#### 5. Kullanıcı Hesapları
- Windows: `net user`
- Linux: `/etc/passwd`

#### 6. Servis Analizi
- Windows: `sc query`
- Linux: `systemctl list-units --type=service`

#### 7. Disk Kullanımı
**Çıktı:**
```
📊 Disk Kullanım Bilgileri:
Toplam Alan: 500 GB
Kullanılan: 250 GB
Boş Alan: 250 GB
Kullanım Oranı: 50.0%
```

### 🎭 Sosyal Mühendislik (5 Araç)

#### 1. Email Doğrulama
```
📧 Kontrol edilecek email: test@gmail.com
```
**Çıktı:**
```
✅ Email formatı geçerli
✅ Domain (gmail.com) erişilebilir
```

#### 2. Sosyal Medya OSINT
```
👤 Araştırılacak kullanıcı adı: johndoe
```
**Kontrol edilen platformlar:**
- Twitter, Instagram, Facebook, LinkedIn, GitHub

#### 3. Telefon Numarası Analizi
```
📱 Analiz edilecek telefon numarası: 05321234567
```
**Çıktı:**
```
🇹🇷 Ülke: Türkiye
📡 Operatör: Vodafone
🔢 Operatör Kodu: 532
```

#### 4. Phishing Email Oluşturucu
```
🏢 Hedef şirket adı: ABC Bank
📧 Email konusu: Hesap Güvenlik Uyarısı
```
**Çıktı:** Eğitim amaçlı sahte email şablonu

#### 5. Fake Login Sayfası
```
🌐 Taklit edilecek site adı: Facebook
```
**Çıktı:** `fake_facebook_login.html` dosyası oluşturulur

### 🔍 Forensik Araçları (4 Araç)

#### 1. Dosya Hash Kontrolü
```
📁 Kontrol edilecek dosya yolu: C:\test\file.txt
```
**Çıktı:**
```
MD5:    d41d8cd98f00b204e9800998ecf8427e
SHA1:   da39a3ee5e6b4b0d3255bfef95601890afd80709
SHA256: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
Dosya boyutu: 1024 byte
```

#### 2. Metadata Analizi
```
📁 Analiz edilecek dosya yolu: C:\test\document.pdf
```
**Çıktı:**
```
Boyut: 2048 byte
Oluşturma Tarihi: 2024-01-15 10:30:45
Değiştirilme Tarihi: 2024-01-15 11:45:20
Son Erişim: 2024-01-15 12:00:00
Dosya Uzantısı: .pdf
```

#### 3. Silinmiş Dosya Kurtarma
```
📁 Taranacak dizin: C:\Users\User\Desktop
```
**Çıktı:**
```
📊 5 potansiyel silinmiş dosya bulundu:
  📄 ~$document.docx
  📄 temp_file.tmp
  📄 $RECYCLE.BIN\file.txt
```

#### 4. Log Analizi
```
📁 Analiz edilecek log dosyası: C:\logs\access.log
```
**Çıktı:**
```
📊 Log Analiz Sonuçları:
Toplam satır sayısı: 1000
Hata sayısı: 15
Uyarı sayısı: 50
```

### 🔐 Şifreleme ve Kriptografi (5 Araç)

#### 1. Caesar Cipher
```
1. Şifrele
📝 Metin: HELLO
🔢 Kaydırma miktarı: 3
📊 Sonuç: KHOOR

2. Şifre Çöz
📝 Metin: KHOOR
🔢 Kaydırma miktarı: 3
📊 Sonuç: HELLO
```

#### 2. ROT13 Şifreleme
```
📝 Şifrelenecek/Çözülecek metin: HELLO
📊 ROT13 Sonucu: URYYB
```

#### 3. XOR Şifreleme
```
📝 Şifrelenecek metin: secret
🔑 Anahtar: key
📊 XOR Şifrelenmiş: '\x18\x00\x01\x15\x00\x19'
🔓 XOR Çözülmüş: secret
```

#### 4. AES Şifreleme
```
📝 Şifrelenecek metin: confidential
🔑 16 karakter anahtar: myverysecretkey1
📊 AES şifreleme simülasyonu:
Metin: confidential
Anahtar: myverysecretkey1
Şifrelenmiş: [AES şifrelenmiş veri - demo]
```

#### 5. RSA Anahtar Üretimi
**Çıktı:**
```
📊 RSA Anahtar Bilgileri:
p: 347
q: 563
n (modulus): 195361
φ(n): 194452
e (public exponent): 65537
Public Key: (65537, 195361)
Private Key: (d, 195361) - d hesaplanmalı
```

### 📜 Log Analizi (4 Araç)

#### 1. Web Server Log Analizi
```
📁 Apache/Nginx log dosyası yolu: /var/log/apache2/access.log
```
**Çıktı:**
```
📊 Web Server Log Analizi:
Toplam istek sayısı: 5000
Benzersiz IP sayısı: 250
En çok istek yapan IP'ler:
  192.168.1.100: 150 istek
  10.0.0.50: 120 istek
Status code dağılımı:
  200: 4500
  404: 300
  500: 200
```

#### 2. Sistem Log Analizi
- Windows: Event Log analizi
- Linux: Syslog analizi

#### 3. Güvenlik Log Analizi
```
📁 Güvenlik log dosyası yolu: /var/log/security.log
```
**Çıktı:**
```
📊 Güvenlik Log Analizi:
Tespit edilen tehditler:
  Brute Force: 5 adet
  SQL Injection: 2 adet
  XSS: 1 adet
  Directory Traversal: Tespit edilmedi
```

#### 4. Real-time Log İzleme
```
📁 İzlenecek log dosyası: /var/log/access.log
```
**Çıktı:** Canlı log takibi (Ctrl+C ile çıkış)

### 🔍 Zafiyet Tarama (4 Araç)

#### 1. Port Zafiyet Tarama
```
🎯 Hedef IP/Domain: 192.168.1.100
```
**Çıktı:**
```
⚠️ Port 21: AÇIK - FTP - Brute force saldırısına açık olabilir
⚠️ Port 23: AÇIK - Telnet - Şifrelenmemiş bağlantı
⚠️ Port 445: AÇIK - SMB - WannaCry benzeri saldırı riski
📊 3 potansiyel zafiyet tespit edildi!
```

#### 2. Web Zafiyet Tarama
```
🎯 Hedef URL: https://example.com
```
**Çıktı:**
```
📊 3 zafiyet tespit edildi:
  1. Eksik güvenlik header: X-Frame-Options
  2. Server bilgisi açığa çıkıyor: Apache/2.4.41
  3. HTTP üzerinden form gönderimi
```

#### 3. SSL/TLS Zafiyet Tarama
```
🎯 Hedef domain: example.com
```
**Çıktı:**
```
✅ SSL sertifikası geçerli
📊 0 SSL/TLS zafiyeti tespit edildi
```

#### 4. Sistem Zafiyet Tarama
**Çıktı:**
```
📊 İşletim Sistemi: Windows 10
📊 2 sistem zafiyeti tespit edildi:
  1. Eski Windows versiyonu (güvenlik güncellemeleri sınırlı)
  2. Çok fazla açık port (25 adet)
```

## ⚠️ Güvenlik Uyarıları

### Yasal Kullanım
- ✅ Sadece kendi sistemlerinizde test yapın
- ❌ Yazılı izin olmadan başkalarının sistemlerini taramayın
- ❌ Yetkisiz erişim yasaktır

### Etik Kullanım
- ✅ Güvenlik açıklarını sorumlu bir şekilde bildirin
- ❌ Kötü niyetli amaçlarla kullanmayın
- ✅ Eğitim ve araştırma amaçlı kullanın

### Teknik Uyarılar
- Bazı araçlar yönetici yetkisi gerektirebilir
- Güvenlik duvarı uyarıları normal karşılanmalıdır
- Ağ trafiği izlenebilir

## 🐛 Sorun Giderme

### Yaygın Hatalar

#### "Module not found" Hatası
```bash
pip install requests psutil py-cpuinfo
```

#### "Permission denied" Hatası
- Windows: Yönetici olarak çalıştırın
- Linux: sudo kullanın

#### "Connection timeout" Hatası
- Hedef sistem erişilebilir mi kontrol edin
- Güvenlik duvarı ayarlarını kontrol edin

### Performans İpuçları
- Büyük port aralıkları tarama süresini artırır
- Çok fazla thread kullanmaktan kaçının
- Ağ bağlantı hızınızı göz önünde bulundurun

## 📞 Destek

Sorunlarınız için:
1. README.md dosyasını okuyun
2. Bu kılavuzu inceleyin
3. GitHub Issues kullanın

## 🔄 Güncellemeler

Program düzenli olarak güncellenir:
- Yeni araçlar eklenir
- Mevcut araçlar iyileştirilir
- Güvenlik yamaları uygulanır

---

**🎯 İyi testler! Güvenli kalın!**

**⚠️ Bu araçları sadece yasal ve etik amaçlarla kullanın!**