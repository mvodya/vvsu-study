# 网页界面的无障碍设计

## 人们如何使用网页

可以通过一项具体任务来检查网页的无障碍性。假设你要在印刷海报前打开清单，找到并勾选 "检查版面边距"，然后移到下一项，确认上一项仍处于选中状态

| 使用场景 | 用户如何操作网页 | 界面设计要点 |
| --- | --- | --- |
| 看不到屏幕 | 通过屏幕阅读器听取网页内容，或通过盲文显示器阅读 | 清晰的标题、表单控件的标签、图片的文字说明 |
| 视力较弱，一次只能看到部分页面 | 放大页面或使用屏幕放大镜 | 足够的对比度、文字自动换行、标签紧靠对应的控件 |
| 难以精确移动指针 | 使用键盘、语音命令或专用的辅助开关 | 清晰可见的焦点、较大的点击区域、含义明确的操作名称 |
| 听不到音轨中的声音 | 阅读字幕或文字稿 | 对白、说话者的名字和对理解情节有帮助的声音描述 |
| 难以记住较长的操作说明 | 返回某个步骤重新查看 | 简短的分组、清晰的标题、始终可见的字段提示 |

人们遇到的限制可能是长期的、暂时的，也可能与所处的环境有关。听障观众和在车上静音看视频的乘客都需要字幕。手部受伤时，使用键盘可能更方便

