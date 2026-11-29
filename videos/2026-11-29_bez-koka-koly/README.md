# Минус Кока-Кола — что будет, если она исчезнет с лица Земли

Версия 2: 63.7 с, 1920×1080, 60 fps, H.264 + AAC. Озвучка — ElevenLabs, голос Tatyana Voloshina (озвучено на сайте ElevenLabs); плюс субтитры, процедурная музыка и SFX. Сделан скиллом OBSION Motion.

Как голос подогнан под видео: `tools/warp.py` выравнивает запись по тексту (ElevenLabs forced alignment). `tools/place_voice.py` режет её по фразам и ставит каждую фразу на её место в сцене; длинные фразы ускоряются не больше чем на 8 %. Если и этого мало, следующие фразы сдвигаются, и картинка в этом месте растягивается (`art/warp.js`, скорость 0.78–1.11×). Субтитры и звуки едут вместе с картинкой.

- `minus-koka-kola.mp4` — ролик (голос Татьяны).
- `index.html` — исходник: детерминированная сцена (`?t=секунды` или `window.__seek(t)`), сама проигрывается в браузере.
- `plan/creative.md` — промпт, идея, запрещённые приёмы, сюрпризы, семя и урожай.
- `plan/voiceover.md` — текст озвучки; `voice/words.json` — тайминги слов (из ElevenLabs alignment); `voice/mix.sh` — микс.
- `plan/sources.csv`, `source-media/real/CATALOG.md` — каждое утверждение и откуда оно взято.
- `chunks/run3.sh` — рендер тремя параллельными кусками, затем склейка и мастеринг до −14 LUFS.
- `voice/vo_raw.mp3` — первая озвучка (Brian), от неё взята исходная разметка времени (`voice/words.json`).

## Сюжет
Сквозной герой — кольцо-открывашка. Оно выдёргивает Кока-Колу из мира.
1. 0–5.4 с — кольцо открывает банку («пшш») и выдёргивает её из листа. Остаётся дыра в форме банки.
2. 5.4–16.4 с — 2 200 000 000 порций в день, 240 булавок на карте. Серыми с самого начала были только Куба и КНДР. Кольцо срывает все булавки, и теперь весь мир такой.
3. 16.4–22 с — 700 фигурок по 1 000 человек у конвейера. Бутылки исчезают, люди сереют.
4. 22–33.5 с — Россия: пресс-релиз 8 марта 2022, полка пустеет. Календарь листается на август, приходит «Добрый» (заметка «Медузы»). Стикер «А что, так можно было?».
5. 33.5–43.2 с — кольцо тянет шубу Санты, она пружинит обратно: миф. Об этом пишет сама компания.
6. 43.2–55 с — пляж: каждая девятая этикетка красная (11 %, Science Advances 2024). Кольцо их выдёргивает.
7. 55–62.6 с — отъезд на всю доску, затем возврат к дыре из первого кадра. В неё падает банка без имени, кольцо садится на неё, и снова «пшш».

## Источники (скриншоты сняты 29.11.2026)
- The Coca-Cola Company, About: https://investors.coca-colacompany.com/about
- Coca-Cola FAQ, bottling partners and employees: https://www.coca-cola.com/us/en/about-us/faq/how-many-bottling-partners-and-employees-are-part-of-coca-cola-s
- Пресс-релиз «The Coca-Cola Company Suspends its Business in Russia», 08.03.2022: https://www.coca-colacompany.com/media-center/coca-cola-company-suspends-business-russia
- «Медуза», 26.08.2022: https://meduza.io/news/2022/08/26/coca-cola-v-rossii-budet-prodavatsya-pod-brendom-dobryy-kola
- Haddon Sundblom and the Coca-Cola Santas: https://www.coca-colacompany.com/about-us/history/haddon-sundblom-and-the-coca-cola-santas
- Cowger et al., «Global producer responsibility for plastic pollution», Science Advances, 2024: https://pmc.ncbi.nlm.nih.gov/articles/PMC11042729/
- Куба и КНДР: Statista, https://www.statista.com/chart/26078/countries-that-dont-legally-sell-coca-cola

## Ассеты
- Шрифты PT Serif, Golos Text и Caveat — Google Fonts, SIL OFL.
- Текстуры бумаги и стены взяты из прошлого проекта, они сгенерированы кодом.
- Карта — Natural Earth (world-atlas@2.0.2, общественное достояние).
- Банки, кольцо, Санта и мусор нарисованы в SVG; логотипов нет.
- Звук сгенерирован процедурно (`sfx.js`, добавлены `fizz` и `clink`). Голос — ElevenLabs (Tatyana Voloshina, библиотека голосов ElevenLabs).
- Сгенерированных ИИ картинок нет.
