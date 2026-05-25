# 离子 - 切换

* * *

有时，用户可以有两种选择。处理这种情况最有效的方法是通过切换表单。Ionic 为我们提供了动画且易于实现的切换元素的类。

## 使用切换

切换可以使用两个 Ionic 类来实现。首先，出于与上一章中解释的相同原因，我们需要创建一个**标签**，并为其分配一个**切换类。**

我们的标签里面将会被创建。您会注意到以下示例中使用了另外两个离子类。**当点击**切换时，轨道类将为我们的复选框添加背景样式和颜色动画。手柄**类**用于向其添加圆形按钮。

以下示例显示了两种切换形式。第一个已检查，第二个未检查。

```
<label class = "toggle">
   <input type = "checkbox" />
   <div class = "track">
      <div class = "handle"></div>
   </div>
</label>

<br>

<label class = "toggle">
   <input type = "checkbox" />
   <div class = "track">
      <div class = "handle"></div>
   </div>
</label>

```

上面的代码将产生以下屏幕 -

![离子切换](img/96a9e58874a43c2c109c23729dceda8f.png)

## 多重切换

大多数时候，当你想在 Ionic 中添加多个同类元素时，最好的方法是使用列表项。用于多个切换的类是**item-toggle**。下一个示例显示如何创建切换列表。检查第一个和第二个。

```
<ul class = "list">
   <li class = "item item-toggle">
      Toggle 1
      <label class = "toggle">
         <input type = "checkbox" />
         <div class = "track">
            <div class = "handle"></div>
         </div>
      </label>
   </li>

   <li class = "item item-toggle">
      Toggle 2
      <label class = "toggle">
         <input type = "checkbox" />
         <div class = "track">
            <div class = "handle"></div>
         </div>
      </label>
   </li>

   <li class = "item item-toggle">
      Toggle 3
      <label class = "toggle">
         <input type = "checkbox" />
         <div class = "track">
            <div class = "handle"></div>
         </div>
      </label>
   </li>

   <li class = "item item-toggle">
      Toggle 4
      <label class = "toggle">
         <input type = "checkbox" />
         <div class = "track">
            <div class = "handle"></div>
         </div>
      </label>
   </li>
</ul>

```

上面的代码将产生以下屏幕 -

![离子切换列表](img/8ae4b313c05cb30bd0fbdc96d7a27ad8.png)

## 造型切换

所有 Ionic 颜色类都可以应用于切换元素。前缀将是**切换**。我们将把它应用到**标签**元素。以下示例显示了应用的所有颜色。

```
<ul class = "list">
   <li class = "item item-toggle">
      Toggle Light
      <label class = "toggle  toggle-light">
         <input type = "checkbox" />
         <div class = "track">
            <div class = "handle"></div>
         </div>
      </label>
   </li>

   <li class = "item item-toggle">
      Toggle Stable
      <label class = "toggle toggle-stable">
         <input type = "checkbox" />
         <div class = "track">
            <div class = "handle"></div>
         </div>
      </label>
   </li>

   <li class = "item item-toggle">
      Toggle Positive
      <label class = "toggle toggle-positive">
         <input type = "checkbox" />
         <div class = "track">
            <div class = "handle"></div>
         </div>
      </label>
   </li>

   <li class = "item item-toggle">
      Toggle Calm
      <label class = "toggle toggle-calm">
         <input type = "checkbox" />
         <div class = "track">
            <div class = "handle"></div>
         </div>
      </label>
   </li>

   <li class = "item item-toggle">
      Toggle Balanced
      <label class = "toggle toggle-balanced">
         <input type = "checkbox" />
         <div class = "track">
            <div class = "handle"></div>
         </div>
      </label>
   </li>

   <li class = "item item-toggle">
      Toggle Energized
      <label class = "toggle toggle-energized">
         <input type = "checkbox" />
         <div class = "track">
            <div class = "handle"></div>
         </div>
      </label>
   </li>

   <li class = "item item-toggle">
      Toggle Assertive
      <label class = "toggle toggle-assertive">
         <input type = "checkbox" />
         <div class = "track">
            <div class = "handle"></div>
         </div>
      </label>
   </li>

   <li class = "item item-toggle">
      Toggle Royal
      <label class = "toggle  toggle-royal">
         <input type = "checkbox" />
         <div class = "track">
            <div class = "handle"></div>
         </div>
      </label>
   </li>

   <li class = "item item-toggle">
      Toggle Dark
      <label class = "toggle toggle-dark">
         <input type = "checkbox" />
         <div class = "track">
            <div class = "handle"></div>
         </div>
      </label>
   </li>
</ul>

```

上面的代码将产生以下屏幕 -

![离子切换颜色](img/a2728586e07a4505694c21a97dd50470.png)