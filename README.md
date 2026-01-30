# 🔐 FSOCIETY Siber Güvenlik Toolkit

**Türkiye'nin En Kapsamlı Siber Güvenlik Araç Koleksiyonu**

Profesyonel penetrasyon testleri ve güvenlik analizleri için **54 farklı araç** içeren tam Türkçe siber güvenlik toolkit'i.

## 🎯 Özellikler

**TOPLAM: 54 FARKLI SİBER GÜVENLİK ARACI**

### 🌐 Ağ Tarama ve Keşif (8 Araç)
- ✅ **Port Tarayıcı** - Hedef sistemdeki açık portları tespit eder
- ✅ **IP Aralığı Tarayıcı** - Ağdaki aktif IP adreslerini bulur
- ✅ **DNS Bilgi Toplama** - Domain DNS kayıtlarını analiz eder
- ✅ **Whois Sorgulama** - Domain sahiplik bilgilerini getirir
- ✅ **Traceroute** - Hedefe giden ağ rotasını izler
- ✅ **Ping Tarayıcı** - Hedef sistemin erişilebilirliğini test eder
- ✅ **MAC Adres Bulucu** - Yerel ağ arayüzlerini listeler
- ✅ **Subdomain Bulucu** - Ana domain'in alt domainlerini keşfeder

### 🌐 Web Güvenlik Testleri (9 Araç)
- ✅ **SQL Injection Testi** - Veritabanı zafiyetlerini tespit eder
- ✅ **XSS Zafiyet Testi** - Cross-Site Scripting açıklarını bulur
- ✅ **Directory Traversal Testi** - Dizin geçiş zafiyetlerini kontrol eder
- ✅ **HTTP Header Analizi** - Güvenlik başlıklarını değerlendirir
- ✅ **Form Analizi** - Web formlarının güvenliğini inceler
- ✅ **Cookie Analizi** - Çerez güvenlik ayarlarını kontrol eder
- ✅ **SSL/TLS Testi** - Şifreleme sertifikalarını doğrular
- ✅ **Robots.txt Kontrolü** - Gizli dizinleri keşfeder
- ✅ **Admin Panel Bulucu** - Yönetim panellerini tespit eder

### 🔐 Şifre ve Hash Araçları (8 Araç)
- ✅ **Hash Oluşturucu** - MD5, SHA1, SHA256, SHA512 hash'leri üretir
- ✅ **Hash Kırıcı** - Dictionary attack ile hash'leri kırar
- ✅ **Güvenli Şifre Oluşturucu** - Rastgele güçlü şifreler oluşturur
- ✅ **Şifre Gücü Testi** - Şifre güvenliğini değerlendirir
- ✅ **Base64 Encode/Decode** - Base64 şifreleme/çözme
- ✅ **URL Encode/Decode** - URL kodlama/çözme
- ✅ **Brute Force Saldırısı** - Kaba kuvvet saldırısı simülasyonu
- ✅ **Dictionary Attack** - Sözlük saldırısı simülasyonu

### 💻 Sistem Analizi (7 Araç)
- ✅ **Sistem Bilgileri** - İşletim sistemi ve donanım bilgileri
- ✅ **Çalışan Süreçler** - Aktif sistem süreçlerini listeler
- ✅ **Ağ Bağlantıları** - Aktif ağ bağlantılarını gösterir
- ✅ **Açık Portlar** - Sistemdeki dinlenen portları bulur
- ✅ **Kullanıcı Hesapları** - Sistem kullanıcılarını listeler
- ✅ **Servis Analizi** - Sistem servislerini inceler
- ✅ **Disk Kullanımı** - Disk alanı kullanımını analiz eder

### 🎭 Sosyal Mühendislik (5 Araç)
- ✅ **Email Doğrulama** - Email adreslerinin geçerliliğini kontrol eder
- ✅ **Sosyal Medya OSINT** - Kullanıcı profillerini araştırır
- ✅ **Telefon Numarası Analizi** - Operatör ve bölge bilgisi verir
- ✅ **Phishing Email Oluşturucu** - Eğitim amaçlı sahte email oluşturur
- ✅ **Fake Login Sayfası** - Eğitim amaçlı sahte giriş sayfası oluşturur

### 🔍 Forensik Araçları (4 Araç)
- ✅ **Dosya Hash Kontrolü** - Dosya bütünlüğünü doğrular
- ✅ **Metadata Analizi** - Dosya meta verilerini inceler
- ✅ **Silinmiş Dosya Kurtarma** - Silinmiş dosya izlerini arar
- ✅ **Log Analizi** - Sistem loglarını forensik açıdan inceler

### 🔐 Şifreleme ve Kriptografi (5 Araç)
- ✅ **Caesar Cipher** - Klasik Caesar şifrelemesi
- ✅ **ROT13 Şifreleme** - ROT13 algoritması
- ✅ **XOR Şifreleme** - XOR tabanlı şifreleme
- ✅ **AES Şifreleme** - Gelişmiş şifreleme standardı
- ✅ **RSA Anahtar Üretimi** - Asimetrik şifreleme anahtarları

