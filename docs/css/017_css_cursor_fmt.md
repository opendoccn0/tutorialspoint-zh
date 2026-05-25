# CSS - 光标

CSS`cursor`属性决定鼠标光标悬停在应用该属性的元素上时的外观。此属性仅适用于具有鼠标和光标功能的环境。其主要目的是通过直观地表示某些功能来提高可用性。

## 可能的光标值

`cursor`属性可以具有以下值：

*   **`<url>`**：（可选）您可以灵活地使用一系列以逗号分隔的`url()`值，每个`url()`都指向一个图像文件。
*   **`<x> <y>`**：（可选）您可以选择指定定义光标热点的`x`和`y`坐标，并指定光标在光标图像中指向的确切位置。
*   **`<keyword>`**：需要一个关键字值来指定要使用的游标类型或在无法加载任何指定符号时要使用的备用游标。

## 基于关键字的游标值

下表列出了可用的关键字。

| 关键词 | 例子 | 描述 |
| --- | --- | --- |
| `auto` | ![](img/192f976facc44ca4de400b262f4d0b34.png) | 显示的光标由用户代理根据当前上下文确定。这是浏览器用来定义光标的默认属性。 |
| `default` | ![](img/192f976facc44ca4de400b262f4d0b34.png) | 默认光标根据平台的不同而有所不同，通常显示为箭头。 |
| `none` |  | 没有显示光标。 |
| `context-menu` | ![](img/c16af6e5bdee9450ece60f946d9ccc34.png) | 显示的光标是上下文菜单光标，表明可以访问上下文菜单。 |
| `help` | ![](img/e3eb11929d5ea5e3439ec917ec490329.png) | 显示的光标是帮助光标，显示可访问的帮助信息。 |
| `pointer` | ![](img/d9e8b478b01986681ad5e04fbaae8ff2.png) | 显示的光标为指针光标，表明该光标作为指向超链接的指示符。 |
| `progress` | ![](img/e3a9c697ad1b54ca9671a58c342eec08.png) | 显示的光标是进度光标，显示程序正在执行后台任务，允许用户保持与界面的交互，而不必等待其完成。 |
| `wait` | ![](img/cacb705ab67950a644c2533240ccdf34.png) | 显示的光标是光标，当前程序被占用，用户无法与界面交互，这种状态有时用沙漏或手表的图像来表示。 |
| `alias` | ![](img/e86c3cba82a88ebc61c4584fdee7482f.png) | 显示的光标为别名光标，表明需要生成别名或快捷方式。 |
| `copy` | ![](img/e2b22e744c9f285c642bbaaf37ca85d2.png) | 显示的光标是复制光标，表明需要创建某物的副本。 |
| `move` | ![](img/87068a57650f74d1b0423693a5db757a.png) | 显示的光标是移动光标，表示可以重新定位某些内容。 |
| `no-drop` | ![](img/bf3b2246bca042d9484a5f0df55f1b0c.png) | 显示的光标是不可放置光标，表明可能无法将项目放置在其当前位置。 |
| `not-allowed` | ![](img/1311200116ff5ff3c37d6e30667f3ec9.png) | 显示的光标是不允许的光标，表明请求的操作不会被执行。 |
| `grab` | ![](img/d0352e1d70e3dfcc6b5a54b70cf0189a.png) | 显示的光标为抓取光标，表示可以抓取该元素，并且可以拖动来重新定位它。 |
| `grabbing` | ![](img/2fc2e94d961f94dc6485d33f5fbad0bd.png) | 显示的光标为抓取光标，表示正在握住或拉动某物以方便其移动。 |
| `cell` | ![](img/d7fbd9160d6075fe633808afa725828a.png) | 显示的光标是单元格光标，显示选择表格单元格或一组单元格的选项。 |
| `crosshair` | ![](img/04124d1dc527e688c68e6e4b25cf2b40.png) | 显示的光标是十字光标，通常用于指示位图中元素的选择。 |
| `text` | ![](img/39e0c67b6cd27ad9f1d8e9115e6d70bf.png) | 显示的光标为文本光标，表明您可以选择通常由 I 形光标指示的文本。 |
| `vertical-text` | ![](img/eca2bf29389a798b8010a71dec5469ea.png) | 显示的光标为竖排文本光标，表明您可以选择竖排文本，通常由侧对齐的 I 条表示。 |
| `zoom-in` | ![](img/171067a34c71b7521615141d92ad6342.png) | 显示的光标是放大的，表示可以通过缩放来放大对象。 |
| `zoom-out` | ![](img/ae871292ce760e56b27f69ff6fc98ce2.png) | 显示的光标是缩小的，表示可以通过缩放来缩小对象。 |
| `all-scroll` | ![](img/ea09f8679a2793a7c9747142260a2365.png) | 显示的光标均为滚动光标，可以向任意方向滚动，也称为平移。 |
| `col-resize` | ![](img/e3ef93b6ca011ab496558e1d10aca90c.png) | 显示的光标是列调整大小光标，显示元素或列可能会进行水平调整大小，通常表示为指向左和右的箭头，由竖线分隔。 |
| `row-resize` | ![](img/02bafbb2303bcfb49a89fd61504fef6d.png) | 显示的光标是行调整大小光标，显示元素或行可能会进行垂直调整大小，通常由向上和向下的箭头表示，由水平条分隔。 |
| `n-resize` | ![](img/f141cbba75d436d30eb00334076794da.png) | 显示的光标为北向调整大小光标，显示北侧可以移动或移动。 |
| `e-resize` | ![](img/c8792ddb75f858cfe6bf6212d473d384.png) | 显示的光标为东向调整大小光标，显示东侧可以移动或移动。 |
| `s-resize` | ![](img/947239a32fbf8b0fe0e01c2b2912c590.png) | 显示的光标为南向调整大小光标，显示南侧可以移动或移动。 |
| `w-resize` | ![](img/e081e37aadb4b340a533c77e54baac72.png) | 显示的光标为西向调整大小光标，表明西侧可以移动或移动。 |
| `ne-resize` | ![](img/42d023f366adcb4c6550ffcb5901c43b.png) | 显示的光标为东北调整大小光标，显示双向调整大小的光标。 |
| `nw-resize` | ![](img/820162d8b8dd967d2ecbaecaed4f6af4.png) | 显示的光标为西北调​​整大小光标，显示双向调整大小的光标。 |
| `se-resize` | ![](img/fa0cf9ab7ef88ec0ce2e8d40b559835a.png) | 显示的光标为东南调整大小光标，显示双向调整大小的光标。 |
| `sw-resize` | ![](img/1dce822ad94c3150772d55bbfde0370a.png) | 显示的光标为西南调整大小光标，显示双向调整大小的光标。 |
| `ew-resize` | ![](img/4bcabfcf6036026b8fe02e813e4a6dab.png) | 显示的光标为东西向调整大小光标，显示双向调整大小的光标。 |
| `ns-resize` | ![](img/fe96ce5c32e067559638790dec0adc92.png) | 显示的光标为南北调整大小光标，显示双向调整大小的光标。 |
| `nesw-resize` | ![](img/dca3832a6ecc804c26704dbaef14dd5d.png) | 显示的光标为东北西南调整大小光标，显示双向调整大小的光标。 |
| `nwse-resize` | ![](img/5bf160f303671ecf1e03dd2e037be2a3.png) | 显示的光标为西北东南调整大小光标，显示双向调整大小的光标。 |

