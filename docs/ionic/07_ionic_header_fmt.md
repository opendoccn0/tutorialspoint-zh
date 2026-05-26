# 离子 - 标头

* * *

**Ionic 标题栏**位于屏幕顶部。它可以包含标题、图标、按钮或其他一些元素。您可以使用预定义的标头类别。您可以在本教程中查看所有内容。

## 添加标题

您可能在应用程序中使用的所有栏的主要类是`bar`。此类将始终应用于应用程序中的所有栏。所有`bar`子类都将使用前缀 – `bar`。

如果要创建标题，则需要在主`bar`类之后添加`bar-header`。打开`www/index.html`文件并在`body`标记内添加标头类。我们向`index.html`主体添加一个标头，因为我们希望它在应用程序的每个屏幕上都可用。

由于`bar-header`类应用了默认（白色）样式，因此我们将在其顶部添加标题，以便您可以将其与屏幕的其余部分区分开来。

```
<div class = "bar bar-header">
   <h1 class = "title">Header</h1>
</div>
```

上面的代码将产生以下屏幕 -

![离子标头](img/9be8ee174dc2891b539ae37bb4c777f0.png)

## 标题颜色

如果您想设置标题样式，只需向其添加适当的颜色类即可。当您设计元素的样式时，您需要将主元素类作为前缀添加到颜色类中。由于我们正在设计标题栏的样式，因此前缀类将为`bar`，并且我们要在本示例中使用的颜色类为`positive`（蓝色）。

```
<div class = "bar bar-header bar-positive">
   <h1 class = "title">Header</h1>
</div>
```

上面的代码将产生以下屏幕 -

![离子标头颜色](img/a30cb685d45374f068e8d883234b90d2.png)

您可以使用以下九个类中的任何一个来为您的应用程序标题提供您选择的颜色 -

| 颜色等级 | 描述 | 结果 |
| --- | --- | --- |
| `bar-light` | 用于白色 |   |
| `bar-stable` | 用于浅灰色 |   |
| `bar-positive` | 用于蓝色 |   |
| `bar-calm` | 用于浅蓝色 |   |
| `bar-balanced` | 用于绿色 |   |
| `bar-energized` | 用于黄色 |   |
| `bar-assertive` | 用于红色 |   |
| `bar-royal` | 用于紫罗兰色 |   |
| `bar-dark` | 用于黑色 |   |

## 标题元素

我们可以在标题中添加其他元素。以下代码是在标题内添加**菜单**按钮和**主页**按钮的示例。我们还将在标题按钮顶部添加图标。

```
<div class = "bar bar-header bar-positive">
   <button class = "button icon ion-navicon"></button>
   <h1 class = "title">Header Buttons</h1>
   <button class = "button icon ion-home"></button>
</div>
```

上面的代码将产生以下屏幕 -

![离子标题按钮](img/eca9931472102af2c6142aa5b49064bc.png)

## 子标题

您可以创建一个位于标题栏正下方的子标题。以下示例将展示如何向您的应用添加标题和子标题。在这里，我们使用“自信”（红色）颜色类别设置子标题的样式。

```
<div class = "bar bar-header bar-positive">
   <button class = "button icon ion-navicon"></button>
   <h1 class = "title">Header Buttons</h1>
   <button class = "button icon ion-home"></button>
</div>

<div class = "bar bar-subheader bar-assertive">
   <h2 class = "title">Sub Header</h2>
</div>
```

上面的代码将产生以下屏幕 -

![离子子标头](img/5c4f9ee0ad76cbc3df0d6727f6c1b945.png)

当您的路线更改为任何应用程序屏幕时，您会注意到标题和子标题覆盖了一些内容，如下面的屏幕截图所示。

![离子隐藏内容](img/da7992b9aae669f005980895a2972629.png)

要解决此问题，您需要将`has-header`或`has-subheader`类添加到屏幕的`ion-content`标签中。从`www/templates`打开 HTML 文件之一，并将`has-subheader`类添加到`ion-content`中。如果您仅在应用程序中使用标头，则需要添加`has-header`类。

```
<ion-content class = "padding has-subheader">
```

上面的代码将产生以下屏幕 -

![离子子标头](img/f6b4455e8917edfd0c76645dfa6e9444.png)