# Tailwind CSS

## Как работают utility-классы

В Tailwind CSS оформление задают классами в атрибуте `class`. Каждый utility-класс устанавливает одно свойство или несколько связанных свойств

```html
<p class="rounded-xl bg-blue-50 p-4 text-blue-900">Доставка в пункт выдачи</p>
```

Здесь `rounded-xl` скругляет углы, `bg-blue-50` задает светло-синий фон, `p-4` - внутренние отступы, `text-blue-900` - темно-синий текст. Tailwind находит использованные классы и создает CSS-правила. [Utility-классы](https://tailwindcss.com/docs/styling-with-utility-classes)

Примеры используют Tailwind CSS 4

## Первый файл с Play CDN

CDN - сеть серверов для доставки файлов. Скрипт Play CDN загружает Tailwind в браузер, где из классов страницы создается CSS

Подключение в `index.html`

```html
<!doctype html>
<html lang="ru">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>Карточка товара</title>
    <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
  </head>
  <body class="bg-slate-100 p-4 text-slate-900">
    <main class="mx-auto max-w-lg rounded-2xl bg-white p-6 shadow-sm">
      <h1 class="text-2xl font-bold">Фигурка Лэйн Ивакура</h1>
      <p class="mt-2 text-slate-600">Nendoroid 2356</p>
      <p class="mt-6 text-3xl font-bold">10 948 ₽</p>
      <button
        type="button"
        class="mt-4 rounded-xl bg-blue-600 px-6 py-3 font-semibold text-white"
      >
        В корзину
      </button>
    </main>
  </body>
</html>
```

`mx-auto` центрирует блок по горизонтали, `max-w-lg` ограничивает его ширину. Класс `mt-6` отделяет цену от описания. Измените его на `mt-2` и сравните расстояние

Play CDN предназначен для разработки и прототипов. Для публикации сайта Tailwind рекомендует предварительную сборку CSS. [Подключение Play CDN](https://tailwindcss.com/docs/installation/play-cdn)

## Базовые стили Preflight

Tailwind подключает базовый набор стилей Preflight. Он убирает стандартные отступы, выравнивает базовое оформление между браузерами и задает `box-sizing: border-box`

У `h1` и `h2` размер и насыщенность задаются классами, например `text-3xl font-bold`. Для маркированного списка применяют `list-disc pl-6`, для подчеркивания ссылки - `underline`. [Preflight](https://tailwindcss.com/docs/preflight)

## Как читать названия классов

В стандартной теме шаг отступов равен `0.25rem`. Поэтому `p-4` дает `1rem`, а `p-6` - `1.5rem`. При корневом шрифте `16px` это `16px` и `24px`

| Классы                              | Что задают                                    |
| ----------------------------------- | --------------------------------------------- |
| `p-4`, `m-4`                        | Внутренние и внешние отступы со всех сторон   |
| `px-6`, `py-3`                      | Внутренние отступы по горизонтали и вертикали |
| `mt-4`, `mb-2`                      | Внешний отступ сверху и снизу                 |
| `gap-4`                             | Промежутки между элементами Flexbox или Grid  |
| `w-full`, `w-1/2`                   | Ширина 100% или 50%                           |
| `w-20`, `h-20`                      | Ширина и высота по 5rem                       |
| `max-w-6xl`, `mx-auto`              | Максимальная ширина 72rem и центрирование     |
| `min-w-0`                           | Разрешение элементу сжиматься по ширине       |
| `text-sm`, `text-base`, `text-2xl`  | Размеры текста из шкалы темы                  |
| `font-medium`, `font-bold`          | Насыщенность шрифта 500 и 700                 |
| `leading-relaxed`                   | Межстрочный интервал 1.625                    |
| `text-slate-600`, `bg-white`        | Цвет текста и фона                            |
| `border`, `border-slate-200`        | Толщина рамки 1px и ее цвет                   |
| `rounded-xl`, `shadow-sm`           | Скругление и небольшая тень                   |
| `line-through`, `whitespace-nowrap` | Зачеркивание и запрет переноса строки         |

Буквы `p` и `m` обозначают padding и margin, `x` и `y` задают направления. В `blue-600` число выбирает оттенок палитры. [Отступы](https://tailwindcss.com/docs/padding)

Произвольное значение записывают в квадратных скобках, например `max-w-[1180px]` или `bg-[#005bff]`. Внутри одного класса пробелы заменяют подчеркиваниями, например `grid-cols-[2fr_1fr]`

Пишите полные имена классов. При конфликте `p-4 p-8` результат зависит от порядка правил в сгенерированном CSS. Оставляйте один класс для одного свойства и условия. [Работа с классами](https://tailwindcss.com/docs/styling-with-utility-classes)

## Flexbox, Grid и изображения

```html
<div class="flex flex-wrap items-center justify-between gap-4">
  <p class="text-3xl font-bold">10 948 ₽</p>
  <p class="text-slate-600 line-through">29 956 ₽</p>
</div>
```

`flex` включает Flexbox, `flex-wrap` разрешает перенос, `items-center` выравнивает элементы по поперечной оси, `justify-between` распределяет свободное место между ними

```html
<div class="grid grid-cols-3 gap-2">
  <img
    src="images/detail-1.jpg"
    alt="Фигурка спереди"
    class="aspect-square w-full rounded-lg border border-blue-600 object-contain"
  />
  <img
    src="images/detail-2.jpg"
    alt="Фигурка с аксессуаром"
    class="aspect-square w-full rounded-lg border border-slate-200 object-contain"
  />
  <img
    src="images/detail-3.jpg"
    alt="Комплект фигурки"
    class="aspect-square w-full rounded-lg border border-slate-200 object-contain"
  />
</div>
```

`grid-cols-3` создает три равные колонки. `aspect-square` задает квадратную область изображения. `object-contain` помещает весь предмет внутрь, `object-cover` заполняет область с возможным обрезанием краев. [Колонки Grid](https://tailwindcss.com/docs/grid-template-columns), [размещение изображения](https://tailwindcss.com/docs/object-fit)

## Состояния элементов

Префикс перед двоеточием определяет условие применения класса

```html
<button
  type="button"
  class="rounded-xl bg-blue-600 px-6 py-3 font-semibold text-white
               transition-colors hover:bg-blue-700
               focus-visible:outline-2 focus-visible:outline-offset-2
               focus-visible:outline-blue-700"
>
  В корзину
</button>
```

`hover:` меняет фон при наведении, `focus-visible:` показывает обводку при видимом фокусе, например при переходе клавишей Tab. `transition-colors` делает изменение цвета плавным. [Состояния](https://tailwindcss.com/docs/hover-focus-and-other-states)

Классы `inline-flex items-center gap-2` выравнивают иконку и текст кнопки и задают промежуток между ними. Декоративному изображению задают `alt=""`, встроенному SVG - `aria-hidden="true"`. Кнопке только с иконкой нужна доступная подпись, например `aria-label="В избранное"`

## Адаптивность и mobile-first

Mobile-first - порядок разработки, при котором сначала задают базовую компоновку для узкого экрана, затем добавляют изменения при увеличении доступной ширины. Сначала определите порядок блоков в HTML, чтобы он был удобен для чтения на телефоне

Классы без префикса действуют на всех ширинах. Префиксы `sm:`, `md:`, `lg:` включают отдельное правило начиная с указанного брейкпоинта, включая более широкие экраны

| Префикс | Минимальная ширина по умолчанию |
| ------- | ------------------------------- |
| `sm:`   | 40rem, обычно 640px             |
| `md:`   | 48rem, обычно 768px             |
| `lg:`   | 64rem, обычно 1024px            |
| `xl:`   | 80rem, обычно 1280px            |
| `2xl:`  | 96rem, обычно 1536px            |

Значения в пикселях приведены для исходного размера шрифта браузера `16px`. Для самого узкого экрана задавайте обычный класс, например `p-4`. `sm:p-6` включится с 640px при стандартных настройках

### От одной колонки к трем

```html
<div class="grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
  <section aria-label="Фотографии товара" class="min-w-0">
    <p>Здесь галерея</p>
  </section>
  <section aria-label="Информация о товаре" class="min-w-0">
    <p>Здесь название и характеристики</p>
  </section>
  <section
    aria-label="Покупка"
    class="min-w-0 rounded-2xl bg-slate-50 p-4 md:col-span-2 lg:col-span-1 lg:p-6"
  >
    <p>Здесь цена и кнопки</p>
  </section>
</div>
```

1. На узком экране `grid-cols-1` размещает все три блока по очереди
2. От `md` появляются две колонки, `md:col-span-2` растягивает покупку на всю следующую строку
3. От `lg` появляются три колонки, `lg:col-span-1` возвращает покупке одну колонку, а `lg:p-6` увеличивает внутренние отступы

Для шапки подходящая последовательность классов - `flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between`. На телефоне элементы идут сверху вниз, на широком экране становятся в ряд

Префикс относится к одному классу. Запись `md:flex items-center` включает Flexbox от `md`, а выравнивание задано для всех размеров. Если оба правила должны включаться вместе, пишут `md:flex md:items-center`

Проверяйте промежуточные ширины и границы брейкпоинтов. Длинный заголовок должен переноситься, изображение - помещаться в контейнер. [Адаптивность в Tailwind](https://tailwindcss.com/docs/responsive-design)

## Подключение через собранный CSS

CLI - инструмент командной строки. Он читает классы из HTML и создает CSS-файл, который подключается через `link`

| Вопрос                  | Play CDN                            | Сборка через CLI                                              |
| ----------------------- | ----------------------------------- | ------------------------------------------------------------- |
| Где создаются стили     | В браузере посетителя               | На компьютере разработчика                                    |
| Подготовка              | Подключение скрипта                 | Установка инструмента и запуск команды                        |
| Что получает браузер    | HTML и программу обработки Tailwind | HTML и готовый CSS                                            |
| После изменения классов | Браузер обрабатывает страницу       | Нужна новая сборка, ее можно автоматизировать через `--watch` |

### Файлы проекта

```text
product/
|-- index.html
|-- images/
`-- css/
    |-- input.css
    `-- styles.css
```

`input.css` - исходный файл для компилятора, `styles.css` появится после сборки

### Установка и запуск

Для приведенных команд установите актуальную LTS-версию Node.js вместе с npm и откройте терминал в папке `product`. npm устанавливает пакеты, npx запускает установленный инструмент

Windows, PowerShell

```powershell
npm install --save-dev tailwindcss@4 @tailwindcss/cli@4
```

macOS, Terminal

```sh
npm install --save-dev tailwindcss@4 @tailwindcss/cli@4
```

Появятся `node_modules`, `package.json` и файл фиксации версий `package-lock.json`. В `css/input.css` запишите

```css
@import "tailwindcss";
@source "../index.html";
```

Директива `@source` явно указывает HTML-файл для поиска классов относительно `input.css`. [Поиск классов](https://tailwindcss.com/docs/detecting-classes-in-source-files)

Запустите сборку и наблюдение за изменениями

Windows, PowerShell

```powershell
npx @tailwindcss/cli -i ./css/input.css -o ./css/styles.css --watch
```

macOS, Terminal

```sh
npx @tailwindcss/cli -i ./css/input.css -o ./css/styles.css --watch
```

В `head` удалите строку подключения Play CDN и добавьте

```html
<link rel="stylesheet" href="css/styles.css" />
```

При изменении классов в HTML режим `--watch` пересобирает CSS. Для остановки нажмите Ctrl+C. Однократную сборку выполняют той же командой с `--minify` на месте `--watch`

На сервер загружают HTML, изображения и готовый `styles.css`. Node.js нужен на этапе сборки. Официальный CLI также доступен отдельным исполняемым файлом для своей ОС. [Установка Tailwind CLI](https://tailwindcss.com/docs/installation/tailwind-cli)

## Поиск ошибок и документация

Если страница отображается без оформления, проверьте загрузку CDN-скрипта или `styles.css` во вкладке `Network`. При сборке убедитесь, что компилятор завершился успешно и видит нужный HTML

Если не работает отдельный класс, проверьте его написание и активный брейкпоинт. В `Elements` выберите элемент, в `Styles` найдите созданное правило, в `Computed` посмотрите итоговое значение свойства

Ищите классы в справочнике по CSS-свойству, например `padding`, `font-size` или `grid-template-columns`. В начале страницы документации указаны классы и соответствующие им правила CSS. [Документация Tailwind CSS](https://tailwindcss.com/docs)
