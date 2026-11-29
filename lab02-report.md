# Звіт до лабораторної роботи №02

## Налаштування середовища розробки та Git workflow

### Дані студента

- ПІБ: **Гончарук Марк**
- Група: **ІПЗ-21**
- Формат: **індивідуальне виконання**
- Роль: **розробник; самостійно виконав перевірку змін**
- GitHub: [markkyrychuk-ai/lab-02-git-workflow](https://github.com/markkyrychuk-ai/lab-02-git-workflow) (публічний репозиторій)

### Мета

Налаштувати робоче середовище та закріпити основні команди Git і GitHub: коміти, гілки, злиття, Pull Request, вирішення конфлікту та документування проєкту.

### Проєкт і планування

Створено консольний набір Python-утиліт:

- калькулятор: додавання, віднімання, множення та ділення;
- конвертер кілометрів у милі;
- генератор випадкового пароля довжиною від 8 до 64 символів.

Технологічний стек: Python 3.10+ та стандартна бібліотека Python; сторонні пакети не потрібні. Через індивідуальний формат усі модулі реалізовано в одному репозиторії без вигаданого розподілу ролей між учасниками.

### Налаштування Git і репозиторію

- Git: **2.56.1.windows.1**.
- Для репозиторію налаштовані `user.name` і GitHub noreply `user.email`.
- Репозиторій ініціалізовано локально з основною гілкою `main`; налаштовано GitHub remote `origin`.
- Репозиторій синхронізовано з GitHub через HTTPS; усі робочі гілки відправлено на сервер.
- Виконано `git clone` репозиторію в тимчасову папку для перевірки клонування.
- Під час роботи використано HTTPS-автентифікацію. SSH-ключ не налаштовувався; наявність 2FA в акаунті окремо не перевірялася.
- [README](./README.md) містить опис, структуру, запуск та приклад конвертації. [`.gitignore`](./.gitignore) виключає Python cache, віртуальні середовища, службові каталоги редакторів і `.env`.

### Гілки, коміти та Pull Request

Створені гілки: [feature/project-documentation](https://github.com/markkyrychuk-ai/lab-02-git-workflow/tree/feature/project-documentation), [feature/readme-cli-details](https://github.com/markkyrychuk-ai/lab-02-git-workflow/tree/feature/readme-cli-details), [feature/readme-module-details](https://github.com/markkyrychuk-ai/lab-02-git-workflow/tree/feature/readme-module-details), [feature/converter-example](https://github.com/markkyrychuk-ai/lab-02-git-workflow/tree/feature/converter-example).

- [Повна історія моїх комітів](https://github.com/markkyrychuk-ai/lab-02-git-workflow/commits/main/?author=markkyrychuk-ai): початковий коміт [ee0191f](https://github.com/markkyrychuk-ai/lab-02-git-workflow/commit/ee0191f19a48d27dad568c93bf1dbd5d2e1d510e), документація модулів [6d875e2](https://github.com/markkyrychuk-ai/lab-02-git-workflow/commit/6d875e205b894d3d81c9044047346aaff3de5f2e) і меню [bc08dcb](https://github.com/markkyrychuk-ai/lab-02-git-workflow/commit/bc08dcb72593a7ae0b8f579e153d7249229e50b1), розв'язання конфлікту [e502a13](https://github.com/markkyrychuk-ai/lab-02-git-workflow/commit/e502a13261cdcaa3f3253cb291dc3b069d6799d7), завершення PR та Issue [4b63ffd](https://github.com/markkyrychuk-ai/lab-02-git-workflow/commit/4b63ffd364222ec91098ddffb494acb10cbe123c), фіналізація звіту [1f27ed3](https://github.com/markkyrychuk-ai/lab-02-git-workflow/commit/1f27ed33fbeb664446481d99e0c525fb4caf5a9d) і запис про реліз [2aa8214](https://github.com/markkyrychuk-ai/lab-02-git-workflow/commit/2aa82149e38b2aefe4982356a3da07abf00996aa).
- PR [#2](https://github.com/markkyrychuk-ai/lab-02-git-workflow/pull/2) з гілки `feature/converter-example` у `main` було злито. Опис PR містив `Closes #1`, тому пов'язаний [Issue #1](https://github.com/markkyrychuk-ai/lab-02-git-workflow/issues/1) закрився.
- Незалежний code review не проводився: роботу виконано самостійно. PR злитий після власної перевірки; це не замінює командного схвалення, яке описане в методичці.

### Навчальний конфлікт злиття

У гілках `feature/readme-cli-details` та `feature/readme-module-details` по-різному змінено той самий абзац у `README.md`. Після злиття змін Git позначив конфлікт. Описи поєднано в узгоджений текст, маркери конфлікту прибрано, результат зафіксовано комітом із двома батьківськими комітами [e502a13](https://github.com/markkyrychuk-ai/lab-02-git-workflow/commit/e502a13261cdcaa3f3253cb291dc3b069d6799d7).

Скріншот diff коміту розв'язання: [evidence/merge-conflict-resolution.png](./evidence/merge-conflict-resolution.png). Він показує фінальне узгодження рядка в `README.md`; окремий скриншот редактора з нерозв'язаним конфліктом під час початкового виконання не зберігся.

### Issues, реліз і документування

- [Issue #1](https://github.com/markkyrychuk-ai/lab-02-git-workflow/issues/1) описував додавання прикладу конвертації до README; його закрито після злиття PR #2.
- [CHANGELOG](./CHANGELOG.md) описує можливості версії 1.0.0.
- Тег `v1.0.0` і [опублікований GitHub Release](https://github.com/markkyrychuk-ai/lab-02-git-workflow/releases/tag/v1.0.0) створено.
- Короткі відповіді на контрольні запитання винесено в окремий файл [control-questions.md](./control-questions.md).
- Команди Git виконувалися в терміналі; роботу через VS Code Source Control та вбудований редактор конфліктів не зафіксовано.

### Особистий внесок

Самостійно створив Python-застосунок, документацію та GitHub-репозиторій; працював із feature-гілками, комітами, злиттям і конфліктом. Створив Issue #1, відкрив PR #2 з `Closes #1` і злив його в `main`. Окремого учасника для review не залучав.

### Висновок

Я закріпив роботу з локальним і віддаленим репозиторіями, комітами, гілками, Pull Request та злиттям. Під час навчальної вправи відтворив merge-конфлікт у README, поєднав обидві версії й зафіксував виправлення окремим комітом. Через індивідуальне виконання незалежного командного review не було.

### Доступ викладача

Репозиторій зроблено публічним, тому викладач може відкрити файли та історію без запрошення: [відкрити репозиторій](https://github.com/markkyrychuk-ai/lab-02-git-workflow).
