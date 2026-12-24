# 实验 10：使用 Tailwind CSS 制作活动落地页

## 任务

使用 Tailwind CSS 制作一个活动落地页。将活动海报、活动日程、嘉宾卡片和入场须知放在同一个页面上

本实验安排两次课，每次为一个双课时。请参考 [理论 07：Tailwind CSS](../07-tailwind_cn.md)、[理论 06：CSS 响应式布局](../06-responsive-css_cn.md) 和 [理论 08：网页界面的无障碍设计](../08-accessibility_cn.md)

## 可选主题

从下表中选择一个主题，也可以自拟主题。活动可以是真实的，也可以是虚构的。活动名称、城市、场地、日程和嘉宾都可以自行调整

| 主题 | 现场活动 |
| --- | --- |
| 1. 街机之夜（Ночь аркад） | 参加者玩街机游戏、绘制像素风角色，还可以参加街机比赛 |
| 2. 独立小志节（Тираж） | 独立出版社售卖小志（zine），即由创作者自行编印的小刊物。参加者可以用一张纸制作自己的小志 |
| 3. 听见城市 | 参加者录下街头、港口和市郊列车上的声音。晚上，音乐人将录音编成曲目，在音乐会上现场演奏 |
| 4. 一镜到底 | 各队用一个连续镜头拍摄短片。观众在电影院的院子里观看首映 |
| 5. 纸箱怪兽 | 各工作坊用硬纸板制作巨型怪兽。活动最后举行怪兽巡游 |
| 6. 衣橱交换 | 参加者互换衣物，在布料上印制图案，最后用一场时装秀展示改造后的服装 |
| 7. 图书速配 | 每人有三分钟时间让听众爱上一本书，同时保留结局的悬念 |
| 8. 日落之后 | 艺术家将动画投影到建筑外墙上。参加者沿着夜游路线漫步城市，欣赏作品 |
| 9. 银幕上的汤 | 厨师现场制作电影和动画里的菜肴，观众同时观看这些菜肴出场的片段 |
| 10. 一日博物馆 | 居民带来有故事的物件。插画师绘制展品标签，物主担任讲解员 |

## 第一次课 - 活动海报与日程