[辅助技术与网页操作方式](https://www.w3.org/WAI/people-use-web/tools-techniques/) · [字幕与声音描述](https://www.w3.org/WAI/media/av/captions/)

## 屏幕阅读器能获取哪些信息

屏幕阅读器可以朗读页面内容，也可以把内容输出到盲文显示器上。盲文显示器通过可升降的点组成字符，用户用手指触摸就能阅读。macOS 内置了屏幕阅读器 VoiceOver（旁白）。Windows 用户可以使用 NVDA 等屏幕阅读器

浏览器根据 HTML 和样式构建**无障碍树**（Accessibility Tree）。其中包含标题、文本、链接、控件以及它们之间的关系。屏幕阅读器通过操作系统获取这些信息

```html
<label>
  <input type="checkbox" checked />
  检查版面边距
</label>
```

| 属性 | 值 | 来源 |
| --- | --- | --- |
| 名称（Name） | 检查版面边距 | 与控件关联的 `label` 中的文字 |
| 角色（Role） | `checkbox` | `input` 的类型 |
| 状态（Checked） | `true` | 复选框当前已选中 |

焦点移到该控件时，你可能会听到 "检查版面边距，复选框，已选中"。具体措辞取决于屏幕阅读器及其设置。按空格键后，选中状态会改变。HTML 中的 `checked` 属性指定初始状态，操作后该属性仍保留在 HTML 代码中

屏幕阅读器可以分别列出页面中的标题、链接和表单控件。如果只把段落的字号调大，这段文字就不会出现在标题列表中。如果所有链接都叫 "了解更多"，用户很难从链接列表中判断每个链接指向哪里。可以给链接起一个具体的名称，例如 "印刷文件要求"

### 标签、图片与 ARIA（Accessible Rich Internet Applications）

- 用 `<html lang="zh-CN">` 指定简体中文页面的语言。屏幕阅读器可以根据页面语言选择语音和发音方式
- 使用 `header`、`nav`、`main` 和 `footer` 划分页面区域。页面标题放在 `h1` 中，各部分的标题使用 `h2`，下一级标题使用 `h3`
- 在 `alt` 中说明完成任务所需的图片信息。例如，路线图的说明可以写成 "从院子进入工作室，入口在左边第二扇门"。装饰性图片使用空的替代文本 `alt=""`
- 带文字的按钮已经有了无障碍名称。可以给按钮内的装饰性 SVG 图标添加 `aria-hidden="true"`，将图标从无障碍树中隐藏。按钮本身和所有能获得焦点的元素都应保留在树中
- 如果按钮只有图标，可以用 `aria-label="下载设计稿"` 或在按钮内添加 `<span class="sr-only">下载设计稿</span>` 来提供名称。`sr-only` 类在视觉上隐藏文字，屏幕阅读器仍能读取它

ARIA 属性可以补充元素的信息。例如，`aria-describedby` 通过说明文字的 `id` 将说明与控件关联。单独给 `div` 添加 `role="button"` 不会让它支持键盘操作。`button` 本身就支持键盘操作

## 表单与 Tailwind CSS 中的状态

### 输入框与标签

```html
<label for="copies" class="block font-semibold">印刷数量</label>
<input
  id="copies"
  type="number"
  min="1"
  aria-describedby="copies-hint"
  class="w-28 rounded-lg border border-slate-500 p-2"
/>
<p id="copies-hint" class="text-sm text-slate-700">
  请输入印刷份数，至少 1 份
</p>
```

`for` 的值必须与输入框唯一的 `id` 一致。点击 "印刷数量"，焦点就会移到输入框。输入内容后，标签依然可见。`placeholder` 中的占位文字在用户开始输入时就会消失

### 可以独立勾选的复选框

```html
<form>
  <fieldset>
    <legend class="font-semibold">印前检查</legend>
    <label class="flex cursor-pointer items-center gap-3 py-3">
      <input
        type="checkbox"
        class="peer size-5 shrink-0 accent-blue-700 focus-visible:outline-2
                    focus-visible:outline-offset-4 focus-visible:outline-blue-700"
      />
      <span class="peer-checked:text-slate-600 peer-checked:line-through">
        检查版面边距
      </span>
    </label>
  </fieldset>
  <button
    type="reset"
    class="rounded-lg bg-blue-700 px-4 py-2 text-white
          focus-visible:outline-2 focus-visible:outline-offset-4 focus-visible:outline-blue-700"
  >
    清除勾选
  </button>
</form>
```

- `form` 将控件组织在同一张表单中。`type="reset"` 按钮把所属表单的各个控件恢复到初始状态。如果复选框在 HTML 中带有 `checked` 属性，重置后它会重新被选中
- `fieldset` 将相关控件归为一组，`legend` 给这组控件命名。焦点进入该组时，屏幕阅读器可以读出组名
- 这里的复选框嵌套在 `label` 中，两者自动关联。点击整行的任意位置，包括内边距区域，都可以切换选中状态
- 将 `peer` 类添加到需要跟踪其状态的控件上。选中复选框时，`peer-checked:line-through` 会给标签文字加上删除线。包含文字的 `span` 必须位于复选框之后，且两者必须有同一个直接父元素
- `accent-blue-700` 设置复选框选中时的强调色。`focus-visible:outline-2` 在控件获得键盘焦点时绘制轮廓线。按空格键，再按 `Tab`。复选框保持选中，焦点轮廓移到按钮上

截图中的示例文字为俄语。对照下面的三张图，观察勾选标记和蓝色焦点轮廓的变化

| 1. 按 `Tab` 将焦点移到复选框 | 2. 按空格键 | 3. 再按一次 `Tab` |
| --- | --- | --- |
| ![焦点位于未选中的复选框上](assets/accessibility/focus-1.png) | ![焦点仍在复选框上，框中出现勾选标记，标签文字加上了删除线](assets/accessibility/focus-2.png) | ![焦点移到按钮上，复选框仍然处于选中状态](assets/accessibility/focus-3.png) |

现在按空格键会发生什么？观察第三张图中的轮廓线。此时按空格键会触发重置按钮

[表单控件的标签](https://www.w3.org/WAI/tutorials/forms/labels/) · [控件分组](https://www.w3.org/WAI/tutorials/forms/grouping/) · [Tailwind 中的兄弟元素状态](https://tailwindcss.com/docs/hover-focus-and-other-states#styling-based-on-sibling-state)

### 从多个选项中选择一项

```html
<fieldset>
  <legend>纸张</legend>
  <label><input type="radio" name="paper" value="matte" checked /> 哑光纸</label>
  <label><input type="radio" name="paper" value="glossy" /> 光面纸</label>
</fieldset>
```

同一表单中 `name` 相同的单选按钮组成一组。选择光面纸时，哑光纸的选中状态会自动取消。每个选项都有自己的 `value` 值

### 可展开的提示

```html
<details>
  <summary
    class="cursor-pointer py-2 font-medium underline
                  focus-visible:outline-2 focus-visible:outline-blue-700"
  >
    如何检查版面边距？
  </summary>
  <p>打开参考线，检查文字与裁切线之间的距离。</p>
</details>
```

无论内容展开还是折叠，`summary` 始终可见。浏览器会自动将展开状态告知屏幕阅读器。把提示放在控件标签旁边，让用户可以分开操作，既能查看提示，也能切换勾选状态

## 使用键盘检查页面

只用键盘从头到尾操作一遍页面。每次按键前，都应该能看出当前哪个元素会响应操作。对于普通页面，按照合理的顺序编写 HTML 即可。给 `tabindex` 设置正值会改变焦点移动顺序，使导航变得更复杂

| 按键 | 操作 |
| --- | --- |
| `Tab`、`Shift + Tab` | 将焦点移到下一个或上一个控件 |
| `空格键` | 选中或取消选中复选框 |
| `Enter` | 打开链接 |
| `Enter` 或 `空格键` | 触发按钮，或在 `summary` 上展开或收起提示内容 |
| 方向键 | 在同一组单选按钮之间切换选项 |

按 `Tab` 移动焦点时，通常会跳过标题和段落。屏幕阅读器有专门的命令可以阅读这些内容

## 在 Chrome DevTools 中检查页面

在 Chrome 中打开包含 "印前检查" 表单的页面。在 `Elements` 中查看浏览器如何确定复选框的名称。在 `Rendering` 中检查去掉颜色后能否区分不同状态。在 `Lighthouse` 中分别检查页面的初始状态和勾选部分事项后的状态

### 名称、角色与状态

勾选 "检查版面边距"。右键点击复选框本身，选择 "检查"（Inspect）。在 `Elements` 面板中选中 `input` 元素，在侧栏的 `Accessibility` 选项卡中展开 `Computed properties`。如果没有看到该选项卡，请打开侧栏的更多选项卡菜单

![DevTools 中复选框的名称意为 "检查版面边距"，角色为 checkbox，Checked 的值为 true](assets/accessibility/checkbox.png)

展开 `Name`。其中的 `From label (wrapped)` 表示复选框的名称来自包裹它的 `label`。将这个名称与页面上显示的文字进行核对。`Role` 的值应为 `checkbox`

开启 `Show accessibility tree`，查看整个页面的无障碍树。回到页面，取消勾选，检查属性是否变为 `Checked: false`。如果面板中的值没有更新，先在树中选中其他节点，再重新选中复选框

![无障碍树中可以看到 main 主区域、"印前检查" 标题和 "检查版面边距" 复选框](assets/accessibility/tree.png)

在左侧树中找到 `heading` 和 `checkbox`。浏览器向辅助技术传递页面结构时会跳过标有 `Ignored` 的节点。这些节点内部仍可能包含辅助技术可以访问的元素。[Chrome DevTools 无障碍工具](https://developer.chrome.com/docs/devtools/accessibility/reference)

### 对比度与缩放

[WCAG](https://www.w3.org/WAI/standards-guidelines/wcag/) 是《Web 内容无障碍指南》。它规定了三个符合性等级。A级包含基本要求，AA 级包含 A 级和 AA 级的要求，AAA 级涵盖全部三个等级的要求

以下是 WCAG 2.2 中 AA 级的几项要求

- [文字与背景的对比度](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)至少为 `4.5:1`，大号文字至少为 `3:1`。大号文字指字号至少为 `24px` 的常规字重文字，或字号至少约为 `18.67px` 的粗体文字
- [传达重要信息的图形细节](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html)与相邻颜色的对比度至少为 `3:1`。例如，如果用户需要通过设计者绘制的边框来识别输入框，该边框就应满足这一要求
- [点击区域](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html)通常应至少为 `24 × 24` CSS 像素。这项要求有一些例外，例如目标之间有足够的间距。可以给 `label` 添加内边距，扩大复选框的点击区域

在 `Elements` 中选中包含文字的元素。在 `Styles` 选项卡中点击 `color` 属性旁的色块。`Contrast ratio` 一行显示文字与背景的对比度。勾选复选框后，再检查一次标签文字的对比度

![Chrome 取色器显示，文字颜色 #516076 与白色背景的对比度为 6.39 比 1](assets/accessibility/contrast.png)

如果浏览器无法确定背景色，可以在[对比度检查工具](https://webaim.org/resources/contrastchecker/)中检查这两种颜色。文字叠加在照片上时，可读性取决于文字下方的图像区域。给文字加上纯色底可以保持对比度稳定

### 颜色、缩放与动效

在 DevTools 中，Windows 用户按 `Ctrl + Shift + P`，macOS 用户按 `Command + Shift + P`。输入 `Show Rendering` 并按 `Enter`。在 [Emulate vision deficiencies](https://developer.chrome.com/docs/devtools/rendering/apply-effects) 列表中选择 `Achromatopsia (no color)`

![Rendering 选项卡中已选择 Achromatopsia 模式，页面以灰度显示](assets/accessibility/rendering.png)

工作室还有哪些时段可以预约？上排用绿色标出空闲时段，下排还加上了文字说明

| 正常颜色 | 灰度显示 |
| --- | --- |
| ![两排中，10 点和 13 点的空闲时段都标为绿色，11 点和 12 点已被预约的时段都标为红色](assets/accessibility/times.png) | ![上排的色块看起来一样。根据下排的文字可以判断，10 点和 13 点可以预约](assets/accessibility/times-gray.png) |

检查自己的页面。切换到灰度显示后，还能看出哪些事项已经完成吗？可以配合颜色使用符号、文字或不同的字体样式来表示状态。检查完毕后，选择 `No emulation` 恢复原来的显示

在设备模式下将宽度设为 `320px`。检查较长的标签能否自动换行，阅读页面时是否需要横向滚动。退出设备模式，在浏览器菜单中将页面放大到 `200%`，再次用键盘操作表单。如果区块的高度固定，部分文字或焦点轮廓可能会被裁掉。[宽度减小时的内容重排](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html)

使用动画时，请考虑系统中减少动态效果的设置。例如，`motion-safe:transition-transform motion-safe:hover:scale-105` 只在用户没有要求减少动态效果时启用鼠标悬停放大效果

[在 Chrome 中检查对比度](https://developer.chrome.com/docs/devtools/accessibility/contrast) · [Tailwind 中的状态与系统偏好设置](https://tailwindcss.com/docs/hover-focus-and-other-states)

### 使用 Lighthouse 自动检查

通过本地服务器打开页面。在 DevTools 中选择 `Lighthouse`，在检查类别中只保留 `Accessibility`，然后点击 `Analyze page load`。检查时页面会重新加载

![Lighthouse 设置界面中已选中 Accessibility 类别，右侧是 Analyze page load 按钮](assets/accessibility/lighthouse.png)

要检查交互后的页面，请勾选几项任务，展开提示，然后选择 [Snapshot](https://developer.chrome.com/docs/devtools/lighthouse) 模式。点击 `Analyze page state`。该模式会检查页面的当前状态

![检查页面当前状态时，选择 Snapshot 模式和 Accessibility 类别](assets/accessibility/snapshot.png)

例如，下面这行代码会在复选框旁显示文字，但文字与复选框之间没有建立关联

```html
<input type="checkbox" /> 检查版面边距
```

在报告中展开 `Form elements do not have associated labels`。在 `Failing Elements` 列表中找到该控件，点击它，跳转到 `Elements` 面板中的对应位置

![Lighthouse 报告指出 input 元素缺少与之关联的标签](assets/accessibility/missing-label.png)

用同一个 `label` 包裹复选框和文字，保存文件并刷新页面。点击文字，确认复选框随之选中。再次运行检查，比较两次结果

在 Chrome 中也可以使用 [axe DevTools](https://www.deque.com/axe/devtools/extension/) 扩展程序进行自动检查

一张带有 `alt="照片"` 的图片已经有了替代文本。访客能根据这段文字在路线图上找到正确的入口吗？这需要手动检查。即使 Lighthouse 给出 100 分，也要用键盘完成一遍任务，并听一听屏幕阅读器如何朗读页面。[Lighthouse 无障碍评分方法](https://developer.chrome.com/docs/lighthouse/accessibility/scoring)

## 在 macOS 中使用 VoiceOver 检查页面

在 Safari 中打开同一张表单。找到复选框，将 VoiceOver 朗读的内容与 Chrome DevTools 中的 `Name`、`Role` 和 `Checked` 属性进行比较

1. 按 `Command + F5`，或在 "系统设置" 的 "辅助功能" 中开启 VoiceOver。部分键盘还需要同时按住 `Fn`
2. 在 VoiceOver 命令中，`VO` 代表修饰键，通常是 `Control + Option`。按住这两个键，再按左右方向键，可以在各元素之间移动。按 `VO + Shift + 下方向键` 进入一组元素，按 `VO + Shift + 上方向键` 退出该组
3. 按 `VO + U` 打开转子，其中按类别列出页面元素。用左右方向键选择标题或表单控件类别，再用上下方向键找到所需元素，按 `Enter`
4. 按 `VO + 空格键` 切换复选框的选中状态。移到重置按钮，再返回复选框。听一听它的名称和新的选中状态
5. 再次按 `Command + F5` 关闭 VoiceOver

[VoiceOver 使用手册](https://support.apple.com/zh-cn/guide/voiceover/welcome/mac) · [使用 VoiceOver 检查网页](https://webaim.org/articles/voiceover/)
