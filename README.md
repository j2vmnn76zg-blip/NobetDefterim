# Nöbet Defteri

Vardiya ve nöbet takibi için Capacitor tabanlı mobil uygulama.

## iOS simülatör derlemesi
1. GitHub deposunda **Actions** sekmesini açın.
2. **iOS Simulator Build** iş akışını seçin.
3. **Run workflow** ile başlatın.
4. Tamamlandığında **nobet-defteri-ios-simulator** artifact'ini indirin.

Bu çıktı yalnızca iOS Simulator içindir; gerçek iPhone'a kurulamaz ve App Store'a gönderilemez.

## App Store / TestFlight
Gerçek cihaza dağıtım için Apple Developer Program üyeliği, App Store Connect kaydı, kullanılabilir bir Bundle ID, Apple Distribution sertifikası ve provisioning profile gerekir. Bunlar olmadan imzalı IPA oluşturulmaz.

`com.nobetdefterim.app` geçici Bundle ID'dir; dağıtımdan önce Apple Developer hesabında uygunluğu doğrulanmalıdır.

Uygulama kayıtları cihaz içinde tutulur. Hava durumu ve namaz vakitleri özellikleri kullanıldığında Open-Meteo ve Aladhan servislerine istek gönderilir. Uygulama hesabı veya bulut eşitlemesi yoktur; silinmesi yerel kayıtların kaybına yol açabilir.
