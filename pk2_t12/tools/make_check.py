# Builds the verification appendix for the reviewer: footnote map + verified figures and pinpoints.
# Usage: python3 tools/make_check.py fnmap.json out.docx
import json
import sys

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.shared import Cm, Pt

rows = json.load(open(sys.argv[1], encoding='utf-8'))
doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = Cm(29.7), Cm(21.0)
for side in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, side, Cm(1.5))
st = doc.styles['Normal']
st.font.name = 'Times New Roman'
st.font.size = Pt(11)


def para(text, bold=False, size=None):
    p = doc.add_paragraph()
    r = p.add_run(text)
    r.bold = bold
    if size:
        r.font.size = Pt(size)
    return p


def table(header, data, widths):
    t = doc.add_table(rows=1, cols=len(header))
    t.style = 'Table Grid'
    t.autofit = False
    for i, w in enumerate(widths):
        t.columns[i].width = Cm(w)
    for i, h in enumerate(header):
        c = t.rows[0].cells[i]
        c.text = ''
        c.paragraphs[0].add_run(h).bold = True
    for row in data:
        cells = t.add_row().cells
        for i, v in enumerate(row):
            cells[i].text = str(v)
    for row in t.rows:
        for i, w in enumerate(widths):
            row.cells[i].width = Cm(w)
    return t


para('Сверка сносок, цифр и пинпойнтов к работе Нишонова С. Х. «Защита больниц, образовательных учреждений и гражданской инфраструктуры во время вооружённых конфликтов»', bold=True, size=13)
para('Этот файл не входит в работу. Он нужен, чтобы проверить сноски и точные ссылки по первоисточникам.')

para('1. Нумерация сносок', bold=True, size=12)
para('В файле docx все 219 сносок являются автоматическими сносками Word, номера идут подряд с 1 до 219 и не повторяются, ручных верхних индексов нет. '
     'Если текст извлекать из PDF, номера сносок и переносы строк путаются, отсюда «повторы» и «маркеры внутри слов». '
     'Номера сдвигаются при каждой правке текста, поэтому ниже для пар источников из замечаний показаны их номера в итоговом файле. У каждого источника свой номер. В разделе 4 дана полная карта всех сносок.')
check = {r['n']: r for r in rows}


def find(section_prefix, source_part, before_part=''):
    for r in rows:
        if r['section'].startswith(section_prefix) and source_part in r['source'] and before_part in r['before']:
            return r
    raise SystemExit('not found: ' + section_prefix + ' ' + source_part)


pairs = [
    (('1.2', 'Женевская конвенция об улучшении', 'ни при каких'), ('1.4', 'Political Declaration')),
    (('2.3', 'Trial Chamber VI. The Prosecutor v. Bosco'), ('2.5', 'Доклад Независимой международной комиссии')),
    (('3.1', 'Kolb R.'), ('3.3', 'Eritrea')),
    (('4.2', 'Benedek'), ('4.7', 'Сборник договоров')),
    (('5.1', 'Римский статут'), ('5.3', 'императивных')),
]
data = []
for a_, b_ in pairs:
    for spec in (a_, b_):
        r = find(*spec)
        data.append([r['n'], r['section'], r['before'], r['source']])
table(['№', 'Раздел', 'Слова перед сноской', 'Источник'], data, [1.2, 5.5, 9.0, 11.0])
para('В разделе 5.2 после слов «с решением командира определённого уровня» и в разделе 3.4 после слов «влияет на оценку» сносок нет, это места переноса строки в PDF.')

