# 基础 - 媒体查询

媒体查询是 CSS3 模块，包含宽度、高度、颜色等媒体功能，并根据指定的屏幕分辨率显示内容。

基金会使用以下媒体查询来创建细分范围 -

*   **小** - 用于任何屏幕。
*   **Medium** - 用于 640 像素及更宽的屏幕。
*   **Large** - 用于 1024 像素及更宽的屏幕。

您可以使用断点类更改屏幕大小。例如，您可以对小尺寸屏幕使用``.small-6``类，对中型屏幕使用``.medium-4``类，如以下代码片段所示 -

```html
<div class = "row">
   <div class = "small-6 medium-4 columns"></div>
   <div class = "small-6 medium-8 columns"></div>
</div>
```

## 更改断点

如果您的应用程序使用 SASS 版本的 Foundation，则可以更改断点。您可以将断点名称放置在设置文件中的``$breakpoints``变量下，如下所示 -

```scss
$breakpoints: (
   small: 0px,
   medium: 640px,
   large: 1024px,
   xlarge: 1200px,
   xxlarge: 1440px,
);
```

您可以通过修改``$breakpoint-classes``变量来更改设置文件中的断点类。如果您想在 CSS 中使用``.large``类，请将其添加到列表末尾，如下所示 -

```scss
$breakpoints-classes: (small medium large);
```

假设您想在 CSS 中使用``.xlarge``类，然后将该类添加到列表末尾，如下所示 -

```scss
$breakpoints-classes: (small medium large xlarge);
```

## 萨斯

### 断点混合

*   您可以使用``Breakpoint()`` mixin 和``@include``来编写媒体查询。
*   使用``down``或``only``关键字以及断点值来更改媒体查询的Behave，如以下代码格式所示 -

```scss
.class_name {
   // code for medium screens and smaller
   @include breakpoint(medium down) { }

   // code for medium screens only
   @include breakpoint(medium only) { }
}
```

您可以使用``纵向``、``横向``和``视网膜``三种媒体查询来实现设备方向或像素密度，并且它们不是基于宽度的媒体查询。

### 断点功能

*   您可以通过使用内部函数来使用``Breakpoint()`` mixin的功能。
*   ``Breakpoint()``功能可直接用于编写自己的媒体查询 -

```scss
@media screen and #{breakpoint(medium)} {
   // code for medium screens and up styles
}
```

## JavaScript

### 使用媒体查询

*   Foundation JavaScript 提供``MediaQuery.current``函数来访问``Foundation.MediaQuery``对象上的当前断点名称，如下所示 -

```javascript
Foundation.MediaQuery.current
```

*   ``MediaQuery.current``函数显示``small``、``medium``、``large``作为当前断点名称。
*   您可以使用``MediaQuery.get``函数获取断点的媒体查询，如下所示 -

```javascript
Foundation.MediaQuery.get('small')
```

## Sass 参考

### 变量

下表列出了 SASS 变量，可用于自定义组件的默认样式 -

| 编号 | 名称和描述 | 类型 | 默认值 |
| :--- | :--- | :--- | :--- |
| 1 | ``$breakpoints`` 它是一个断点名称，可用于通过使用``Breakpoint()`` mixin 来编写媒体查询。 | 地图 | small: 0px medium: 640px large: 1024px xlarge: 1200px xxlarge: 1440px |
| 2 | ``$breakpoint-classes`` 您可以通过修改``$breakpoint-classes``变量来更改 CSS 类输出。 | 列表 | small medium large |

### 混入

Mixins 创建一组样式来为 Foundation 组件构建 CSS 类结构。

**断点**

它使用``breakpoint()`` mixin来创建媒体查询并包括以下活动 -

*   如果传递了字符串，则 mixin 会在``$breakpoints``映射中搜索该字符串并创建媒体查询。
*   如果您使用像素值，请使用``$rem-base``将其转换为 em 值。
*   如果传递了 rem 值，则它将其单位更改为 em。
*   如果您使用 em 值，则可以按原样使用。

下表指定了断点使用的参数 -

| 编号 | 名称和描述 | 类型 | 默认值 |
| :--- | :--- | :--- | :--- |
| 1 | ``$value`` 它通过使用断点名称、px、rem 或 em 值来处理这些值。 | 关键字或数字 | 没有任何 |

### 功能

**断点**

它使用``Breakpoint()`` mixin 创建具有匹配输入值的媒体查询。

下表指定了断点可能使用的输入值 -

| 编号 | 名称和描述 | 类型 | 默认值 |
| :--- | :--- | :--- | :--- |
| 1 | ``$val`` 它通过使用断点名称、px、rem 或 em 值来处理这些值。 | 关键字或数字 | small |

## JavaScript 参考

### 功能

有两种类型的函数 -

*   **.atLeast** - 它检查屏幕。至少作为断点它必须很宽。
*   **.get** - 用于获取断点的媒体查询。

下表指定了上述函数使用的参数 -

| 编号 | 名称和描述 | 类型 |
| :--- | :--- | :--- |
| 1 | ``size`` 它分别检查并获取指定函数的断点名称。 | 字符串 |