## 适用于

所有 HTML 元素。

## DOM语法

```
object.style.cursor = "pointer";
```

需要注意的几点：

*   `cursor`属性的特征是值的组合，其范围可以从零到多个`<url>`，用逗号分隔，后跟强制关键字（下节表中列出的所有关键字）值。
*   每个`<url>`应该指向一个图像文件。
*   浏览器将尝试加载指定的第一个图像，如果不能加载，则回退到下一个图像；如果无法加载图像（或者未指定图像），则回退到关键字值。

## CSS 光标 - 关键字值

下面的示例显示了 css 中各种类型的光标 -

# All CSS Cursors

以下是一个完整的 HTML 示例，展示了各种 CSS 光标效果。将鼠标悬停在色块上即可查看对应的光标样式。

```html
<html>
<head>
<title>All CSS Cursors</title>
<style>
   .demo-cursor {
      display: inline-block;
      background-color: LightYellow;
      width: 100px;
      height: 100px;
      margin: 10px;
      border: 3px solid #ccc;
      cursor: pointer;
   }
   .default { cursor: default; }
   .auto { cursor: auto; }
   .crosshair { cursor: crosshair; }
   .pointer { cursor: pointer; }
   .move { cursor: move; }
   .text { cursor: text; }
   .wait { cursor: wait; }
   .help { cursor: help; }
   .not-allowed { cursor: not-allowed; }
   .progress { cursor: progress; }
   .alias { cursor: alias; }
   .copy { cursor: copy; }
   .no-drop { cursor: no-drop; }
   .e-resize { cursor: e-resize; }
   .n-resize { cursor: n-resize; }
   .ne-resize { cursor: ne-resize; }
   .nw-resize { cursor: nw-resize; }
   .s-resize { cursor: s-resize; }
   .se-resize { cursor: se-resize; }
   .sw-resize { cursor: sw-resize; }
   .w-resize { cursor: w-resize; }
   .ew-resize { cursor: ew-resize; }
   .ns-resize { cursor: ns-resize; }
   .nesw-resize { cursor: nesw-resize; }
   .nwse-resize { cursor: nwse-resize; }
   .col-resize { cursor: col-resize; }
   .row-resize { cursor: row-resize; }
   .zoom-in { cursor: zoom-in; }
   .zoom-out { cursor: zoom-out; }
   .grab { cursor: grab; }
   .grabbing { cursor: grabbing; }
</style>
</head>
<body>
<h1>All CSS Cursors, hover the mouse on the blocks.</h1>
   <div class="demo-cursor auto"><h3 style="text-align:center;">Auto</h3></div>
   <div class="demo-cursor default"><h3 style="text-align:center;">Default</h3></div>
   <div class="demo-cursor crosshair"><h3 style="text-align:center;">Crosshair</h3></div>
   <div class="demo-cursor pointer"><h3 style="text-align:center;">Pointer</h3></div>
   <div class="demo-cursor move"><h3 style="text-align:center;">Move</h3></div>
   <div class="demo-cursor text"><h3 style="text-align:center;">Text</h3></div>
   <div class="demo-cursor wait"><h3 style="text-align:center;">Wait</h3></div>
   <div class="demo-cursor help"><h3 style="text-align:center;">Help</h3></div>
   <div class="demo-cursor not-allowed"><h3 style="text-align:center;">Not-allowed</h3></div>
   <div class="demo-cursor progress"><h3 style="text-align:center;">Progress</h3></div>
   <div class="demo-cursor alias"><h3 style="text-align:center;">Alias</h3></div>
   <div class="demo-cursor copy"><h3 style="text-align:center;">Copy</h3></div>
   <div class="demo-cursor no-drop"><h3 style="text-align:center;">No-drop</h3></div>
   <div class="demo-cursor e-resize"><h3 style="text-align:center;">e-resize</h3></div>
   <div class="demo-cursor n-resize"><h3 style="text-align:center;">n-resize</h3></div>
   <div class="demo-cursor ne-resize"><h3 style="text-align:center;">ne-resize</h3></div>
   <div class="demo-cursor nw-resize"><h3 style="text-align:center;">nw-resize</h3></div>
   <div class="demo-cursor s-resize"><h3 style="text-align:center;">s-resize</h3></div>
   <div class="demo-cursor se-resize"><h3 style="text-align:center;">se-resize</h3></div>
   <div class="demo-cursor sw-resize"><h3 style="text-align:center;">sw-resize</h3></div>
   <div class="demo-cursor w-resize"><h3 style="text-align:center;">w-resize</h3></div>
   <div class="demo-cursor ew-resize"><h3 style="text-align:center;">ew-resize</h3></div>
   <div class="demo-cursor ns-resize"><h3 style="text-align:center;">ns-resize</h3></div>
   <div class="demo-cursor nesw-resize"><h3 style="text-align:center;">nesw-resize</h3></div>
   <div class="demo-cursor nwse-resize"><h3 style="text-align:center;">nwse-resize</h3></div>
   <div class="demo-cursor col-resize"><h3 style="text-align:center;">col-resize</h3></div>
   <div class="demo-cursor row-resize"><h3 style="text-align:center;">row-resize</h3></div>
   <div class="demo-cursor zoom-in"><h3 style="text-align:center;">Zoom-in</h3></div>
   <div class="demo-cursor zoom-out"><h3 style="text-align:center;">Zoom-out</h3></div>
   <div class="demo-cursor grab"><h3 style="text-align:center;">Grab</h3></div>
   <div class="demo-cursor grabbing"><h3 style="text-align:center;">Grabbing</h3></div>
</body>
</html>
```