### 📜 Log Analizi (4 Araç)
- ✅ **Web Server Log Analizi** - Apache/Nginx loglarını inceler
- ✅ **Sistem Log Analizi** - Windows/Linux sistem logları
- ✅ **Güvenlik Log Analizi** - Güvenlik olaylarını tespit eder
- ✅ **Real-time Log İzleme** - Canlı log takibi yapar

### 🔍 Zafiyet Tarama (4 Araç)
- ✅ **Port Zafiyet Tarama** - Bilinen port zafiyetlerini tespit eder
- ✅ **Web Zafiyet Tarama** - Web uygulaması zafiyetlerini bulur
- ✅ **SSL/TLS Zafiyet Tarama** - Şifreleme zafiyetlerini kontrol eder
- ✅ **Sistem Zafiyet Tarama** - İşletim sistemi zafiyetlerini arar

## 📦 Kurulum

### 1. Python Kurulumu
Python 3.6+ yüklü olduğundan emin olun.

### 2. Gerekli Kütüphaneleri Yükleyin
```bash
pip install requests psutil py-cpuinfo
```

**VEYA**

```bash
pip install -r requirements.txt
```

### 3. Programı Çalıştırın
```bash
python fsocietymn.py
```

## 🚀 Hızlı Başlangıç

1. **Terminal/CMD açın**
2. **Dosya klasörüne gidin:**
   ```bash
   cd "dosya/yolu"
   ```
3. **Kütüphaneleri yükleyin:**
   ```bash
   pip install requests psutil py-cpuinfo
   ```
4. **Çalıştırın:**
   ```bash
   python fsocietymn.py
   ```

## 🎮 Kullanım

Program çalıştırıldığında FSOCIETY banner'ı ve ana menü görünecektir:

```
🔐 FSOCIETY SİBER GÜVENLİK TOOLKIT 🔐
====================================
  TOPLAM 54 FARKLI SİBER GÜVENLİK ARACI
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

Her kategoride ilgili araçlar bulunmaktadır. Menüler arası geçiş kolaydır ve her araç detaylı açıklamalarla birlikte gelir.

## ⚠️ Önemli Uyarılar

- Bu araçlar **sadece eğitim ve yasal güvenlik testleri** için tasarlanmıştır
- Araçları sadece **kendi sistemlerinizde** veya **yazılı izniniz olan sistemlerde** kullanın
- Yetkisiz sistemlerde kullanım **yasadışıdır** ve **cezai sorumluluk** doğurur
- Kullanıcı tüm yasal sorumluluğu kabul eder

## 🛡️ Etik Kullanım

Bu toolkit etik hacking ve güvenlik araştırmaları için geliştirilmiştir. Lütfen:

- ✅ Sadece kendi sistemlerinizde test yapın
- ✅ Yasal izin olmadan başkalarının sistemlerini taramayın
- ✅ Güvenlik açıklarını sorumlu bir şekilde bildirin
- ❌ Kötü niyetli amaçlarla kullanmayın

## 📋 Sistem Gereksinimleri

- **Python:** 3.6 veya üzeri
- **İşletim Sistemi:** Windows, Linux, macOS
- **RAM:** Minimum 512 MB
- **Disk Alanı:** 50 MB
- **İnternet Bağlantısı:** Web testleri için gerekli

## 📚 Gerekli Kütüphaneler

```
requests>=2.25.1
psutil>=5.8.0
py-cpuinfo>=8.0.0
```

## 🔧 Sorun Giderme

### Yaygın Hatalar

**"Module not found" Hatası:**
```bash
pip install requests psutil py-cpuinfo
```

**"Permission denied" Hatası:**
- Windows: Yönetici olarak çalıştırın
- Linux/Mac: `sudo` kullanın

**"Connection timeout" Hatası:**
- İnternet bağlantınızı kontrol edin
- Güvenlik duvarı ayarlarını kontrol edin

## 🌟 Özellikler

- ✅ **Tam Türkçe Arayüz**
- ✅ **54 Farklı Güvenlik Aracı**
- ✅ **Profesyonel Sonuçlar**
- ✅ **Kolay Kullanım**
- ✅ **Detaylı Raporlama**
- ✅ **Cross-Platform Uyumluluk**
- ✅ **Sürekli Güncelleme**

## 📞 Destek

Sorunlarınız için:
1. README.md dosyasını okuyun
2. KULLANIM_KILAVUZU.md'yi inceleyin
3. GitHub Issues kullanın

## 🔄 Güncellemeler

Program düzenli olarak güncellenir:
- Yeni araçlar eklenir
- Mevcut araçlar iyileştirilir
- Güvenlik yamaları uygulanır

## 📄 Lisans

Bu proje eğitim amaçlı olarak geliştirilmiştir. Ticari kullanım için izin gereklidir.

---

**⚠️ DİKKAT: Bu araçları sadece yasal ve etik amaçlarla kullanın!**

**🎯 FSOCIETY - "We are Anonymous. We are Legion. We do not forgive. We do not forget."**