1. 创建 `lab10-landing` 文件夹，在其中创建 `index.html` 文件和 `images` 文件夹。通过 [Play CDN](../07-tailwind_cn.md#第一个使用-play-cdn-的文件) 引入 Tailwind CSS 4。使用 Tailwind 类完成布局和样式，不自行编写 JavaScript。动画所需的 CSS 可以写在 `head` 中的 `<style>` 里
2. 在页眉放置主办方的名称或标志，并添加三个指向页面内不同区域的链接，例如 "活动日程"、"嘉宾介绍" 和 "入场须知"。使用 `href` 和 `id` 将链接与对应区域关联起来
3. 在首屏用 `h1` 显示活动名称，列出日期、开始时间、所在城市，配上简短介绍和一幅带有视差滚动效果的分层插图。在页面的另一个区域再次使用海报中的一个图形元素
4. 突出你最希望访客采取的行动。把链接做成按钮样式，用具体的文字说明点击后能做什么。例如，"我想玩" 链接到参赛须知，"选择场次" 链接到电影放映日程
5. 按时间顺序安排至少四项活动。每项都要写明开始时间、名称以及简短说明或活动形式。其中至少两项要注明由谁主持

### 首屏示例

"街机之夜" 的拼贴图模仿了游戏中的角色选择界面。在宽屏上，拼贴图占据海报的右半边。在手机上，拼贴图移到 "我想玩"（Хочу играть）按钮下方

| 窗口宽度 `1280px` | 窗口宽度 `390px` |
| --- | --- |
| [!["街机之夜" 首屏左侧是活动名称、时间和 "我想玩" 按钮，右侧是由游戏和动画女角色组成的拼贴图](../assets/lab10/arcade-wide.png)](../assets/lab10/arcade-wide.png) | [![手机上，像素风女角色拼贴图位于 "我想玩" 按钮下方](../assets/lab10/arcade-mobile.png)](../assets/lab10/arcade-mobile.png) |

"独立小志节" 的海报由多张图片叠加而成。小志封面、胶带和写着 "Вход 0 ₽"（免费入场）的贴纸分别使用独立的图片

| 窗口宽度 `1280px` | 窗口宽度 `390px` |
| --- | --- |
| [!["独立小志节" 落地页上有醒目的活动名称、"入场须知" 链接和由三张封面组成的拼贴图](../assets/lab10/zine-wide.png)](../assets/lab10/zine-wide.png) | [![手机上，带有 "免费入场" 贴纸的拼贴图位于按钮下方](../assets/lab10/zine-mobile.png)](../assets/lab10/zine-mobile.png) |

### 图层与视差滚动

1. 用自己熟悉的图形编辑器准备素材，例如 Photoshop、Affinity、Pixelmator Pro、Figma、Krita 或 GIMP。将插图拆分为至少两个图层。例如，把封面放在一个图层上，把贴纸放在另一个图层上
2. 将每个图层单独导出为一个文件，保存在 `images` 文件夹中。导出贴纸时，裁掉四周的空白，保留透明背景。可以使用 PNG、WebP 或 SVG 格式
3. 在 HTML 中叠放各个图层，实现视差滚动效果。滚动页面时，一个图层应相对于另一个图层移动。滚回原处时，各图层应回到初始位置

两张截图展示的是同一张封面的同一处细节。向下滚动页面时，贴纸比封面上移得更快，露出了下方的感叹号。点击海报角落的暂停按钮可以让贴纸停止摇摆，此时滚动页面仍有视差效果

| 页面顶部 | 向下滚动 `320px` 后 |
| --- | --- |
| ![贴纸挡住了西里尔字母 У 旁边的感叹号](../assets/lab10/sticker-start.png) | ![贴纸上移到猫的胡须旁，下方露出了感叹号](../assets/lab10/sticker-scroll.png) |

容器的高度由 `covers.png` 这张图片决定。配合使用 [`relative` 和 `absolute`](../05-css-layout_cn.md#配合使用-relative-和-absolute)，就可以相对于容器的右边缘和下边缘定位贴纸。`w-1/3` 将贴纸的宽度设为容器宽度的三分之一

```html
<div class="relative mx-auto w-full max-w-xl">
  <img class="w-full" src="images/covers.png" alt="三本小志的封面">
  <img class="parallax absolute right-[4%] bottom-[8%] w-1/3 rotate-12"
       src="images/sticker.png" alt="免费入场">
</div>
```

在 `<style>` 中为 `parallax` 类添加以下规则

```css
@keyframes lift {
  to { translate: 0 -55%; }
}

@supports (animation-timeline: scroll(root)) and (animation-range: 0px 320px) {
  @media (prefers-reduced-motion: no-preference) {
    .parallax {
      animation: lift linear both;
      animation-timeline: scroll(root);
      animation-range: 0px 320px;
    }
  }
}
```

[`scroll(root)`](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-timeline) 将动画进度与页面的滚动位置关联起来。`animation-range` 指定贴纸移动所对应的滚动区间。从页面顶部向下滚动 `320px` 的过程中，贴纸会相对封面向上移动自身高度的 `55%`。滚动到 `160px` 时，贴纸正好移动了总距离的一半。请根据自己的构图调整移动距离

为开启了 "减少动态效果" 的用户保留静态版本。示例中的 `@media` 用于判断用户的偏好设置，`@supports` 用于检查浏览器是否支持相应的 CSS 属性

### 选做 - 背景动画

"街机之夜" 的背景中，星星以不同的速度来回移动。要实现这个效果，先在 `<style>` 中定义 [关键帧](../04-css-foundations_cn.md#关键帧)

```css
@keyframes drift {
  from { transform: translate(0, 0) scale(0.8); }
  to { transform: translate(24px, 16px) scale(1.35); }
}
```

将用于暂停动画的复选框和星星放在同一个带有 `relative` 类的容器中。带有 `peer` 类的复选框要放在星星前面

```html
<input id="pause" type="checkbox" class="peer motion-reduce:hidden">
<label for="pause" class="motion-reduce:hidden">暂停动画</label>
<span aria-hidden="true" class="absolute right-[15%] top-[6%] text-2xl
  motion-safe:animate-[drift_1.8s_ease-in-out_infinite_alternate]
  peer-checked:[animation-play-state:paused]">+</span>
```

`infinite` 让动画无限循环，`alternate` 让动画在每次播放结束后反向播放。勾选复选框时，`peer-checked:` 会暂停动画。开启 "减少动态效果" 后，`motion-safe:` 指定的动画不会播放，`motion-reduce:hidden` 会隐藏复选框和标签

## 第二次课 - 嘉宾介绍与入场须知

1. 制作至少三张嘉宾卡片。嘉宾可以是个人、团队或工作室。每张卡片都要配图，写明姓名或名称，并介绍这位嘉宾在活动中负责的内容
2. 将日程中的嘉宾姓名或名称做成链接。为每张卡片设置不同的 `id`，让每个链接都能直接跳转到对应的嘉宾卡片
3. 在 "入场须知" 中写明场地名称、地址、开放时间以及票价或免费入场信息。说明如何参加活动。用 `details` 和 `summary` 添加至少一个可以展开查看答案的问题，例如 "没有搭档也可以参加吗？"
4. 在页脚添加 "返回顶部" 链接

### 如何将日程与嘉宾卡片关联起来

在 "街机之夜" 的日程中，找到 19:00 开始的工作坊。点击这一行里的 "Лиса"（狐狸），就会跳转到这位画师的嘉宾卡片

[!["街机之夜" 的日程中，时间单独占一列。带下划线的主持人姓名链接到各自的嘉宾卡片](../assets/lab10/program.png)](../assets/lab10/program.png)

嘉宾头像沿用了首屏的像素画风格。可以使用 `target:outline-3` 为链接指向的卡片添加轮廓线，方便访客跳转后在三张卡片中一眼找到 "Лиса"

[!["街机之夜" 的嘉宾卡片中，负责主持工作坊的画师 Лиса 的卡片带有醒目的轮廓线](../assets/lab10/people.png)](../assets/lab10/people.png)

### 如何展示入场须知

在 "独立小志节" 页面的 "入场须知"（Как попасть）区域，访客可以直接看到地址和报名规则。工作坊所需的材料清单放在 `details` 中。按 `Tab` 键将焦点移到问题上，再按空格键展开答案。蓝色轮廓线标出了当前的焦点位置

[!["独立小志节" 页面的 "入场须知" 区域中，关于材料的问题带有焦点轮廓线，下方是展开的答案](../assets/lab10/visit.png)](../assets/lab10/visit.png)

## 页面布局与检查

- 使用 `header`、`nav`、`main`、`section` 和 `footer`。各区域的标题使用 `h2`，卡片中的嘉宾姓名或名称使用 `h3`
- 从窄屏布局开始。导航使用 Flexbox，嘉宾卡片使用 Grid。手机上将卡片排成一列，宽屏上排成三列。根据内容确定切换布局的断点
- 为图片填写合适的 `alt`，装饰性图片使用 `alt=""`。为正文中的链接添加下划线。为链接和 `summary` 设置 `hover:` 和 `focus-visible:` 状态的样式
- 在 Chrome DevTools 中检查页面在 `360px`、`768px`、`1280px` 以及这些宽度之间的显示效果。缓慢地上下滚动页面，检查海报的各个图层是否遮挡了文字或按钮。检查名称换行是否合理，确认页面没有出现横向滚动条
- 在 [Rendering 面板](https://developer.chrome.com/docs/devtools/rendering/emulate-css#prefers-reduced-motion) 中选择 `prefers-reduced-motion: reduce`，然后重新加载页面。滚动时，确认各图层之间的相对位置保持不变，背景也保持静止。检查完毕后切换回 `No emulation`
- 只用键盘操作页面。检查主按钮的跳转位置，从日程跳转到嘉宾卡片，展开问题的答案，最后返回页面顶部

答辩时，教师可能会要求你调整某个图层的移动距离，将主持人的姓名链接到另一张卡片，或更改平板电脑上显示的卡片列数