para('2. Точные цифры и пинпойнты, сверенные с первоисточниками', bold=True, size=12)
V = [
 ['Введение, 2.5', '41 370 нарушений, рост на четверть', 'Доклад Генсекретаря A/79/878, п. 5', '“a staggering 25 per cent surge in the number of grave violations … The United Nations verified 41,370 grave violations”'],
 ['Введение, 4.6', 'Рост нападений на школы на 44 %', 'Пресс-релиз Канцелярии СПГС, 19.06.2025', '“Most grave violations showed an increase in 2024, including attacks on schools (44%)”'],
 ['Введение, 2.5', '3623 случая, +15 %, максимум за всё время', 'SHCC 2025, с. 7', '“3,623 incidents in 2024, marking a 15% increase from 2023”; “Never before has the Safeguarding Health in Conflict Coalition (SHCC) recorded such a high number”'],
 ['Введение, 4.6', 'Около 6000 случаев, восемь в день', 'GCPEA, Executive Summary 2024, с. 9 и 11 (печатные страницы)', '“GCPEA identified around 6,000 reported attacks”; “On average, eight attacks on education or cases of military use were recorded daily over the past two years.”'],
 ['4.6', 'Более 1000 случаев военного использования', 'GCPEA, с. 10', '“rising to over 1,000 incidents”'],
 ['4.6', 'Украина около 700, Палестина не менее 640 нападений на школы за 2022–2023 гг.', 'GCPEA, с. 14', '“Ukraine experiencing around 700 attacks and Palestine at least 640”'],
 ['4.6', 'Ягодное, более 350 жителей, не менее 70 детей', 'GCPEA, с. 11', '“holding more than 350 villagers in the basement, including at least 70 children”'],
 ['2.5', 'Украина 862, Израиль и ОПТ 502, Гаити 154 нападения на школы и больницы, проверенные ООН за 2024 г.', 'A/79/878, п. 218, 103, 76', '“Some 862 attacks on schools (559) and hospitals (303)”; “Attacks on 502 schools (148) and hospitals (354)”; “Attacks on 154 schools (98) and hospitals (56)”'],
 ['2.5', 'Страны с наибольшим числом всех грубых нарушений', 'A/79/878, п. 7', '“Israel and the Occupied Palestinian Territory (8,554), the Democratic Republic of the Congo (4,043), Somalia (2,568), Nigeria (2,436) and Haiti (2,269)”'],
 ['Введение, 4.2', 'Мариуполь, 390 коек, 3 погибших, около 17 раненых', 'Доклад ОБСЕ, с. 46', '“with 390 beds was seriously damaged by an attack, which resulted in 3 deaths and some 17 injuries”'],
 ['4.2, 5.4', 'Снимки не совпадают со зданиями в радиусе 1 км, предупреждения и срока не было', 'Доклад ОБСЕ, с. 47', '“does not align with any of the buildings within 1 km of the hospital”; “No effective warning was given and no time-limit set.”'],
 ['4.3', '22 из 38 больниц не работали, разрушение большей части больниц', 'Доклад УВКПЧ, с. 3, п. 1', '“22 out of 38 hospitals across Gaza had been rendered non-functional, according to the Ministry of Health of the State of Palestine”'],
 ['2.5, 4.3', 'Стандарт разумных оснований, комментарии сторон 19 и 20 декабря', 'Доклад УВКПЧ, с. 3, п. 2', '“the “reasonable grounds” standard of proof has been met”; “responded with comments on 19 and 20 December, respectively”'],
 ['4.3', 'Вторая операция в аш-Шифе 18.03–1.04.2024, полные руины, ответственность не установлена', 'Доклад УВКПЧ, с. 8, п. 12–13', '“between 18 March and 1 April 2024, leaving it and its vicinity in complete ruin”; “OHCHR has not been able to attribute responsibility for the damage.”'],
 ['4.3', 'Операция 3–24 ноября 2023 г., анимации туннелей, предупреждение Израиля, нет доказательств для проверки', 'Доклад УВКПЧ, с. 10, п. 15–16', '“insufficient information has so far been made publicly available”; “a specific warning to cease all military activities”; “the operation between 3 and 24 November”'],
 ['4.3', 'Больница, утратившая особую защиту, атакуется лишь как военный объект и после предупреждения', 'Доклад УВКПЧ, с. 18, п. 37', '“A hospital which has lost its special protection cannot be attacked unless it also fulfils the criteria to be considered a military objective”'],
 ['2.5, 4.4', 'Заявление 10.10.2022, не менее 13 волн, 20 из 24 областей', 'A/HRC/52/62, п. 40–41', '“at least 13 waves of attacks between 10 October 2022 and 1 February 2023”; “affecting 20 of the 24 provinces in Ukraine”'],
 ['2.5, 4.4, 5.4', 'Несоразмерность, военное преступление, возможное преступление против человечности', 'A/HRC/52/62, п. 43', '“disproportionate and that they constituted the war crime of excessive incidental death, injury or damage”'],
 ['4.5', 'ЗАЭС, военные на станции и обстрелы рядом', 'A/HRC/52/62, п. 18', '“The deployment of military personnel and assets at the facility … has sparked fears of a major nuclear accident.”'],
 ['4.6', 'Более 3000 учебных заведений повреждены или разрушены', 'A/HRC/52/62, п. 26', '“more than 3,000 educational institutions”'],
 ['2.4', 'Семь бомб на электростанцию Хиргиго', 'Решение КПЭЭ, RIAA XXVI, п. 111', '“two Ethiopian jet aircraft dropped seven bombs that hit and seriously damaged the Hirgigo Power Station”'],
 ['2.4', '160 участников без оговорок к ст. 52', 'Решение КПЭЭ, п. 113', '“none of the 160 Parties to that Protocol has attached … a reservation or statement of interpretation”'],
 ['2.4, 5.3', 'Харсиле, нарушение и сатисфакция', 'Решение КПЭЭ, п. 98–105', '“that finding, by itself, shall be satisfaction to Eritrea for that violation”'],
 ['2.4, 3.6, 5.4', 'Особое мнение Председателя Х. ван Хаутте', 'Решение КПЭЭ, особое мнение, п. 3–4, 6–8, 10', '“The burden of proof lies upon the party that must justify the military action.”; “International law does not permit bombing first and justification later.”'],
 ['2.2', 'Ошибка права, ограничение по времени и средствам', 'Галич, решение АП, п. 344, 346', '“that loss of protection is not instantaneous”; “the Trial Chamber erred in law”; “only as long as it is reasonably necessary”'],
 ['2.2', 'Калибры 20 и 40 мм, обстрелы до огня из больницы', 'Галич, решение АП, п. 348–349', '“direct hits by 40 mm and 20 mm anti-aircraft artillery”; “the SRK had fired on the hospital before there was ever any firing from it”'],
 ['2.2', 'Стругар, пункты 4 и 5, срок 7,5 лет', 'Стругар, решение АП, п. 328–330, 332, 393', '“enters a conviction under Counts 4 and 5 respectively”; “a single sentence of seven and a half years of imprisonment”'],
 ['2.3', 'Нтаганда, разграбление больницы не является нападением', 'Нтаганда, решение СП, п. 1140–1142', '“does not consider that pillaging of protected objects, in particular in this case of the Mongbwalu hospital, is an ‘act of violence against the adversary’”'],
 ['2.3', 'Апелляция прокурора отклонена большинством', 'Нтаганда, решение АП, с. 416–425', '“the Appeals Chamber by majority, Judge Ibáñez Carranza dissenting, rejects the Prosecutor’s appeal”'],
 ['2.3, 4.4', 'Ордера по энергосистеме Украины, разумные основания', 'Пресс-релиз МУС, 05.03.2024', '“there are reasonable grounds to believe that the alleged strikes were directed against civilian objects”'],
 ['2.2', 'Комитет по НАТО, телецентр и выводы', 'Доклад комитета, п. 75–76, 90–91', '“relying essentially upon public documents”; “recommends that no investigation be commenced”'],
 ['2.1', 'Кардинальные принципы, нерушимые нормы обычного права', 'МС ООН, ядерное оружие, п. 78–79', '“The cardinal principles contained in the texts constituting the fabric of humanitarian law”'],
 ['2.1, 5.3', 'Права человека в конфликте, erga omnes, общая ст. 1', 'МС ООН, стена, п. 106, 155–159', '“the protection offered by human rights conventions does not cease in case of armed conflict”; “certain obligations erga omnes”'],
 ['1.1, 2.2', 'Обычные нормы о гражданских объектах во внутренних конфликтах', 'Тадич, решение АП 1995, п. 127', '“protection of civilian objects, in particular cultural property”'],
 ['3.1', 'Формула 1906 г. и английские слова 1929 г.', 'Конвенция 1906 г., ст. 7; Комментарий МККК 2016, п. 1838', '“des actes nuisibles à l’ennemi”; “The 1929 Geneva Convention introduced a minor change … ‘acts harmful to the enemy’ for the first time”'],
 ['3.1', 'Подготовительные материалы 1949 г., две формулы', 'Комментарий МККК, п. 1840', '“a controversy over whether to adopt the concept of ‘acts harmful to the enemy’ or that of ‘acts incompatible with their humanitarian duties’”'],
 ['3.1', 'Трудно представить, что объект не станет военным', 'Комментарий МККК, п. 1847; Журдан, с. 409', '“it is hard to conceive of circumstances in which the commission of an ‘act harmful to the enemy’ would not transform the facility in question into a military objective”'],
 ['1.6', 'Оговорка относится только к сроку', 'Комментарий МККК, п. 1848', '“not subject to the caveat ‘in all appropriate cases’, as this comes after the further requirement of naming a reasonable time limit”'],
 ['1.2, 3.2, 5.2', 'Цель и форма предупреждения, разумный срок, огонь из окон', 'Комментарий МККК, п. 1849–1852', '“to terminate such act, or … to ultimately allow for safe evacuation of the wounded and sick”; “it must reach those committing”; “fire could be returned without delay”; “long enough to achieve the purpose of a warning”'],
 ['1.5', 'Раненые после утраты защиты', 'Комментарий МККК, п. 1854', '“Wounded and sick persons must be spared”'],
 ['1.6', 'Поведение негосударственных субъектов не является практикой', 'КМП 2018, вывод 5, п. 2; вывод 9', '“Other conduct, including by non-State actors, does not constitute subsequent practice under articles 31 and 32.”'],
 ['5.3', 'Вина не нужна', 'Комментарий к Статьям 2001, ст. 2, п. 10', '“it is only the act of a State that matters, independently of any intention”'],
 ['5.3', 'Некоторые гуманитарные конвенции исключают военную необходимость', 'Комментарий к ст. 25, п. 19, 21', '“certain humanitarian conventions applicable to armed conflict expressly exclude reliance on military necessity” (сами конвенции Комиссия не называет, конкретные статьи указаны в работе)'],
 ['5.3', 'Основные нормы МГП как императивные', 'Комментарий к ст. 40, п. 5; КМП 2022, вывод 23 и приложение', '“it would also seem justified to treat these as peremptory”; “(d) the basic rules of international humanitarian law”'],
 ['1.2, 2.2, 3.1', 'Утрата особой защиты сама по себе не разрешает нападения', 'Журдан, с. 408–409, 423–424', '“protection does not in itself permit attack, unless the general protection is also lost”; “non-violent measures”'],
 ['3.4', 'Разумно предвидимые отражённые последствия', 'Робинсон и Ноле, с. 107 (аннотация)', '“legally obliged to take into account the reasonably foreseeable reverberating effects of an attack”'],
 ['1.6', 'Определение у Колба и Накашимы', 'Колб и Накашима, с. 1171 (аннотация)', '“contrary to good faith and for hostile purposes or with effects which harm the adverse party”'],
 ['3.1, 5.2', 'Больница не единый военный объект', 'Колб и Накашима, с. 1196, 1198, цит. по Журдану, с. 424', '“a medical service cannot be automatically considered as a single military objective”'],
 ['4.7', 'Узбекистан подписал Римский статут 29.12.2000, не ратифицировал', 'Сборник договоров ООН, гл. XVIII.10, таблица участников', 'Строка таблицы: Uzbekistan — Signature 29 Dec 2000 — графа ратификации пустая. Багамы подписали в тот же день.'],
 ['4.7', 'Текст ст. 152 УК, срок 10–20 лет, постановление № 946-XII', 'lex.uz, ст. 152 УК РУз и справка к ней', '«…выражающееся в истязаниях… а равно отдача приказа о совершении таких действий — наказывается лишением свободы от десяти до двадцати лет»'],
 ['4.7', 'Мероприятие 17.12.2024 с посольством Швейцарии и МККК', 'Пресс-релиз МККК от 17.12.2024', '«в партнерстве с Посольством Швейцарской Конфедерации в Республике Узбекистан»; «презентация перевода Женевских конвенций 1949 года и Дополнительных протоколов к ним»'],
 ['4.7, 5.5', 'План действий 24.07.2026 и его четыре направления', 'Сайт Национального центра, nhrc.uz/ru/news/m17982', '«совершенствование законодательства и правоприменительной практики в сфере международного гуманитарного права»'],
 ['4.7', 'Семинар 3–4.12.2025', 'Пресс-релиз МККК от 06.12.2025', '«3–4 декабря 2025 года в Ташкенте состоялся Восьмой региональный семинар»'],
 ['4.7', '123 государства одобрили Декларацию о безопасности школ', 'ssd.protectingeducation.org/endorsement', '“The Safe Schools Declaration has been endorsed by 123 States”'],
]
table(['Раздел работы', 'Что утверждается', 'Источник и точное место', 'Текст источника'], V, [2.3, 6.5, 6.0, 11.9])

