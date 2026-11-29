# Реестр источников второй работы: ключ -> (группа, библиографическое описание, ссылка или None)
# Группы: 1 договоры и иные международные акты, 2 документы ООН и других организаций,
# 3 национальное законодательство и документы государств, 4 практика судов и комиссий,
# 5 материалы МККК, 6 научная литература и аналитика
U = 'https://undocs.org/ru/'
ICRC = 'https://ihl-databases.icrc.org/ru/ihl-treaties/'
ICJ = 'https://www.icj-cij.org/case/'
DOI = 'https://doi.org/'
SB = 'Сборник решений, консультативных заключений и постановлений Международного Суда'

S = {
 # 1. Договоры и иные международные акты
 'gc1': (1, 'Женевская конвенция об улучшении участи раненых и больных в действующих армиях. Заключена в Женеве 12 августа 1949 г.', ICRC + 'gci-1949'),
 'gc4': (1, 'Женевская конвенция о защите гражданского населения во время войны. Заключена в Женеве 12 августа 1949 г.', ICRC + 'gciv-1949'),
 'ap1': (1, 'Дополнительный протокол к Женевским конвенциям от 12 августа 1949 года, касающийся защиты жертв международных вооружённых конфликтов, Протокол I. Принят в Женеве 8 июня 1977 г.', ICRC + 'api-1977'),
 'ap2': (1, 'Дополнительный протокол к Женевским конвенциям от 12 августа 1949 года, касающийся защиты жертв вооружённых конфликтов немеждународного характера, Протокол II. Принят в Женеве 8 июня 1977 г.', ICRC + 'apii-1977'),
 'hague07': (1, 'Конвенция о законах и обычаях сухопутной войны и Положение о законах и обычаях сухопутной войны. Заключены в Гааге 18 октября 1907 г.', ICRC + 'hague-conv-iv-1907'),
 'hague54': (1, 'Конвенция о защите культурных ценностей в случае вооружённого конфликта. Заключена в Гааге 14 мая 1954 г.', ICRC + 'hague-conv-1954'),
 'hague99': (1, 'Второй протокол к Гаагской конвенции о защите культурных ценностей в случае вооружённого конфликта 1954 года. Принят в Гааге 26 марта 1999 г.', ICRC + 'hague-prot-1999'),
 'rome': (1, 'Римский статут Международного уголовного суда. Принят в Риме 17 июля 1998 г. Документ ООН A/CONF.183/9', U + 'A/CONF.183/9'),
 'crc': (1, 'Конвенция о правах ребёнка. Принята резолюцией Генеральной Ассамблеи ООН 44/25 от 20 ноября 1989 г.', U + 'A/RES/44/25'),
 'icescr': (1, 'Международный пакт об экономических, социальных и культурных правах. Принят Генеральной Ассамблеей ООН 16 декабря 1966 г.', None),
 'vclt': (1, 'Венская конвенция о праве международных договоров. Заключена в Вене 23 мая 1969 г.', 'https://www.un.org/ru/documents/decl_conv/conventions/law_treaties.shtml'),
 'ssd': (1, 'Декларация о безопасности школ. Открыта для присоединения на конференции в Осло 29 мая 2015 г.', 'https://ssd.protectingeducation.org/'),
 'guidelines': (1, 'Guidelines for Protecting Schools and Universities from Military Use during Armed Conflict. New York: Global Coalition to Protect Education from Attack, 2014', None),
 'ewipa': (1, 'Political Declaration on Strengthening the Protection of Civilians from the Humanitarian Consequences Arising from the Use of Explosive Weapons in Populated Areas. Dublin, 18 November 2022', None),

 # 2. Документы ООН и других международных организаций
 'sc1998': (2, 'Резолюция Совета Безопасности ООН 1998 от 12 июля 2011 г.', U + 'S/RES/1998%282011%29'),
 'sc2286': (2, 'Резолюция Совета Безопасности ООН 2286 от 3 мая 2016 г.', U + 'S/RES/2286%282016%29'),
 'sc2417': (2, 'Резолюция Совета Безопасности ООН 2417 от 24 мая 2018 г.', U + 'S/RES/2417%282018%29'),
 'sc2573': (2, 'Резолюция Совета Безопасности ООН 2573 от 27 апреля 2021 г.', U + 'S/RES/2573%282021%29'),
 'sc2601': (2, 'Резолюция Совета Безопасности ООН 2601 от 29 октября 2021 г.', U + 'S/RES/2601%282021%29'),
 'sg2016': (2, 'Письмо Генерального секретаря ООН от 18 августа 2016 г. на имя Председателя Совета Безопасности с рекомендациями во исполнение резолюции 2286. Документ ООН S/2016/722', U + 'S/2016/722'),
 'caac2025': (2, 'Доклад Генерального секретаря ООН «Дети и вооружённые конфликты» от 17 июня 2025 г. Документ ООН A/79/878–S/2025/247', U + 'A/79/878'),
 'coi_ukr': (2, 'Доклад Независимой международной комиссии по расследованию событий в Украине Совету по правам человека на пятьдесят второй сессии. Документ ООН A/HRC/52/62. 2023', U + 'A/HRC/52/62'),
 'ohchr_gaza': (2, 'Office of the United Nations High Commissioner for Human Rights. Thematic report: Attacks on hospitals during the escalation of hostilities in Gaza, 7 October 2023 – 30 June 2024. Geneva, 31 December 2024', 'https://www.un.org/unispal/wp-content/uploads/2024/12/20241231-attacks-hospitals-gaza-en.pdf'),
 'boi_syria': (2, 'Резюме Генерального секретаря ООН по докладу Комиссии по расследованию отдельных инцидентов на северо-западе Сирии, препровождённое Совету Безопасности 6 апреля 2020 г.', 'https://news.un.org/en/story/2020/04/1061192'),
 'osce2022': (2, 'Benedek W., Bílková V., Sassòli M. Report on Violations of International Humanitarian and Human Rights Law, War Crimes and Crimes against Humanity Committed in Ukraine since 24 February 2022. OSCE ODIHR, ODIHR.GAL/26/22/Rev.1. 13 April 2022', 'https://www.osce.org/files/f/documents/f/a/515868.pdf'),
 'icty_nato': (2, 'Final Report to the Prosecutor by the Committee Established to Review the NATO Bombing Campaign against the Federal Republic of Yugoslavia. The Hague, 13 June 2000', 'https://www.icty.org/x/file/Press/nato061300.pdf'),

 # 3. Национальное законодательство и документы государств
 'uz_1993': (3, 'Постановление Верховного Совета Республики Узбекистан от 3 сентября 1993 г. № 946-XII «О присоединении к Женевским конвенциям о защите жертв войны и дополнительным протоколам к Женевским конвенциям о защите жертв вооружённых конфликтов международного и немеждународного характера»', None),
 'uz_uk': (3, 'Уголовный кодекс Республики Узбекистан. Утверждён Законом Республики Узбекистан от 22 сентября 1994 г.', 'https://lex.uz/docs/111457'),
 'us_lowm': (3, 'U.S. Department of Defense. Law of War Manual. June 2015, updated July 2023. Washington: Office of General Counsel, Department of Defense', None),
 'centcom': (3, 'U.S. Central Command. CENTCOM releases investigation into airstrike on Doctors Without Borders trauma center. Press Release. 29 April 2016', 'https://www.centcom.mil/MEDIA/PRESS-RELEASES/Press-Release-View/Article/904574/'),
 'uk_decl': (3, 'United Kingdom of Great Britain and Northern Ireland. Reservations and declarations made upon ratification of Additional Protocol I. 28 January 1998', None),
 'ch_notif': (3, 'Federal Department of Foreign Affairs of Switzerland. Depositary notification on the withdrawal by the Russian Federation of the declaration provided for under Article 90 of Additional Protocol I. Berne, 30 October 2019', 'https://www.dfae.admin.ch/dam/eda/fr/documents/aussenpolitik/voelkerrecht/genevenotifications/191030-GENEVE_e.pdf'),
 'israel2015': (3, 'State of Israel. The 2014 Gaza Conflict, 7 July – 26 August 2014: Factual and Legal Aspects. May 2015', None),

 # 4. Практика международных судов, трибуналов и комиссий
 'icj_nw': (4, 'Международный Суд ООН. Законность угрозы ядерным оружием или его применения. Консультативное заключение от 8 июля 1996 г. // ' + SB + '. 1996. С. 226', ICJ + '95'),
 'icj_wall': (4, 'Международный Суд ООН. Правовые последствия строительства стены на оккупированной палестинской территории. Консультативное заключение от 9 июля 2004 г. // ' + SB + '. 2004. С. 136', ICJ + '131'),
 'icj_drc': (4, 'Международный Суд ООН. Дело о вооружённой деятельности на территории Конго, Демократическая Республика Конго против Уганды. Решение от 19 декабря 2005 г. // ' + SB + '. 2005. С. 168', ICJ + '116'),
 'tadic95': (4, 'International Criminal Tribunal for the former Yugoslavia, Appeals Chamber. Prosecutor v. Duško Tadić. Decision on the Defence Motion for Interlocutory Appeal on Jurisdiction. IT-94-1-AR72. 2 October 1995', 'https://www.icty.org/case/tadic'),
 'galic_t': (4, 'ICTY, Trial Chamber I. Prosecutor v. Stanislav Galić. Judgement and Opinion. IT-98-29-T. 5 December 2003', 'https://www.icty.org/case/galic'),
 'galic_a': (4, 'ICTY, Appeals Chamber. Prosecutor v. Stanislav Galić. Judgement. IT-98-29-A. 30 November 2006', 'https://www.icty.org/x/cases/galic/acjug/en/gal-acjud061130.pdf'),
 'kordic_a': (4, 'ICTY, Appeals Chamber. Prosecutor v. Dario Kordić and Mario Čerkez. Judgement. IT-95-14/2-A. 17 December 2004', 'https://www.icty.org/case/kordic_cerkez'),
 'strugar_t': (4, 'ICTY, Trial Chamber II. Prosecutor v. Pavle Strugar. Judgement. IT-01-42-T. 31 January 2005', 'https://www.icty.org/case/strugar'),
 'prlic_t': (4, 'ICTY, Trial Chamber III. Prosecutor v. Jadranko Prlić et al. Judgement. IT-04-74-T. 29 May 2013', 'https://www.icty.org/case/prlic/4'),
 'prlic_a': (4, 'ICTY, Appeals Chamber. Prosecutor v. Jadranko Prlić et al. Judgement. IT-04-74-A. 29 November 2017', 'https://www.icty.org/case/prlic/4'),
 'gotovina_t': (4, 'ICTY, Trial Chamber I. Prosecutor v. Ante Gotovina et al. Judgement. IT-06-90-T. 15 April 2011', 'https://www.icty.org/case/gotovina'),
 'gotovina_a': (4, 'ICTY, Appeals Chamber. Prosecutor v. Ante Gotovina and Mladen Markač. Judgement. IT-06-90-A. 16 November 2012', 'https://www.icty.org/case/gotovina'),
 'almahdi': (4, 'International Criminal Court, Trial Chamber VIII. The Prosecutor v. Ahmad Al Faqi Al Mahdi. Judgment and Sentence. 27 September 2016', 'https://www.icc-cpi.int/mali/al-mahdi'),
 'ntaganda_t': (4, 'International Criminal Court, Trial Chamber VI. The Prosecutor v. Bosco Ntaganda. Judgment. ICC-01/04-02/06-2359. 8 July 2019', 'https://www.icc-cpi.int/sites/default/files/CourtRecords/CR2019_03568.PDF'),
 'ntaganda_a': (4, "International Criminal Court, Appeals Chamber. The Prosecutor v. Bosco Ntaganda. Judgment on the appeals of Mr Bosco Ntaganda and the Prosecutor against the decision of Trial Chamber VI of 8 July 2019 entitled 'Judgment'. ICC-01/04-02/06-2666-Red. 30 March 2021", 'https://www.icc-cpi.int/sites/default/files/CourtRecords/CR2021_03027.PDF'),
 'icc_kob': (4, 'International Criminal Court. Situation in Ukraine: ICC judges issue arrest warrants against Sergei Ivanovich Kobylash and Viktor Nikolayevich Sokolov. Press Release. 5 March 2024', 'https://www.icc-cpi.int/news/situation-ukraine-icc-judges-issue-arrest-warrants-against-sergei-ivanovich-kobylash-and'),
 'icc_shoigu': (4, 'International Criminal Court. Situation in Ukraine: ICC judges issue arrest warrants against Sergei Kuzhugetovich Shoigu and Valery Vasilyevich Gerasimov. Press Release. 25 June 2024', 'https://www.icc-cpi.int/news/situation-ukraine-icc-judges-issue-arrest-warrants-against-sergei-kuzhugetovich-shoigu-and'),
 'icc_net': (4, "International Criminal Court. Situation in the State of Palestine: ICC Pre-Trial Chamber I rejects the State of Israel's challenges to jurisdiction and issues warrants of arrest for Benjamin Netanyahu and Yoav Gallant. Press Release. 21 November 2024", 'https://www.icc-cpi.int/node/227337'),
 'eecc_wf': (4, "Eritrea-Ethiopia Claims Commission. Partial Award: Western Front, Aerial Bombardment and Related Claims, Eritrea's Claims 1, 3, 5, 9–13, 14, 21, 25 & 26. 19 December 2005 // Reports of International Arbitral Awards. Vol. XXVI. P. 291–349", 'https://legal.un.org/riaa/cases/vol_XXVI/291-349.pdf'),
 'echr_isayeva': (4, 'European Court of Human Rights. Isayeva v. Russia. Application no. 57950/00. Judgment of 24 February 2005', None),
 'echr_georgia': (4, 'European Court of Human Rights, Grand Chamber. Georgia v. Russia II. Application no. 38263/08. Judgment of 21 January 2021', None),

 # 5. Материалы МККК
 'cihl': (5, 'Обычное международное гуманитарное право. Т. I: Нормы / под ред. Ж.-М. Хенкертса, Л. Досвальд-Бек. М.: МККК, 2006', 'https://ihl-databases.icrc.org/ru/customary-ihl/v1'),
 'comm_gc1': (5, 'International Committee of the Red Cross. Commentary on the First Geneva Convention. 2nd ed. Cambridge: Cambridge University Press, 2016', 'https://ihl-databases.icrc.org/en/ihl-treaties/gci-1949/article-21/commentary/2016'),
 'comm_ap': (5, 'Commentary on the Additional Protocols of 8 June 1977 to the Geneva Conventions of 12 August 1949 / ed. by Y. Sandoz, C. Swinarski, B. Zimmermann. Geneva: ICRC; Martinus Nijhoff, 1987', 'https://ihl-databases.icrc.org/en/ihl-treaties/api-1977/article-52/commentary/1987'),
 'pictet': (5, 'Commentary on the Geneva Conventions of 12 August 1949. Vol. I / ed. by J.S. Pictet. Geneva: ICRC, 1952', None),
 'melzer_dph': (5, 'Melzer N. Interpretive Guidance on the Notion of Direct Participation in Hostilities under International Humanitarian Law. Geneva: ICRC, 2009', 'https://www.icrc.org/en/doc/assets/files/other/icrc-002-0990.pdf'),
 'icrc_challenges': (5, 'International Committee of the Red Cross. International Humanitarian Law and the Challenges of Contemporary Armed Conflicts: Recommitting to Protection in Armed Conflict on the 70th Anniversary of the Geneva Conventions. Geneva, 2019', None),
 'icrc_ihffc': (5, 'Международный комитет Красного Креста. Международная комиссия по установлению фактов: справочный материал', 'https://www.icrc.org/ru/download/file/80696/mezhdunarodnaya_komissiya_po_ustanovleniyu_faktov.pdf'),
 'investig': (5, 'Guidelines on Investigating Violations of International Humanitarian Law: Law, Policy, and Good Practice. Geneva: Geneva Academy of International Humanitarian Law and Human Rights; ICRC, 2019', None),

 # 6. Научная литература и аналитические материалы
 'melzer_ru': (6, 'Мельцер Н. Международное гуманитарное право: общий курс. М.: МККК, 2017', 'https://www.icrc.org/ru/document/mgp-obshchiy-kurs'),
 'dinstein': (6, 'Dinstein Y. The Conduct of Hostilities under the Law of International Armed Conflict. 3rd ed. Cambridge: Cambridge University Press, 2016', None),
 'sassoli': (6, 'Sassòli M. International Humanitarian Law: Rules, Controversies, and Solutions to Problems Arising in Warfare. 2nd ed. Cheltenham: Edward Elgar, 2024', DOI + '10.4337/9781800886919'),
 'fleck': (6, 'The Handbook of International Humanitarian Law / ed. by D. Fleck. 4th ed. Oxford: Oxford University Press, 2021', DOI + '10.1093/law/9780198847960.001.0001'),
 'henderson': (6, 'Henderson I. The Contemporary Law of Targeting: Military Objectives, Proportionality and Precautions in Attack under Additional Protocol I. Leiden: Martinus Nijhoff, 2009', None),
 'boothby': (6, 'Boothby W.H. The Law of Targeting. Oxford: Oxford University Press, 2012', None),
 'jachec': (6, 'Jachec-Neale A. The Concept of Military Objectives in International Law and Targeting Practice. London: Routledge, 2015', None),
 'dill': (6, 'Dill J. Legitimate Targets? Social Construction, International Law and US Bombing. Cambridge: Cambridge University Press, 2015', None),
 'haque': (6, 'Haque A.A. Law and Morality at War. Oxford: Oxford University Press, 2017', DOI + '10.1093/acprof:oso/9780199687398.001.0001'),
 'rubenstein': (6, 'Rubenstein L. Perilous Medicine: The Struggle to Protect Health Care from the Violence of War. New York: Columbia University Press, 2021', DOI + '10.7312/rube19246'),
 'schmitt10': (6, 'Schmitt M.N. Military Necessity and Humanity in International Humanitarian Law: Preserving the Delicate Balance // Virginia Journal of International Law. 2010. Vol. 50, No. 4. P. 795–839', None),
 'schmitt_widmar': (6, "Schmitt M.N., Widmar E. 'On Target': Precision and Balance in the Contemporary Law of Targeting // Journal of National Security Law and Policy. 2014. Vol. 7. P. 379–409", None),
 'shue': (6, 'Shue H., Wippman D. Limiting Attacks on Dual-Use Facilities Performing Indispensable Civilian Functions // Cornell International Law Journal. 2002. Vol. 35, No. 3. P. 559–579', None),
 'bartels': (6, 'Bartels R. Dealing with the Principle of Proportionality in Armed Conflict in Retrospect: The Application of the Principle in International Criminal Trials // Israel Law Review. 2013. Vol. 46, No. 2. P. 271–315', DOI + '10.1017/S0021223713000083'),
 'robinson': (6, 'Robinson I., Nohle E. Proportionality and Precautions in Attack: The Reverberating Effects of Using Explosive Weapons in Populated Areas // International Review of the Red Cross. 2016. Vol. 98, No. 901. P. 107–145', DOI + '10.1017/S1816383116000552'),
 'kolb': (6, "Kolb R., Nakashima F. The Notion of 'Acts Harmful to the Enemy' under International Humanitarian Law // International Review of the Red Cross. 2019. Vol. 101, No. 912. P. 1171–1199", DOI + '10.1017/S1816383120000314'),
 'jourdan': (6, 'Jourdan T. When Loss of Protection Does Not Permit Attack: Distinguishing Acts Harmful to the Enemy from the Notion of Military Objectives // International Review of the Red Cross. 2026. Vol. 108, No. 931. P. 405–424', DOI + '10.1017/S1816383126101052'),
 'gillard': (6, 'Gillard E.-C. Proportionality in the Conduct of Hostilities: The Incidental Harm Side of the Assessment. London: Chatham House, 2018', None),
 'dormann': (6, 'Dörmann K. Elements of War Crimes under the Rome Statute of the International Criminal Court: Sources and Commentary. Cambridge: Cambridge University Press, 2003', None),
 'bothe': (6, 'Bothe M., Partsch K.J., Solf W.A. New Rules for Victims of Armed Conflicts: Commentary on the Two 1977 Protocols Additional to the Geneva Conventions of 1949. 2nd ed. Leiden: Martinus Nijhoff, 2013', None),
 'kalshoven': (6, 'Kalshoven F., Zegveld L. Constraints on the Waging of War: An Introduction to International Humanitarian Law. 4th ed. Cambridge: Cambridge University Press, 2011', None),
 'solis': (6, 'Solis G.D. The Law of Armed Conflict: International Humanitarian Law in War. 2nd ed. Cambridge: Cambridge University Press, 2016', None),
 'shcc2025': (7, 'Safeguarding Health in Conflict Coalition, Insecurity Insight. Epidemic of Violence: Violence Against Health Care in Conflict 2024. 2025', 'https://insecurityinsight.org/wp-content/uploads/2025/04/2024-SHCC-Annual-Report.pdf'),
 'gcpea2024': (7, 'Global Coalition to Protect Education from Attack. Education under Attack 2024: Executive Summary. New York: GCPEA, 2024', 'https://protectingeducation.org/wp-content/uploads/eua_2024_execsum_eng.pdf'),
 'hrw_okh': (7, "Human Rights Watch. Russia's July 8 Attack on Children's Hospital in Ukraine. 11 July 2024", 'https://www.hrw.org/news/2024/07/11/russias-july-8-attack-childrens-hospital-ukraine'),
 'msf_kunduz': (7, "Médecins Sans Frontières. MSF's questions in response to the US military investigation into the attack on MSF's hospital in Kunduz. 2016", 'https://doctorswithoutborders.org/latest/msfs-questions-response-us-military-investigation-attack-msf-hospital-kunduz'),
 'caac_pr': (2, 'Office of the Special Representative of the Secretary-General for Children and Armed Conflict. 22,495 Haunting Cries: Children Affected by Conflict Endured an Unconscionable Number of Grave Violations in 2024. Press Release. 19 June 2025', 'https://reliefweb.int/report/world/22495-haunting-cries-children-affected-conflict-endured-unconscionable-number-grave-violations-2024'),
 'strugar_a': (4, 'ICTY, Appeals Chamber. Prosecutor v. Pavle Strugar. Judgement. IT-01-42-A. 17 July 2008', 'https://www.icty.org/x/cases/strugar/acjug/en/080717.pdf'),
 'rome_status': (2, 'Сборник договоров Организации Объединённых Наций. Статус договоров. Глава XVIII, 10. Римский статут Международного уголовного суда. По состоянию на ноябрь 2026 г.', 'https://treaties.un.org/Pages/ViewDetails.aspx?src=TREATY&mtdsg_no=XVIII-10&chapter=18&clang=_en'),
 'arsiwa': (2, 'Ответственность государств за международно-противоправные деяния. Приложение к резолюции Генеральной Ассамблеи ООН 56/83 от 12 декабря 2001 г. Документ ООН A/RES/56/83', 'https://undocs.org/ru/A/RES/56/83'),
 'arsiwa_comm': (2, 'Комиссия международного права ООН. Проекты статей об ответственности государств за международно-противоправные деяния с комментариями // Доклад Комиссии международного права о работе её пятьдесят третьей сессии. Документ ООН A/56/10. 2001', U + 'A/56/10'),
 'ilc_sp': (2, 'Комиссия международного права ООН. Выводы о последующих соглашениях и последующей практике в связи с толкованием международных договоров // Доклад Комиссии международного права о работе её семидесятой сессии. Документ ООН A/73/10. 2018', U + 'A/73/10'),
 'ilc_jc': (2, 'Комиссия международного права ООН. Выводы о выявлении и правовых последствиях императивных норм общего международного права, jus cogens // Доклад Комиссии международного права о работе её семьдесят третьей сессии. Документ ООН A/77/10. 2022', U + 'A/77/10'),
 'ga_es11_5': (2, 'Резолюция Генеральной Ассамблеи ООН ES-11/5 от 14 ноября 2022 г. «Содействие обеспечению средств правовой защиты и возмещения ущерба в связи с агрессией против Украины»', U + 'A/RES/ES-11/5'),
 'coe_register': (2, 'Резолюция Комитета министров Совета Европы об учреждении Расширенного частичного соглашения о Реестре ущерба, причинённого агрессией Российской Федерации против Украины, от 12 мая 2023 г.', None),
 'icrc_uz2024': (5, 'Международный комитет Красного Креста. Узбекистан: торжественное мероприятие, посвящённое 75-летию принятия Женевских конвенций, с презентацией их перевода на узбекский язык с использованием латинской графики. Пресс-релиз. 17 декабря 2024 г.', 'https://www.icrc.org/ru/news-release/uzbekistan-torzhestvennoe-meropriyatie-posvyaschennoe-75-letiyu-prinyatiya-zhenevskikh'),
 'nhrc_plan': (3, 'Национальный центр Республики Узбекистан по правам человека. Подписан План действий по продвижению международного гуманитарного права на 2026–2027 годы. 24 июля 2026 г.', 'http://nhrc.uz/ru/news/m17982'),
 'ssd_end': (7, 'Global Coalition to Protect Education from Attack. Safe Schools Declaration Endorsements', 'https://ssd.protectingeducation.org/endorsement/'),
 'gc1906': (1, 'Женевская конвенция об улучшении участи раненых и больных в действующих армиях. Заключена 6 июля 1906 г.', 'https://ihl-databases.icrc.org/fr/ihl-treaties/gc-1906/article-7'),
 'icrc_tash': (5, 'Международный комитет Красного Креста. Узбекистан: вызовы МГП и национальную имплементацию обсудили на Восьмом региональном семинаре по имплементации международного гуманитарного права в Ташкенте. Декабрь 2025 г.', 'https://www.icrc.org/ru/news-release/uzbekistan-cis-policy-makers-discuss-challenges-ihl-and-national-implementation-during'),
}


