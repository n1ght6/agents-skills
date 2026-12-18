# Аудит публичной сборки · 2026-12-18

Проверка документов и технической поставки. Ссылка закрепляет проверенную ревизию. Она не устанавливает дату первого импорта. Хеши рассчитаны по тексту UTF-8 исходных файлов. Отдельно проверены все 28 ранее записанных SHA-256 из references/sources.md.

## Лицензии на проверенных ревизиях

| Источник и LICENSE | Условия и уведомление при наличии | SHA-256 |
|---|---|---|
| [aka-luan/doc-cleanup](https://github.com/aka-luan/doc-cleanup/blob/69dcb9528cde90218a95015df85f29e8ce8ac0af/LICENSE) | MIT Copyright (c) 2026 aka-luan | b938a5dac6fc782012183b6ce85aaad4d7624c00d57fff4078bf16b094c28028 |
| [blisse-code/presentation-design-skill](https://github.com/blisse-code/presentation-design-skill/blob/4e598ecfd221ff41e62027556e5fe34de8f8e1ff/LICENSE) | MIT Copyright (c) 2026 Blisse Code | d330eb5111b0a381b28c094e2b10278d4bf205d2cf8c3adab5ff43a20c967efa |
| [dreamid27/frontend-slides](https://github.com/dreamid27/frontend-slides/blob/20dead484a56ddef4c738e1504035f331a3f262d/LICENSE) | MIT Copyright (c) 2025 Zara Zhang | 62928eb197fe4662d1efc3af0735b3ba5df3c0308badd9a2baf2b619009f5366 |
| [huggingface/huggingface_hub](https://github.com/huggingface/huggingface_hub/blob/3739729b86489e4ae28b5a62e622be320b141493/LICENSE) | Apache-2.0  | c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4 |
| [huggingface/skills](https://github.com/huggingface/skills/blob/25910b3d0ba31a2ba102f901cdc9e008c278a69c/LICENSE) | Apache-2.0  | c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4 |
| [khasky/awesome-agent-skills](https://github.com/khasky/awesome-agent-skills/blob/58ea4e8915de64907d04cc909a1b8c6e5cf0fcb7/LICENSE) | MIT Copyright (c) 2026 Khasky | e9cf09486af0e8966d6ad3c1e886177cfbe69e735ade0c25021d70d40ac94e0b |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/blob/9b4bf937a1f69348126959c15d2f99a73e65699b/LICENSE) | MIT Copyright (c) 2026 Leonxlnx | 4575a543ab88dad12ccea7d97e563d0bce5b448b06072e65d3264497dad326df |
| [mattpocock/skills](https://github.com/mattpocock/skills/blob/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/LICENSE) | MIT Copyright (c) 2026 Matt Pocock | 0e7ac423bf2c6e223b7c5b156f8cf72da49d748e56a1641402c31f22ad07dbb5 |
| [muspelheim/claude-roaster](https://github.com/muspelheim/claude-roaster/blob/15d4f8b7b33fd7d1053cdc3fd497eff1b3b18023/LICENSE) | MIT Copyright (c) 2025 | 06dcddbb6908a0c6dd4a9e8ec822eea41d5a460a53089fecccc8a68049e99241 |
| [obra/superpowers](https://github.com/obra/superpowers/blob/2ce8aa15d05bd57213e6f746f953aafb7ded7a8b/LICENSE) | MIT Copyright (c) 2025 Jesse Vincent | a37e0e9697144819e1d965176ac4ae5bc3fa02d11e7812036bbcadf6dafe2400 |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable/blob/c3bb418ee38ee49a6b999b7752c1368f3123a2bd/LICENSE) | Apache-2.0  | 02bb8c3b4e70190e3986c0404ad2fd8d639b4f534252d82379cc1b502b6d1812 |
| [piofant/diploma-skills](https://github.com/piofant/diploma-skills/blob/481a9aea82ef8fad8e8e2a928cfd765cb8e67569/LICENSE) | MIT Copyright (c) 2026 piofant | 6e38e46214be661f1f4ffb760fdeeb4a5952d00cd026618a58c775ab39b8d484 |
| [trailofbits/skills](https://github.com/trailofbits/skills/blob/c8b882174a4a67ef0ff56ea9eb1f02fd62e764e5/LICENSE) | CC BY-SA 4.0  | 7abe19ec9bb73b36141b999b861d24ad855e808bafe0f81e84cce28556f6c297 |
| [Vladimir-Human/humanizer-ru](https://github.com/Vladimir-Human/humanizer-ru/blob/18f79eeb9f22d2e4ac8f62412d73d59cdbde064c/LICENSE) | MIT Copyright (c) 2026 Vladimir | b0057afb49cd823e36f2188bd58650978e523ee69388a2edbd0bbbabd924ef5d |

## Границы использования

- Для doc-cleanup установлен источник aka-luan. Совпало 701 уникальное окно из 12 слов с SKILL.md, местная лицензия совпадает по тексту. Исходная дата импорта неизвестна.
- Humanizer-RU v3.32.0 проверен по названию и версии из quality-provenance. Прямое происхождение каждой строки установить нельзя. Добавлено уведомление Vladimir. В поставке нет внешних словарей и корпусов. Локальные MIT для curated v1.0.0 и Unified Content Quality v1.1.0 сверены с ранней сохранённой поставкой. Все 11 копий совпали по словам, включая полный текст разрешения и отказа от гарантий. Это подтверждает преемственность уведомлений. Независимой истории авторства частных пакетов нет.
- У Vercel проверены отдельные MIT-декларации [React](https://github.com/vercel-labs/agent-skills/blob/1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62/skills/react-best-practices/SKILL.md) и [composition](https://github.com/vercel-labs/agent-skills/blob/1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62/skills/composition-patterns/SKILL.md). Отдельного LICENSE в проверенном дереве не найдено. Сохранена атрибуция Vercel Engineering. web-design-guidelines используется как ссылка без самостоятельной MIT-декларации.
- Для Anthropic проверены отдельные Apache-2.0 в каталогах [theme-factory](https://github.com/anthropics/skills/blob/ca45fc496a3436251f191354091d557da31c15b5/skills/theme-factory/LICENSE.txt), [webapp-testing](https://github.com/anthropics/skills/blob/ca45fc496a3436251f191354091d557da31c15b5/skills/webapp-testing/LICENSE.txt), [frontend-design](https://github.com/anthropics/skills/blob/ca45fc496a3436251f191354091d557da31c15b5/skills/frontend-design/LICENSE.txt). Сверены три текста лицензии и десять тем после нормализации пробелов. [Сторонние уведомления](https://github.com/anthropics/skills/blob/ca45fc496a3436251f191354091d557da31c15b5/THIRD_PARTY_NOTICES.md) относятся к компонентам, которые здесь не поставляются. Шрифты названы по имени. В HTML-примерах нет встроенных шрифтов, данных изображений или внешних скриптов.
- Для Impeccable сохранён NOTICE.md проверенной ревизии. Он описывает платформенные руководства, которые здесь отсутствуют. Для hf-cli выявлена версия пакета с генератором v2.4.0. Все строки, кроме семи строк локального предисловия, найдены в [оригинале](https://github.com/huggingface/skills/blob/25910b3d0ba31a2ba102f901cdc9e008c278a69c/skills/hf-cli/SKILL.md). Уведомления NOTICE на проверенных ревизиях HF не обнаружены. Пометки поставлены на адаптированных руководствах и локальных дополнениях.
- Для Trail of Bits сохраняется отдельная CC BY-SA 4.0. Переход на единую MIT не выбран. Набор не включает Guizang, исходную редакцию deep-paraphrase-ru, обучающие корпуса или веса. Пять новых заданий и четыре направления составлены для данной сборки. Корневая MIT ограничена правами участников.

## Проверка шести источников с неясными правами

Для следующих ревизий сравнили текст исходников и документации с файлами навыков. Исключены бинарные данные и исходные файлы от 1 МБ. Метод ищет точные последовательности из 12 слов после приведения регистра и удаления пунктуации. Он не распознаёт переводы или пересказ.

- [jayco2610/claude-skills](https://github.com/jayco2610/claude-skills/tree/d4ad652037801dd69c1adcfdb40d95099e7c35c7)
- [sskripnikov/antislop-skill](https://github.com/sskripnikov/antislop-skill/tree/cf6ae9ea3b630bcd8cd1a049cb7ef528d83c09e2)
- [unclebob/swarm-forge](https://github.com/unclebob/swarm-forge/tree/f4f5fbcae0de6f7dcc26e82400334227647cfdb2)
- [unclebob/uml-viewer](https://github.com/unclebob/uml-viewer/tree/ad6c36d964ef4dab07623ab98122d72010ecb5a6)
- [unicodef1wn/humanizer-russian-language](https://github.com/unicodef1wn/humanizer-russian-language/tree/d4b83fd27db9eb475daf9b238687b8827ac75b77)
- [wenyi-li/Awesome-PPT-Skills](https://github.com/wenyi-li/Awesome-PPT-Skills/tree/ced9d52ba27010b592e98fccff067840abc8f1d2)

Из 85 файлов с совпадениями четыре содержат лицензионный текст, три — стандартные HTML-метаданные. Все совпавшие окна 78 файлов React также найдены в двух MIT-каталогах Vercel. Уникальных совпадений, требующих заимствования из этих шести источников, не выявлено. Права на сами шесть коллекций не предполагаются.

## Проверка примеров

Вручную проверены пять требований из evals/cases.jsonl. Контрольные ответы сохраняют срок в три недели и 8 из 11 участников, исключают замену при ровно 2 бар, фиксируют переход от возможности к уверенности, ограничивают ссылку описанием стенда и оставляют официальное название без изменения. Оценка ответов модели не проводилась.

На растровых эскизах четырёх направлений при 640 × 360 проверены границы подписей и читаемость. Контраст основного текста с фоном от 13,33:1, акцента от 6,38:1. Уточнены заголовки столбцов и видимость различий в сравнении. Это проверка композиционных примеров, без теста PowerPoint.

## Исходники с ранее зафиксированными хешами

| Файл | SHA-256 совпал |
|---|---|
| [khasky/awesome-agent-skills/skills/awesome-code-docs/SKILL.md](https://github.com/khasky/awesome-agent-skills/blob/58ea4e8915de64907d04cc909a1b8c6e5cf0fcb7/skills/awesome-code-docs/SKILL.md) | 18d99167e3b7ea3e1a8838136272af94aa890085d1fbd31333dd49512b572f73 |
| [khasky/awesome-agent-skills/skills/awesome-code-explainer/SKILL.md](https://github.com/khasky/awesome-agent-skills/blob/58ea4e8915de64907d04cc909a1b8c6e5cf0fcb7/skills/awesome-code-explainer/SKILL.md) | aca5f38d6378c504c42b114ec019bb7aff3277906dcb5b0855fd2bf8d433049e |
| [vercel-labs/agent-skills/skills/react-best-practices/SKILL.md](https://github.com/vercel-labs/agent-skills/blob/1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62/skills/react-best-practices/SKILL.md) | 71ed7794962fa6e803ee83030517b5b93a9f70fbfeb431ec4535c5480a8d8355 |
| [vercel-labs/agent-skills/skills/composition-patterns/SKILL.md](https://github.com/vercel-labs/agent-skills/blob/1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62/skills/composition-patterns/SKILL.md) | e38e0eaa609316b10423a9a138ed95e35099accd3f735585295c8a8f165c28a3 |
| [mattpocock/skills/skills/productivity/teach/SKILL.md](https://github.com/mattpocock/skills/blob/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/skills/productivity/teach/SKILL.md) | 550482c2d674b085c9043b87bfdc14a8f2ec453c736119e7fcbb1e9332bffeba |
| [mattpocock/skills/skills/misc/scaffold-exercises/SKILL.md](https://github.com/mattpocock/skills/blob/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/skills/misc/scaffold-exercises/SKILL.md) | 75f5c9d771606fb9762f16522efc954df11c324f87148d8ff069bce166257de9 |
| [mattpocock/skills/skills/productivity/wait-what/SKILL.md](https://github.com/mattpocock/skills/blob/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/skills/productivity/wait-what/SKILL.md) | d961bb37defd975c539427edb8f450cdbccdcdd552e213c1ece46676a7970905 |
| [mattpocock/skills/skills/productivity/grill-me/SKILL.md](https://github.com/mattpocock/skills/blob/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/skills/productivity/grill-me/SKILL.md) | caaf8b8de1684f96e26b28f3c29189db5c89cce4b73e1c93d86164f66ef88637 |
| [anthropics/skills/skills/frontend-design/SKILL.md](https://github.com/anthropics/skills/blob/ca45fc496a3436251f191354091d557da31c15b5/skills/frontend-design/SKILL.md) | d91970639e9f5c37682ac7ab60094d35f1c7c1f38d731bd56396563aee10c1d3 |
| [anthropics/skills/skills/webapp-testing/SKILL.md](https://github.com/anthropics/skills/blob/ca45fc496a3436251f191354091d557da31c15b5/skills/webapp-testing/SKILL.md) | 51b7349e77ec63b7744a6f63647e7566a0b4d2e301121cc10e8c2113af6556a2 |
| [vercel-labs/agent-skills/skills/web-design-guidelines/SKILL.md](https://github.com/vercel-labs/agent-skills/blob/1a2c79d4e6c4a2283dc2c614b6538cbe1ed5ca62/skills/web-design-guidelines/SKILL.md) | f4647ca866a3accf763777f83e7682954f0187cd6bea7eea0399796652414e8f |
| [obra/superpowers/skills/test-driven-development/SKILL.md](https://github.com/obra/superpowers/blob/2ce8aa15d05bd57213e6f746f953aafb7ded7a8b/skills/test-driven-development/SKILL.md) | 64b03fce4aee5a97a93160cea8111f3ba13a17b7c001db4bd5836d67fd10705d |
| [obra/superpowers/skills/verification-before-completion/SKILL.md](https://github.com/obra/superpowers/blob/2ce8aa15d05bd57213e6f746f953aafb7ded7a8b/skills/verification-before-completion/SKILL.md) | 2befe7fc55bcadaa3d97dd9e8efeb633d2561c0ebe74c5a8b17c4d9e7e4520b3 |
| [mattpocock/skills/skills/engineering/tdd/SKILL.md](https://github.com/mattpocock/skills/blob/4ae2317ddb22b046e26455e4f9c9b3aaaf62212d/skills/engineering/tdd/SKILL.md) | 5505d25bbaa8fc14a79e4d20163936958992a2995b7f1dd1d6197edc9ed722e0 |
| [khasky/awesome-agent-skills/skills/awesome-test-writing/SKILL.md](https://github.com/khasky/awesome-agent-skills/blob/58ea4e8915de64907d04cc909a1b8c6e5cf0fcb7/skills/awesome-test-writing/SKILL.md) | 2c1e23d8ee628b282d632e26e4ee5ae5fdebc86b41ba34463c3447ebe838bb01 |
| [khasky/awesome-agent-skills/skills/awesome-test-gap-audit/SKILL.md](https://github.com/khasky/awesome-agent-skills/blob/58ea4e8915de64907d04cc909a1b8c6e5cf0fcb7/skills/awesome-test-gap-audit/SKILL.md) | 3a6c117d8725360078e8df1aa054cf355c89321e487e2d8be1afe252a2511c0a |
| [khasky/awesome-agent-skills/skills/awesome-regression-sweep/SKILL.md](https://github.com/khasky/awesome-agent-skills/blob/58ea4e8915de64907d04cc909a1b8c6e5cf0fcb7/skills/awesome-regression-sweep/SKILL.md) | 23cd257a1bed15aa3a3c0b96faf545f4dd051810065247246b95cad0397182c9 |
| [khasky/awesome-agent-skills/skills/awesome-code-review/SKILL.md](https://github.com/khasky/awesome-agent-skills/blob/58ea4e8915de64907d04cc909a1b8c6e5cf0fcb7/skills/awesome-code-review/SKILL.md) | 4a873b82b1270e3ddd825a5cd24b8ee466b6e037237599b560c9be09f820022f |
| [obra/superpowers/skills/requesting-code-review/SKILL.md](https://github.com/obra/superpowers/blob/2ce8aa15d05bd57213e6f746f953aafb7ded7a8b/skills/requesting-code-review/SKILL.md) | 2180e14a448e9410bec88e6646a2d1f0ce7fdd58de27388c1e052e929679d2bc |
| [khasky/awesome-agent-skills/skills/awesome-code-cleanup/SKILL.md](https://github.com/khasky/awesome-agent-skills/blob/58ea4e8915de64907d04cc909a1b8c6e5cf0fcb7/skills/awesome-code-cleanup/SKILL.md) | 9a49ae867c8f5edd7a41d7b36470d19f5e1caf47ae1970a4538662dcdd0d84a3 |
| [khasky/awesome-agent-skills/skills/awesome-code-standards/SKILL.md](https://github.com/khasky/awesome-agent-skills/blob/58ea4e8915de64907d04cc909a1b8c6e5cf0fcb7/skills/awesome-code-standards/SKILL.md) | ed97d50f50cbf5c82330848db7bbbd39ff4bf119cfd495c7d207b1d537b51fec |
| [obra/superpowers/skills/brainstorming/SKILL.md](https://github.com/obra/superpowers/blob/2ce8aa15d05bd57213e6f746f953aafb7ded7a8b/skills/brainstorming/SKILL.md) | 61a7ef918652108c76a3fd01e02dd92d39996c6b46d4cb2819cbd03f6c45e46a |
| [obra/superpowers/skills/writing-plans/SKILL.md](https://github.com/obra/superpowers/blob/2ce8aa15d05bd57213e6f746f953aafb7ded7a8b/skills/writing-plans/SKILL.md) | a6c67c1900064347c2a329990dd3c555657c51c3ec53b259a08aa01a2c26139a |
| [khasky/awesome-agent-skills/skills/awesome-code-standards/SKILL.md](https://github.com/khasky/awesome-agent-skills/blob/58ea4e8915de64907d04cc909a1b8c6e5cf0fcb7/skills/awesome-code-standards/SKILL.md) | ed97d50f50cbf5c82330848db7bbbd39ff4bf119cfd495c7d207b1d537b51fec |
| [obra/superpowers/skills/systematic-debugging/SKILL.md](https://github.com/obra/superpowers/blob/2ce8aa15d05bd57213e6f746f953aafb7ded7a8b/skills/systematic-debugging/SKILL.md) | 51c6435d98c83c42c96ba7c35725a0b2c376cd487fb1a4e6bd0ddbe7e33ef202 |
| [obra/superpowers/skills/verification-before-completion/SKILL.md](https://github.com/obra/superpowers/blob/2ce8aa15d05bd57213e6f746f953aafb7ded7a8b/skills/verification-before-completion/SKILL.md) | 2befe7fc55bcadaa3d97dd9e8efeb633d2561c0ebe74c5a8b17c4d9e7e4520b3 |
| [khasky/awesome-agent-skills/skills/awesome-dependency-upgrade/SKILL.md](https://github.com/khasky/awesome-agent-skills/blob/58ea4e8915de64907d04cc909a1b8c6e5cf0fcb7/skills/awesome-dependency-upgrade/SKILL.md) | 9a014821339f5bc49dda3a8f70acc5b55b021feaddc20c12d0f811c62d4b54c8 |
| [anthropics/skills/skills/theme-factory/SKILL.md](https://github.com/anthropics/skills/blob/ca45fc496a3436251f191354091d557da31c15b5/skills/theme-factory/SKILL.md) | c35893e221e28895c52143cc11bf30e41a44817796b39d4b15727dadc9796552 |
