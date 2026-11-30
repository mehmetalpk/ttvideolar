// tools/kanallar/ortak/kanallar_karaoke_patch.js yaması — 30.11.2026 (yeniden yazıldı)
// Kurulum: bu dosyayı tools/kanallar/ortak/kanallar_karaoke_patch.js olarak koy (pipe.py build adımı wordcaps.js.txt varsa EXTRA parçalarından SONRA ekler).
// Etki: common.js.txt'deki karaoke(gt) kelime listesini (c0.words) ve vurgu zamanlarını (c0.st) CAP'ten okur; CAP'i hece-tahminli dağıtım yerine
// gerçek kelime zamanlı WORDCAPS ile yerinde değiştirir (CAP const olduğu için dizi içeriği değiştirilir). Büyüme animasyonu yok: balon s anında tam boyda çizilir.
if(typeof WORDCAPS!=='undefined'&&Array.isArray(WORDCAPS)&&WORDCAPS.length){CAP.length=0;WORDCAPS.forEach(c=>CAP.push(c));}
