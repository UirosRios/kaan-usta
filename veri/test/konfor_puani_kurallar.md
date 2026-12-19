# Konfor puanı incelemesi: kurallar (19 Aralık 2026)

Keşif amaçlı, ön kayıtta yok. Kullanıcının isteği: konfor puanı üzerine ilk üç öneri (kıyas tabanı, sıralama mı ölçek
mi, tutarlılık). Algoritma 1.0 değişmez; çıkacak her öneri yalnız "2.0 önerisi" olur ve yeni bir test gecesiyle sınanır.

**Kurallar yazılmadan önce görülenler:** test gecesi raporundaki tam uyum 10 / 31, ±1 içinde 29 / 31, ortalama mutlak
fark 0,74. Hızlı bir hesapla: her geçişe "2" demek tam 14, ±1 29, ortalama fark 0,61 veriyor; geçiş düzeyinde Spearman
0,38 (permütasyon p 0,033); iki geçişli 14 sokağın 12'sinde sürücü, 9'unda Claude gidişe ve dönüşe aynı puanı vermiş.
Aşağıdaki öteki ölçüler bu dosya gönderildikten sonra hesaplanır.

**Veri:** test gecesi (1-2 Aralık), 31 geçiş, 17 sokak. Sürücü puanı `insan_puanlar` (`durum` = puanlandi), Claude puanı
`claude_puanlar` (`puan`, `puan_ondalik`, `indeks_ms2`). Ortalama hız ve RMS, `tespit.konfor`'un donmuş koduyla ham
dosyadan yeniden hesaplanır; indeks dosyadakiyle aynı çıkmalı. Geliştirme verisi (25 ve 28 Kasım, 19 geçiş) yalnız
karşılaştırma için yanına konur (puan çevirisi onunla ayarlandı, iyimserdir).

## 1. Kıyas tabanı

- **Ölçüler:** tam uyum, ±1 içinde, ortalama mutlak fark, ortalama fark (Claude − sürücü), karesel ağırlıklı kappa
  (1-5 sınıfları), Spearman sıra ilişkisi; 5 × 5 çapraz çizelge.
- **Tabanlar:** (a) her geçişe test gecesinde sürücünün en sık verdiği puanı demek (cevabı bilen, iyimser taban);
  (b) her geçişe geliştirme verisinde sürücünün en sık verdiği puanı demek (cevabı bilmeyen taban; eşitlikte küçük
  puan); (c) Claude puanlarını geçişler arasında rastgele karıştırmak (10 000 tekrar, tohum 1): beklenen değerler ve
  gözlenenin p'si (tek yönlü, rastgele karıştırmanın en az gözlenen kadar iyi çıkma payı).
- **Sokak düzeyi:** 17 sokakta geçişlerin ortalaması (sürücü puanı ve Claude ondalık puanı); Spearman + permütasyon,
  ortalama mutlak fark. Geçişler bağımsız olmadığı için geçiş düzeyindeki p'ler iyimserdir; sokak düzeyi daha dürüsttür.

## 2. Sıralama mı, ölçek mi?

- Spearman(sürücü puanı, −ln indeks), geçiş ve sokak düzeyinde; yuvarlanmış Claude puanının Spearman'ıyla yan yana.
- Sürücünün verdiği her puan için Claude ondalık puanının ortancası ve aralığı (puanlar sıkışıyor ya da kayıyor mu?).
- Geliştirmedeki çeviri doğrusu (puan = 9,89 − 3,43 × ln indeks) ile test noktaları aynı grafikte; test noktalarına en
  küçük kareler doğrusu yalnız betimleme için.
- **Okuma:** indeks sokakları doğru sıralıyor ama puanlar kaymış ya da sıkışmışsa sorun 1-5 çevirisinde; sıralama zayıfsa
  sorun indeksin kendisinde.

## 3. Tutarlılık

- İki geçişli 14 sokakta gidiş ile dönüş: sürücünün ve Claude'un aynı puanı verdiği sokak sayısı, Claude ondalık puan
  farkı; bu farkın hız farkı ve RMS farkıyla ilişkisi (Spearman, betimleme).
- Algoritmanın sürücüyle uyumu, sürücünün kendi kendisiyle uyumuyla karşılaştırılır (tavan).
- Geliştirmede üç geçişli sokaklar ikincil olarak yanına konur.