ART_LINK = {
    'gc1': ICRC + 'gci-1949/article-{n}', 'gc4': ICRC + 'gciv-1949/article-{n}',
    'ap1': ICRC + 'api-1977/article-{n}', 'ap2': ICRC + 'apii-1977/article-{n}',
    'hague07': ICRC + 'hague-conv-iv-1907/regulations-art-{n}', 'hague54': ICRC + 'hague-conv-1954/article-{n}',
    'hague99': ICRC + 'hague-prot-1999/article-{n}',
    'comm_ap': 'https://ihl-databases.icrc.org/en/ihl-treaties/api-1977/article-{n}/commentary/1987',
    'comm_gc1': 'https://ihl-databases.icrc.org/en/ihl-treaties/gci-1949/article-{n}/commentary/2016',
}


def part(k, pin):
    import re as _re
    grp, text, url = S[k]
    m = _re.search(r'(?:ст\.|Art\.) (\d+)', pin or '')
    if k in ART_LINK and m:
        url = ART_LINK[k].format(n=m.group(1))
        if k == 'hague07' and 'Конвенц' in (pin or ''):
            url = ICRC + 'hague-conv-iv-1907/article-' + m.group(1)
    r = _re.search(r'норм[аы] (\d+)', pin or '')
    if k == 'cihl' and r:
        url = 'https://ihl-databases.icrc.org/ru/customary-ihl/v1/rule' + r.group(1)
    s = text + (', ' + pin if pin else '')
    if not s.endswith('.'):
        s += '.'
    if url:
        s += ' URL: ' + url
    return s
