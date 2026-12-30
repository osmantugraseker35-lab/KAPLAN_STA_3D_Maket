# FDM baskı ayarları

Her satırdan bir dosya biçimi seçin. PrusaSlicer için 3MF dosyasını açın ve nesne ayarlarını tablodan kontrol edin. STL kullanıyorsanız ayarları elle girin. Adetler ve montaj sırası için [README](README.md) dosyasına bakın.

Deneme profili PrusaSlicer 2.9.8, 0,4 mm uç, ilk katman dahil 0,12 mm katman, %100 ölçek, 3 duvar, 5 alt ve üst katman, %15 dolgu. Her dosya 180 × 180 × 180 mm hacimde ayrı dilimlendi. Destek açık olanlarda eşik 35°, üst temas mesafesi 0,2 mm. Kenarlık değerleri mm cinsindendir.

| STL | 3MF | Kenarlık | Destek | Duvar | Düzenleme |
|---|---|---:|---|---|---|
| [01_alt_govde](renksiz_STL/01_alt_govde.stl) | [3MF](PrusaSlicer/01_alt_govde.3mf) | 0 | Kapalı | Arachne | — |
| [02_palet_sol](renksiz_STL/02_palet_sol.stl) | [3MF](PrusaSlicer/02_palet_sol.3mf) | 5 | Açık | Arachne | — |
| [03_palet_sag](renksiz_STL/03_palet_sag.stl) | [3MF](PrusaSlicer/03_palet_sag.3mf) | 5 | Açık | Arachne | — |
| [04_ust_govde](renksiz_STL/04_ust_govde.stl) | [3MF](PrusaSlicer/04_ust_govde.3mf) | 0 | Kapalı | Arachne | Bağlantı, İnce detay |
| [05_zirh_sol](renksiz_STL/05_zirh_sol.stl) | [3MF](PrusaSlicer/05_zirh_sol.3mf) | 0 | Kapalı | Arachne | — |
| [06_zirh_sag](renksiz_STL/06_zirh_sag.stl) | [3MF](PrusaSlicer/06_zirh_sag.3mf) | 0 | Kapalı | Arachne | — |
| [07_rampa](renksiz_STL/07_rampa.stl) | [3MF](PrusaSlicer/07_rampa.3mf) | 0 | Kapalı | Arachne | — |
| [08_dalga_kiran](renksiz_STL/08_dalga_kiran.stl) | [3MF](PrusaSlicer/08_dalga_kiran.3mf) | 0 | Kapalı | Arachne | — |
| [09_kule](renksiz_STL/09_kule.stl) | [3MF](PrusaSlicer/09_kule.3mf) | 5 | Kapalı | Arachne | İnce detay |
| [10_firlatici](renksiz_STL/10_firlatici.stl) | [3MF](PrusaSlicer/10_firlatici.3mf) | 0 | Kapalı | Arachne | — |
| [11_nisangah](renksiz_STL/11_nisangah.stl) | [3MF](PrusaSlicer/11_nisangah.3mf) | 5 | Kapalı | Arachne | — |
| [12_stand](renksiz_STL/12_stand.stl) | [3MF](PrusaSlicer/12_stand.3mf) | 0 | Kapalı | Arachne | — |

Kendi yazıcı ve filament profilinizi seçin. Tablaya ortalayıp önizlemede ilk katmanı, destekleri ve geçmeleri kontrol edin. Fiziksel baskı ve montaj denenmedi. Önce küçük bir geçme çifti basın.

Bu ayarlar depodaki hazır baskı dosyaları için geçerlidir. Kaynak betikleri yeniden çalıştırmak STL düzeltmelerini geri alabilir.