## CSS 光标 - `<url>` 值

这是显示使用图像作为光标值的示例。

```html
<html>
<head>
<title>All CSS Cursors</title>
<style>
   .demo-cursor {
      display: inline-block;
      background-color: LightYellow;
      width: 100px;
      height: 100px;
      margin: 10px;
      border: 3px solid #ccc;
      cursor: url(images/try-it.jpg), pointer;
   }
</style>
</head>
<body>
<h1>Image CSS Cursors, hover the mouse on the block.</h1>
   <div class="demo-cursor"><h3 style="text-align:center;">Image Cursor</h3></div>
  </div>
</body>
</html>
```

## CSS 光标 - `<url>` 多个值

这是显示使用多个图像（逗号分隔）作为光标值的示例。

```html
<html>
<head>
<title>All CSS Cursors</title>
<style>
   .demo-cursor {
      display: inline-block;
      background-color: LightYellow;
      width: 100px;
      height: 100px;
      margin: 10px;
      border: 3px solid #ccc;
      cursor: url(images/try-it.jpg),url(images/cursor-pointer.png), crosshair;
   }
</style>
</head>
<body>
<h1>Image CSS Cursors, hover the mouse on the block.</h1>
   <div class="demo-cursor"><h3 style="text-align:center;">Image Cursor</h3></div>
  </div>
</body>
</html>
```

尝试将第一个图像文件名重命名为`try-it-1.jpg`（这样就找不到图像），然后执行程序。我们看到回退效果，即当第一个图像未找到源时，控件回退到第二个图像，并且该图像用作光标，即使未找到该光标，它也会回退到十字准线。