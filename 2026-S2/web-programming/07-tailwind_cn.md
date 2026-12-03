# Tailwind CSS

## utility 类如何工作

在 Tailwind CSS 中，通过 `class` 属性中的类设置样式。每个 utility 类设置一个属性或几个相关属性

```html
<p class="rounded-xl bg-blue-50 p-4 text-blue-900">配送至自提点</p>
```

这里，`rounded-xl` 设置圆角，`bg-blue-50` 设置浅蓝色背景，`p-4` 设置内边距，`text-blue-900` 设置深蓝色文字。Tailwind 查找已使用的类并生成 CSS 规则。[Utility 类](https://tailwindcss.com/docs/styling-with-utility-classes)

示例使用 Tailwind CSS 4

## 第一个使用 Play CDN 的文件

CDN 是用于分发文件的服务器网络。Play CDN 脚本将 Tailwind 加载到浏览器中，根据页面中的类生成 CSS

在 `index.html` 中引入

```html
<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1" />
    <title>商品详情页</title>
    <script src="https://cdn.jsdelivr.net/npm/@tailwindcss/browser@4"></script>
  </head>
  <body class="bg-slate-100 p-4 text-slate-900">
    <main class="mx-auto max-w-lg rounded-2xl bg-white p-6 shadow-sm">
      <h1 class="text-2xl font-bold">岩仓玲音手办</h1>
      <p class="mt-2 text-slate-600">Nendoroid 2356</p>
      <p class="mt-6 text-3xl font-bold">10 948 ₽</p>
      <button
        type="button"
        class="mt-4 rounded-xl bg-blue-600 px-6 py-3 font-semibold text-white"
      >
        加入购物车
      </button>
    </main>
  </body>
</html>
```

`mx-auto` 使区块水平居中，`max-w-lg` 限制其宽度。`mt-6` 在价格与描述之间留出间距。将它改为 `mt-2`，比较间距的变化

Play CDN 用于开发和原型制作。发布网站时，Tailwind 建议预先构建 CSS。[引入 Play CDN](https://tailwindcss.com/docs/installation/play-cdn)

## Preflight 基础样式

Tailwind 引入一组名为 Preflight 的基础样式。它移除默认间距，统一不同浏览器中的基础外观，并设置 `box-sizing: border-box`

`h1` 和 `h2` 的字号与字重通过类设置，例如 `text-3xl font-bold`。项目符号列表使用 `list-disc pl-6`，链接下划线使用 `underline`。[Preflight](https://tailwindcss.com/docs/preflight)

## 如何理解类名

默认主题中的间距单位为 `0.25rem`。因此，`p-4` 对应 `1rem`，`p-6` 对应 `1.5rem`。根元素字号为 `16px` 时，它们分别为 `16px` 和 `24px`

| 类 | 设置的效果 |
| --- | --- |
| `p-4`, `m-4` | 四个方向的内边距和外边距 |
| `px-6`, `py-3` | 水平和垂直方向的内边距 |
| `mt-4`, `mb-2` | 上外边距和下外边距 |
| `gap-4` | Flexbox 或 Grid 元素之间的间距 |
| `w-full`, `w-1/2` | 宽度为 100% 或 50% |
| `w-20`, `h-20` | 宽度和高度均为 5rem |
| `max-w-6xl`, `mx-auto` | 最大宽度为 72rem，并水平居中 |
| `min-w-0` | 允许元素在宽度方向收缩 |
| `text-sm`, `text-base`, `text-2xl` | 主题字号体系中的不同字号 |
| `font-medium`, `font-bold` | 字重为 500 和 700 |
| `leading-relaxed` | 行高为字号的 1.625 倍 |
| `text-slate-600`, `bg-white` | 文字颜色和背景颜色 |
| `border`, `border-slate-200` | 1px 边框及其颜色 |
| `rounded-xl`, `shadow-sm` | 圆角和较小的阴影 |
| `line-through`, `whitespace-nowrap` | 删除线和禁止换行 |

字母 `p` 和 `m` 分别表示 padding 和 margin，`x` 和 `y` 指定方向。在 `blue-600` 中，数字用于选择调色板中的色阶。[内边距](https://tailwindcss.com/docs/padding)

自定义值写在方括号中，例如 `max-w-[1180px]` 或 `bg-[#005bff]`。单个类名内部的空格用下划线表示，例如 `grid-cols-[2fr_1fr]`

写出完整的类名。当 `p-4 p-8` 发生冲突时，结果取决于生成的 CSS 中规则的顺序。对于同一属性和同一条件，保留一个类。[使用类](https://tailwindcss.com/docs/styling-with-utility-classes)

## Flexbox、Grid 与图片

```html
<div class="flex flex-wrap items-center justify-between gap-4">
  <p class="text-3xl font-bold">10 948 ₽</p>
  <p class="text-slate-600 line-through">29 956 ₽</p>
</div>
```

`flex` 启用 Flexbox，`flex-wrap` 允许换行，`items-center` 沿交叉轴对齐元素，`justify-between` 将剩余空间分配到元素之间

```html
<div class="grid grid-cols-3 gap-2">
  <img
    src="images/detail-1.jpg"
    alt="手办正面"
    class="aspect-square w-full rounded-lg border border-blue-600 object-contain"
  />
  <img
    src="images/detail-2.jpg"
    alt="手办与配件"
    class="aspect-square w-full rounded-lg border border-slate-200 object-contain"
  />
  <img
    src="images/detail-3.jpg"
    alt="手办套装"
    class="aspect-square w-full rounded-lg border border-slate-200 object-contain"
  />
</div>
```

`grid-cols-3` 创建三个等宽列。`aspect-square` 设置正方形图片区域。`object-contain` 将整个物品放入区域内，`object-cover` 填满区域，边缘可能被裁切。[Grid 列](https://tailwindcss.com/docs/grid-template-columns)、[图片适配](https://tailwindcss.com/docs/object-fit)

## 元素状态

冒号前的前缀指定类生效的条件

```html
<button
  type="button"
  class="rounded-xl bg-blue-600 px-6 py-3 font-semibold text-white
               transition-colors hover:bg-blue-700
               focus-visible:outline-2 focus-visible:outline-offset-2
               focus-visible:outline-blue-700"
>
  加入购物车
</button>
```

`hover:` 在鼠标悬停时改变背景，`focus-visible:` 在需要显示焦点时绘制轮廓，例如使用 Tab 键移动焦点时。`transition-colors` 使颜色变化平滑过渡。[状态](https://tailwindcss.com/docs/hover-focus-and-other-states)

`inline-flex items-center gap-2` 对齐按钮中的图标和文字，并设置两者之间的间距。装饰性图片使用 `alt=""`，内嵌 SVG 使用 `aria-hidden="true"`。只有图标的按钮需要无障碍名称，例如 `aria-label="收藏"`

## 响应式布局与 mobile-first

Mobile-first（移动优先）是一种开发顺序，先设置窄屏下的基础布局，再随着可用宽度增加添加调整。先确定 HTML 中各区块的顺序，使其适合在手机上阅读

没有前缀的类在所有宽度下生效。`sm:`、`md:`、`lg:` 前缀使单个规则从指定断点开始生效，并继续适用于更宽的屏幕

| 前缀 | 默认最小宽度 |
| --- | --- |
| `sm:` | 40rem，通常为 640px |
| `md:` | 48rem，通常为 768px |
| `lg:` | 64rem，通常为 1024px |
| `xl:` | 80rem，通常为 1280px |
| `2xl:` | 96rem，通常为 1536px |

表中的像素值对应浏览器初始字号为 `16px` 的情况。为最窄的屏幕设置普通类，例如 `p-4`。默认设置下，`sm:p-6` 从 640px 开始生效

### 从一列到三列

```html
<div class="grid grid-cols-1 gap-6 md:grid-cols-2 lg:grid-cols-3">
  <section aria-label="商品图片" class="min-w-0">
    <p>此处放置图片展示区</p>
  </section>
  <section aria-label="商品信息" class="min-w-0">
    <p>此处放置名称和参数</p>
  </section>
  <section
    aria-label="购买"
    class="min-w-0 rounded-2xl bg-slate-50 p-4 md:col-span-2 lg:col-span-1 lg:p-6"
  >
    <p>此处放置价格和按钮</p>
  </section>
</div>
```

1. 在窄屏上，`grid-cols-1` 使三个区块依次纵向排列
2. 从 `md` 开始变为两列，`md:col-span-2` 使购买区占据下一行的全部宽度
3. 从 `lg` 开始变为三列，`lg:col-span-1` 使购买区重新占据一列，`lg:p-6` 增加其内边距

页眉可以使用 `flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between`。在手机上，元素从上到下排列，在宽屏上排列成一行

一个前缀只作用于一个类。`md:flex items-center` 从 `md` 开始启用 Flexbox，而对齐规则在所有尺寸下都有设置。如果两条规则应同时启用，写作 `md:flex md:items-center`

检查中间宽度和断点边界。长标题应能换行，图片应适应容器宽度。[Tailwind 响应式布局](https://tailwindcss.com/docs/responsive-design)

## 引入构建后的 CSS

CLI 是命令行工具。它读取 HTML 中的类，生成通过 `link` 引入的 CSS 文件

| 问题 | Play CDN | 通过 CLI 构建 |
| --- | --- | --- |
| 在哪里生成样式 | 访问者的浏览器中 | 开发者的电脑上 |
| 准备工作 | 引入脚本 | 安装工具并运行命令 |
| 浏览器接收什么 | HTML 和 Tailwind 处理程序 | HTML 和生成好的 CSS |
| 修改类之后 | 浏览器处理页面 | 需要重新构建，可通过 `--watch` 自动完成 |

### 项目文件

```text
product/
|-- index.html
|-- images/
`-- css/
    |-- input.css
    `-- styles.css
```

`input.css` 是编译器的输入文件，`styles.css` 在构建后生成

### 安装与运行

执行以下命令前，安装当前 LTS 版本的 Node.js 及 npm，并在 `product` 文件夹中打开终端。npm 用于安装包，npx 用于运行已安装的工具

Windows，PowerShell

```powershell
npm install --save-dev tailwindcss@4 @tailwindcss/cli@4
```

macOS，Terminal

```sh
npm install --save-dev tailwindcss@4 @tailwindcss/cli@4
```

安装后会出现 `node_modules`、`package.json` 和锁定版本的文件 `package-lock.json`。在 `css/input.css` 中写入

```css
@import "tailwindcss";
@source "../index.html";
```

`@source` 指令明确指定用于查找类的 HTML 文件，路径相对于 `input.css`。[检测类](https://tailwindcss.com/docs/detecting-classes-in-source-files)

启动构建并监听文件变化

Windows，PowerShell

```powershell
npx @tailwindcss/cli -i ./css/input.css -o ./css/styles.css --watch
```

macOS，Terminal

```sh
npx @tailwindcss/cli -i ./css/input.css -o ./css/styles.css --watch
```

在 `head` 中删除引入 Play CDN 的那一行，并添加

```html
<link rel="stylesheet" href="css/styles.css" />
```

HTML 中的类发生变化时，`--watch` 模式会重新构建 CSS。按 Ctrl+C 停止。执行一次性构建时，使用相同命令，将 `--watch` 改为 `--minify`

上传到服务器的文件包括 HTML、图片和生成好的 `styles.css`。Node.js 用于构建阶段。官方 CLI 也提供适用于不同操作系统的独立可执行文件。[安装 Tailwind CLI](https://tailwindcss.com/docs/installation/tailwind-cli)

## 排查错误与查阅文档

如果页面没有样式，在 `Network` 面板检查 CDN 脚本或 `styles.css` 是否加载。使用构建方式时，确认编译器成功运行并能找到对应的 HTML

如果某个类没有生效，检查拼写和当前生效的断点。在 `Elements` 中选择元素，在 `Styles` 中找到生成的规则，在 `Computed` 中查看属性的最终值

可以按 CSS 属性查找类，例如 `padding`、`font-size` 或 `grid-template-columns`。文档页面开头列出了类及其对应的 CSS 规则。[Tailwind CSS 文档](https://tailwindcss.com/docs)
