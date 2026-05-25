# Ionic - 列表

* * *

**列表**是任何 Web 或移动应用程序中最受欢迎的元素之一。它们通常用于显示各种信息。它们可以与其他 HTML 元素结合起来创建不同的菜单、选项卡或打破纯文本文件的单调。Ionic 框架提供了不同的列表类型以方便使用。

## 创建离子列表

每个列表都是由两个元素创建的。当您想要创建基本列表时，您的**<ul>**标记需要分配**列表**类，并且您的**<li>**标记将使用**项目**类。另一个有趣的事情是，您甚至不需要在列表中使用**<ul>**、**<ol>**和**<li>标签。**您可以使用任何其他元素，但重要的是适当地添加**列表**和**项目**类。

```
<div class = "list">
   <div class = "item">Item 1</div>
   <div class = "item">Item 2</div>
   <div class = "item">Item 3</div>
</div>

```

上面的代码将产生以下屏幕 -

![离子列表](img/e22bf48992f6c7307701051472b6ea77.png)

## 插图列表

**当您需要一个列表来填充您自己的容器时，您可以在列表**类之后添加**list-insets**。这将为它添加一些边距，并根据您的容器调整列表大小。

 **```
<div class = "list list-inset">
   <div class = "item">Item 1</div>
   <div class = "item">Item 2</div>
   <div class = "item">Item 3</div>
</div>

```

上面的代码将产生以下屏幕 -

![离子列表插图](img/0a750a630582eef30120320efb86f2d8.png)

## 物品分隔器

分隔线用于将一些元素组织成逻辑组。Ionic 为我们提供了**item-divider**类。同样，与所有其他 Ionic 元素一样，我们只需在**item**类之后添加**item-divider**类。项目分隔符可用作列表标题，因为默认情况下它们具有比其他列表项更强的样式。

 **```
<div class = "list">
   <div class = "item item-divider">Item Divider 1</div>
   <div class = "item">Item 1</div>
   <div class = "item">Item 2</div>
   <div class = "item">Item 3</div>

   <div class = "item item-divider">Item Divider 2</div>
   <div class = "item">Item 4</div>
   <div class = "item">Item 5</div>
   <div class = "item">Item 6</div>
</div>

```

上面的代码将产生以下屏幕 -

![离子物品分隔器](img/4b7932b8749fee5694f0d6275c31b595.png)

## 添加图标

我们已经向您展示了如何向按钮添加图标。将图标添加到列表项时，您需要选择要将它们放置在哪一侧。为此有**item-icon-left**和**item-icon-right类。**如果您想在两侧都有图标，您也可以将这两个类组合起来。最后，还有**item-note**类，用于向项目添加文本注释。

```
<div class = "list">
   <div class = "item item-icon-left">
      <i class = "icon ion-home"></i>
      Left side Icon
   </div>

   <div class = "item item-icon-right">
      <i class = "icon ion-star"></i>
      Right side Icon
   </div>

   <div class = "item item-icon-left item-icon-right">
      <i class = "icon ion-home"></i>
      <i class = "icon ion-star"></i>
      Both sides Icons
   </div>

   <div class = "item item-icon-left">
      <i class = "icon ion-home"></i>
      <span class = "text-note">Text note</span>
   </div>
</div>

```

上面的代码将产生以下屏幕 -

![离子项目图标](img/04c51999b3dd2add82245bc41bb739da.png)

## 添加头像和缩略图

头像和缩略图是相似的。主要区别在于头像比缩略图小。这些缩略图覆盖了列表项的大部分整个高度，而头像是中等大小的圆形图像。使用的类是**item-avatar**和**item-thumbnail**。您还可以选择要放置头像和缩略图的一侧，如下面的缩略图代码示例所示。

```
<div class = "list">
   <div class = "item item-avatar">
      <img src = "my-image.png">
      <h3>Avatar</h3>
   </div>

   <div class = "item item-thumbnail-left">
      <img src = "my-image.png">
      <h3>Thumbnail</h3>
   </div>
</div>

```

上面的代码将产生以下屏幕 -

![离子头像缩略图](img/39ea2634016ea97f9a648f412f3cdbbd.png)****