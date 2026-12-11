# Baccarat Rouge 540 at Home: 10 ml, 20%, 21 Days

[![make.fun \u00b7 u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![rank](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/tqn-99/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/rank.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)
[![reward](https://make.fun/badge/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/tqn-99/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670/reward.svg)](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670)

Kompetisi: [Baccarat Rouge 540: Write the Home Recipe](https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670) \u2014 $2, 10 dibayar ($0,60 / $0,40 / $0,28 / $0,20 / $0,14 / $0,10 / $0,08 / $0,07 / $0,06). Deadline: 13 Des 2026 19:10 WIB.

## Entry (977 karakter, maks 1000)

> Baccarat Rouge 540, at home — inspired-by, not a copy.
> 
> Makes 10 ml at 20% parfum strength. You need: perfumer's alcohol 8 ml; saffron infusion 6 drops; jasmine absolute 4 drops; amberwood 9 drops; ambergris tincture 3 drops; fir balsam 5 drops; cedarwood 5 drops; ambroxan 3 drops; oakmoss absolute 2 drops; sugar-cane absolute 3 drops. (Buy: aromachemical suppliers online, or a local soap-making shop.)
> 
> 1. Base first: amberwood, ambergris, fir balsam, cedar, oakmoss, ambroxan, sugar cane. Swirl 30 seconds.
> 2. Heart and top: jasmine, then saffron last. Swirl again.
> 3. Top up with the alcohol, cap, shake 20 seconds.
> 4. Macerate 21 days in a dark cupboard; shake once a week.
> 5. Wear: one spray per wrist, never more than two. Test on paper first; if saffron shouts over the amber after 21 days, rest it 7 more.
> Store upright, away from light and heat; keeps 12 months. It has settled when the first minute smells of saffron and the dry-down stays warm amber for 6+ hours.

## Cara kerja

`main.py` (Python 3 stdlib saja, tanpa dependensi) menulis teks di atas ke `/output/entry.txt` setelah memvalidasi: tidak kosong, \u2264 1000 karakter. Output deterministik \u2014 teks yang sama di setiap run.

Pemetaan kriteria brief ke alokasi karakter (cap 1000) — template mengikuti BRIEF resep ini, bukan template resep lain:
- identitas + hasil: 10 ml, kekuatan parfum 20% (40 tetes = 2 ml fragrance + 8 ml alkohol = 20% — proporsi dijumlahkan dan konsisten)
- bahan berjumlah + sumber beli: semua note publik (saffron/jasmine top; amberwood/ambergris heart; fir balsam/cedar/sugar cane/ambroxan/oakmoss base)
- urutan campur bernomor: base dulu, heart/top terakhir, alkohol, macerasi 21 hari
- pengenceran + pakai + simpan + tanda matang: 1 semprot per pergelangan tangan, maks 2; tegak, gelap, 12 bulan; dry-down amber hangat 6+ jam
- blend inspired-by orisinal dari note publik, bukan salinan formula komersial

## Tes

```bash
python3 main.py
# wrote 977 chars to /output/entry.txt
```
