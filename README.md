[English](#english) · [Türkçe](#turkce)

![3/4 görünüm](render_34.png)

![parçalar](render_parcalar.png)

![montaj kesitleri](render_montaj.png)

| ![ön yakın](render_detay_on.png) | ![üst yakın](render_detay_ust.png) |
|---|---|

| ![ön](render_on.png) | ![arka](render_arka.png) |
|---|---|

![yan](render_yan.png)

![üst](render_ust.png)

![stand](render_stand.png)

<a id="english"></a>

# FNSS KAPLAN STA tracked weapon carrier: 1:36 3D-printable model

> **Before printing** · [Current per-part settings and 3MF files](BASKI.md). If the orientation, support or brim advice below differs, use the current table.

> This is an unofficial hobby model. It is not connected with FNSS, SSB, the Turkish Armed Forces or any other organisation.
> Dimensions and details were taken from public pages and photos.

Static, exterior only. The tracked vehicle delivered to the TSK was modelled: 5 road wheels, drive sprocket at the front, idler at the rear, remote turret with two launchers, ramp and water propellers at the rear.

## Size

| | Real | Model |
|---|---|---|
| Length | 5.6 m | 155.9 mm |
| Width | 3.0 m | 83.9 mm |
| Height (top of turret camera) | 3.1 m | 87 mm |
| Road wheel diameter | about 0.58 m | 16 mm |

Length, width and height are from the [Army Recognition fact sheet](https://armyrecognition.com/military-products/army/anti-tank-systems-and-vehicles/tracked-anti-tank-vehicles/kaplan-sta-anti-tank-tracked-armored-vehicle-fnss-technical-data-fact-sheet). Antenna not included. Stand 168 x 99 mm.

## Parts

| STL | Part | Print orientation |
|---|---|---|
| `01_alt_govde` | lower hull between the tracks | underside on the bed |
| `02_palet_sol` | left track, one piece with the wheels | outer face on the bed, pins up |
| `03_palet_sag` | right track | same |
| `04_ust_govde` | upper hull, hatches, boxes, propellers, mirrors, antenna | underside on the bed |
| `05_zirh_sol` | left side armour plate (bolted) | flat face on the bed |
| `06_zirh_sag` | right side armour plate (with pioneer tools) | flat face on the bed |
| `07_rampa` | rear ramp | flat face on the bed |
| `08_dalga_kiran` | trim vane on the sloped front plate | flat face on the bed |
| `09_kule` | turret, machine gun, camera shelf | upright, base on the bed |
| `10_firlatici` | two launchers and commander's camera | upright, flat bottom on the bed |
| `11_nisangah` | sight box | upright |
| `12_stand` | stand | underside on the bed |

`renksiz_STL` is for single-colour printing. Camouflage and detail colours are in the `renkli_OBJ` and `renkli_GLB` files.

## Printing

0.4 mm nozzle, 0.12 mm layers, supports on only for `02_palet_sol`, `03_palet_sag`, off for all other parts ([BASKI.md](BASKI.md)). Gaps between track links, recesses behind the wheels (longest span about 15 mm) and socket ceilings print as bridges.
Not tried in a slicer. The antenna and mirrors are thin; take care when removing.

## Assembly

All joints have 0.13 mm clearance on each side. The plates have no pins and sit in their own pockets. Each side armour plate has a notch on the back and its pocket a key (in different places left and right).

1. Fit the left and right tracks to the lower hull from the side (D pin at the back, rectangular pin at the front).
2. Seat the upper hull on top of the lower hull.
3. Glue the side armour plates into their pockets. The one with pioneer tools goes right, the bolts-only one left. Detailed face outward; a plate fitted wrong or backwards stands at least 1 mm proud.
4. Glue the ramp at the rear (narrow edge up) and the trim vane on the sloped front plate (wide edge down).
5. Put the turret on the shaft. Do not glue it; it rotates.
6. Glue the launcher and sight to the turret (the D pins fit one way only).
7. Put the model on the stand.

## Estimates

- All dimensions except length, width and height were scaled from photos.
- No straight top-down photo was found. Positions of hatches, periscopes and vents are approximate.
- The launchers were made as level, simplified closed tubes; lattice arms are shown with triangular recesses.
- The shape and layout of the pioneer tools, the ramp door and propellers are simplified.
- Camouflage patches are not exact.
- The lower hull and inner face of the tracks are plain. The struts behind the track were added to shorten bridges.
- No company logo, lettering, licence plate or flag was added.

## Regenerating

`kaplan_sta.py` (manifold3d, numpy) produces the STLs; `kaplan_sta_blender.py` produces the colour models, the `.blend` file and the renders.

```
python kaplan_sta.py
blender --background --factory-startup --python kaplan_sta_blender.py -- .
```

## Photo sources

Used for reference only.

- [TURDEF, delivery news](https://turdef.com/article/kaplan-sta-anti-tank-vehicles-are-delivered-to-taf)
- [FNSS gallery](https://www.fnss.com.tr/uploads/images/media/gallery/1620073439_kaplan-sta-07.jpg)
- [DefenceTurk, 2020 delivery](https://www.defenceturk.net/wp-content/uploads/2020/07/fnss-kaplan-sta-silah-taşıyıcı-araç.jpg)
- [Turkish Defence Agency (rear view)](https://tdefenceagency.com/wp-content/uploads/2020/11/kaplan-sta-09-1024x684.jpg)
- [SavunmaSanayiST](https://www.savunmasanayist.com/wp-content/uploads/2020/07/KAPLAN.jpg)
- [C4Defence infographic](https://www.c4defence.com/wp-content/uploads/2018/04/9d1e2bbf-675d-41d5-8a56-ca029d50103f-700x375.jpg)

## Credits

Made by [osmantugraseker35-lab](https://github.com/osmantugraseker35-lab) and [Slimoo-Official](https://github.com/Slimoo-Official).

## License

Code is MIT (`LICENSE`), models and images are CC BY 4.0 (`LICENSE-MODELS`).

---

<a id="turkce"></a>

# FNSS KAPLAN STA paletli silah taşıyıcı araç: 1:36 3D baskı maketi

> **Baskı öncesi** · [Güncel parça ayarları ve 3MF dosyaları](BASKI.md). Aşağıdaki yön, destek veya kenarlık önerileri farklıysa güncel tabloyu kullanın.

> Resmi olmayan bir hobi maketidir. FNSS, SSB, Türk Silahlı Kuvvetleri ya da başka bir kurumla bağlantısı yoktur.
> Ölçüler ve ayrıntılar kamuya açık sayfa ve fotoğraflardan çıkarılmıştır.

Durağan, yalnız dış görünüş. TSK'ya teslim edilen paletli araç modellendi: 5 yol tekeri, önde cer dişlisi, arkada avara, iki lançerli uzaktan komutalı kule, arkada rampa ve su pervaneleri.

## Ölçüler

| | Gerçek | Maket |
|---|---|---|
| Boy | 5,6 m | 155,9 mm |
| En | 3,0 m | 83,9 mm |
| Yükseklik (kule kamerası üstü) | 3,1 m | 87 mm |
| Yol tekeri çapı | yaklaşık 0,58 m | 16 mm |

Boy, en ve yükseklik [Army Recognition bilgi sayfasından](https://armyrecognition.com/military-products/army/anti-tank-systems-and-vehicles/tracked-anti-tank-vehicles/kaplan-sta-anti-tank-tracked-armored-vehicle-fnss-technical-data-fact-sheet). Anten hariç. Stand 168 x 99 mm.

## Parçalar

| STL | Parça | Baskı yönü |
|---|---|---|
| `01_alt_govde` | paletler arasındaki alt tekne | alt yüzü tablada |
| `02_palet_sol` | sol palet, tekerlerle tek parça | dış yüzü tablada, pimler yukarı |
| `03_palet_sag` | sağ palet | aynı |
| `04_ust_govde` | üst gövde, kapaklar, sandıklar, pervaneler, aynalar, anten | alt yüzü tablada |
| `05_zirh_sol` | sol yan zırh plakası (cıvatalı) | düz yüzü tablada |
| `06_zirh_sag` | sağ yan zırh plakası (avadanlıklı) | düz yüzü tablada |
| `07_rampa` | arka rampa | düz yüzü tablada |
| `08_dalga_kiran` | ön eğik sacdaki dalga kıran | düz yüzü tablada |
| `09_kule` | kule, makineli tüfek, kamera rafı | dik, tabanı tablada |
| `10_firlatici` | iki lançer ve komutan kamerası | dik, düz altı tablada |
| `11_nisangah` | nişangâh kutusu | dik |
| `12_stand` | stand | alt yüzü tablada |

`renksiz_STL` tek renk baskı içindir. Kamuflaj ve ayrıntı renkleri `renkli_OBJ` ve `renkli_GLB` dosyalarındadır.

## Baskı

0,4 mm uç, 0,12 mm katman, destek yalnız `02_palet_sol`, `03_palet_sag` için açık, diğer parçalarda kapalı ([BASKI.md](BASKI.md)). Palet bakla araları, tekerlerin arkasındaki oyuklar (en uzun açıklık yaklaşık 15 mm) ve yuva tavanları köprü olarak basılır.
Dilimleyicide denenmedi. Anten ve aynalar incedir, sökerken dikkat edin.

## Montaj

Bütün geçmelerde her yanda 0,13 mm boşluk vardır. Plakalar pimsizdir, kendi ceplerine oturur. Yan zırh plakalarının arkasında birer oyuk, ceplerinde birer kama vardır (solda ve sağda farklı yerde).

1. Sol ve sağ paleti alt tekneye yandan takın (arkada D pim, önde dikdörtgen pim).
2. Üst gövdeyi alt teknenin üstüne oturtun.
3. Yan zırh plakalarını ceplerine yapıştırın. Avadanlıklı olan sağa, yalnız cıvatalı olan sola. Ayrıntılı yüz dışarı; yanlış ya da ters takılan plaka en az 1 mm dışarıda kalır.
4. Rampayı arkaya (dar kenarı üstte), dalga kıranı ön eğik saca (geniş kenarı aşağıda) yapıştırın.
5. Kuleyi milin üstüne koyun. Yapıştırmayın, döner.
6. Fırlatıcıyı ve nişangâhı kuleye yapıştırın (D pimler tek yönde girer).
7. Maketi standa koyun.

## Tahminler

- Boy, en, yükseklik dışındaki bütün ölçüler fotoğraflardan oranlandı.
- Tam üstten fotoğraf bulunamadı. Kapakların, periskopların, havalandırmaların yeri yaklaşıktır.
- Lançerler yatay ve sadeleştirilmiş kapalı tüp olarak yapıldı; kafes kollar üçgen oyuklarla gösterildi.
- Avadanlıkların biçimi ve dizilişi, rampa kapısı ve pervaneler sadeleştirildi.
- Kamuflaj lekeleri birebir değildir.
- Alt tekne ve palet iç yüzü basittir. Palet arkasındaki dikmeler köprüleri kısaltmak için eklendi.
- Firma logosu, yazı, plaka ve bayrak konmadı.

## Yeniden üretme

`kaplan_sta.py` (manifold3d, numpy) STL'leri, `kaplan_sta_blender.py` renkli modelleri, `.blend` dosyasını ve renderları üretir.

```
python kaplan_sta.py
blender --background --factory-startup --python kaplan_sta_blender.py -- .
```

## Fotoğraf kaynakları

Yalnız bakmak için kullanıldı.

- [TURDEF, teslimat haberi](https://turdef.com/article/kaplan-sta-anti-tank-vehicles-are-delivered-to-taf)
- [FNSS galeri](https://www.fnss.com.tr/uploads/images/media/gallery/1620073439_kaplan-sta-07.jpg)
- [DefenceTurk, 2020 teslimatı](https://www.defenceturk.net/wp-content/uploads/2020/07/fnss-kaplan-sta-silah-taşıyıcı-araç.jpg)
- [Turkish Defence Agency (arkadan)](https://tdefenceagency.com/wp-content/uploads/2020/11/kaplan-sta-09-1024x684.jpg)
- [SavunmaSanayiST](https://www.savunmasanayist.com/wp-content/uploads/2020/07/KAPLAN.jpg)
- [C4Defence bilgi görseli](https://www.c4defence.com/wp-content/uploads/2018/04/9d1e2bbf-675d-41d5-8a56-ca029d50103f-700x375.jpg)

## Emeği geçenler

Yapanlar: [osmantugraseker35-lab](https://github.com/osmantugraseker35-lab) ve [Slimoo-Official](https://github.com/Slimoo-Official).

## Lisans

Kod MIT (`LICENSE`), modeller ve görseller CC BY 4.0 (`LICENSE-MODELS`).