para('3. Что убрано или смягчено, потому что подтвердить по первоисточнику не удалось', bold=True, size=12)
for s in [
    'Пинпойнт «с. 1181–1184» у Колба и Накашимы убран, вместо него ссылка на проверенную с. 408 статьи Журдана.',
    'Пинпойнт «п. 216–220» решения Международного Суда по делу Конго против Уганды убран, оставлена общая ссылка на решение, так как текст с сайта Суда недоступен для проверки.',
    'Фраза о болезнях и смертях спустя дни и недели у Робинсона и Ноле переписана строго по аннотации на с. 107.',
    'Пинпойнты сводки GCPEA исправлены на печатные номера страниц, раньше стояли номера страниц PDF-файла, где на одной странице две печатные.',
    '«Единственное арбитражное толкование» заменено на «одно из немногих». «Исчерпывающий перечень» в ст. 152 заменён выводом из слов нормы «выражающееся в».',
]:
    doc.add_paragraph(s, style='List Bullet')

para('4. Полная карта сносок', bold=True, size=12)
table(['№', 'Раздел', 'Слова перед сноской', 'Источник, начало описания'],
      [[r['n'], r['section'], r['before'], r['source']] for r in rows], [1.2, 5.5, 9.0, 11.0])
doc.save(sys.argv[2])
print('saved', sys.argv[2])
