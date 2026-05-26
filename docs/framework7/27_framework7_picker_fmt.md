# Framework7 - 选择器

## 描述

Picker 看起来像 iOS 原生选择器，它是一个功能强大的组件，允许您从列表中选择任何值，也可用于创建自定义覆盖选择器。您可以使用 Picker 作为内联组件或叠加层。覆盖选择器将自动转换为平板电脑 (iPad) 上的 Popover。

使用以下应用程序的方法，您可以创建并初始化 JavaScript 方法 -

```
myApp.picker(parameters)
```

其中`parameters`为必填对象，用于初始化选取器实例，是必填方法。

## 选取器参数

下表指定了选择器中的可用参数 -

| 序列号 | 参数及说明 | 类型 | 默认 |
| :--- | :--- | :--- | :--- |
| 1 | `container`带有 CSS 选择器或 HTMLElement 的字符串，用于为内联选择器生成选择器 HTML。 | 字符串或 HTMLElement | - |
| 2 | `input`使用 CSS 选择器或 HTMLElement 与字符串一起放置的相关输入元素。 | 字符串或 HTMLElement | - |
| 3 | `scrollToInput`每当选择器打开时，它用于滚动输入的视口（页面内容）。 | 布尔值 | 真的 |
| 4 | `inputReadOnly`用于设置指定输入的“只读”属性。 | 布尔值 | 真的 |
| 5 | `convertToPopover`它用于将选择器模式转换为 iPad 等大屏幕上的 Popover。 | 布尔值 | 真的 |
| 6 | `onlyInPopover`您可以通过启用 Popover 中的选择器来打开它。 | 布尔值 | 真的 |
| 7 | `cssClass`对于选择器模态，您可以使用额外的 CSS 类名。 | 细绳 | - |
| 8 | `closeByOutsideClick`您可以通过启用该方法在选择器或输入元素外部单击来关闭选择器。 | 布尔值 | 错误的 |
| 9 | `toolbar`它用于启用选择器模式工具栏。 | 布尔值 | 真的 |
| 10 | `toolbarCloseText`用于完成/关闭工具栏按钮。 | 细绳 | '完毕' |
| 11 | `toolbarTemplate`它是工具栏 HTML 模板，默认情况下它是具有以下模板的 HTML 字符串 - <br>```<div class="toolbar">```<br>```  <div class="toolbar-inner">```<br>```    <div class="left"></div>```<br>```    <div class="right">```<br>```      <a href="#" class="link close-picker">```<br>```         {{closeText}}```<br>```      </a>```<br>```    </div>```<br>```  </div>```<br>```</div>``` | 细绳 | - |

## 具体选取器参数

下表列出了可用的特定选择器参数 -

| 序列号 | 参数及说明 | 类型 | 默认 |
| :--- | :--- | :--- | :--- |
| 1 | `rotateEffect`它在选择器中启用 3D 旋转效果。 | 布尔值 | 错误的 |
| 2 | `momentumRatio`当您在快速触摸和移动后释放选取器时，它会产生更多动量。 | 数字 | 7 |
| 3 | `updateValuesOnMomentum`用于在动量期间更新选择器和输入值。 | 布尔值 | 错误的 |
| 4 | `updateValuesOnTouchmove`用于在触摸移动期间更新选择器和输入值。 | 布尔值 | 真的 |
| 5 | `value`数组有其初始值，并且每个数组项代表相关列的值。 | 大批 | - |
| 6 | `formatValue`该函数用于格式化输入值，它应该返回新的/格式化的字符串值。`values`和`displayValues`是相关列的数组。 | 函数（p, values, displayValues） | - |
| 7 | `cols`每个数组项代表一个具有列参数的对象。 | 大批 | - |

## 选择器参数回调

下表显示了选择器中可用的回调函数列表 -

| 序列号 | 回调和描述 | 类型 | 默认 |
| :--- | :--- | :--- | :--- |
| 1 | `onChange`每当选择器值发生变化时就会执行回调函数，并且`values`和`displayValues`都是相关列的数组。 | 函数（p, values, displayValues） | - |
| 2 | `onOpen`每当选择器打开时都会执行回调函数。 | 函数（p） | - |
| 3 | `onClose`每当选择器关闭时都会执行回调函数。 | 函数（p） | - |

## 色谱柱参数

在配置Picker时，我们需要传递`cols`参数。它是一个表示为数组的数组，其中每个项目都是带有列参数的对象 -

| 序列号 | 参数及说明 | 类型 | 默认 |
| :--- | :--- | :--- | :--- |
| 1 | `values`您可以使用数组指定字符串列值。 | 大批 | - |
| 2 | `displayValues`它具有包含字符串列值的数组，并且当未指定时，它将显示`values`参数中的值。 | 大批 | - |
| 3 | `cssClass`用于在列 HTML 容器上设置的`CSS`类名称。 | 细绳 | - |
| 4 | `textAlign`它用于设置列值的文本对齐方式，可以是`"left"`、`"center"`或`"right"`。 | 细绳 | - |
| 5 | `width`默认情况下，宽度是自动计算的。如果您需要修复选择器中的列宽，其依赖列应以`px`为单位。 | 数字 | - |
| 6 | `divider`它用于应该是视觉分隔符的列，它没有任何值。 | 布尔值 | 错误的 |
| 7 | `content`它用于指定分隔列（`divider:true`）和列的内容。 | 细绳 | - |

## 列回调参数

| 序列号 | 回调和描述 | 类型 | 默认 |
| :--- | :--- | :--- | :--- |
| 1 | `onChange`每当列值发生变化时，回调函数就会执行。`value`和`displayValue`表示当前列值和`displayValue`。 | 函数（p, value, displayValue） | - |

## 选择器属性

Picker 变量有许多属性，如下表所示 -

| 序列号 | 属性及说明 |
| :--- | :--- |
| 1 | `myPicker.params`您可以使用对象初始化传递的参数。 |
| 2 | `myPicker.value`每列的选定值由项目数组表示。 |
| 3 | `myPicker.displayValue`每列的选定显示值由项目数组表示。 |
| 4 | `myPicker.opened`当选择器打开时，它设置为`true`值。 |
| 5 | `myPicker.inline`当选择器内联时，它设置为`true`值。 |
| 6 | `myPicker.cols`选择器列有其自己的方法和属性。 |
| 7 | `myPicker.container`Dom7 实例用于 HTML 容器。 |

## 选取器方法

选择器变量有一些有用的方法，如下表所示 -

| 序列号 | 方法与说明 |
| :--- | :--- |
| 1 | `myPicker.setValue(values, duration)`用于设置新的选择器值。这些值位于数组中，其中每个项目代表每列的`value`。`duration` - 转换持续时间（以毫秒为单位）。 |
| 2 | `myPicker.open()`用于打开选取器。 |
| 3 | `myPicker.close()`用于关闭选取器。 |
| 4 | `myPicker.destroy()`用于销毁 Picker 实例并删除所有事件。 |

## 列属性

`myPicker.cols`数组中的每一列也有其自己有用的属性，如下表所示 -

```
//Get first column
var col = myPicker.cols[0];
```

| 序列号 | 属性及说明 |
| :--- | :--- |
| 1 | `col.container`您可以使用列 HTML 容器创建一个实例。 |
| 2 | `col.items`您可以使用列项 HTML 元素创建实例。 |
| 3 | `col.value`用于选择当前列值。 |
| 4 | `col.displayValue`用于选择当前显示的列值。 |
| 5 | `col.activeIndex`给出当前索引号，即选定/活动项目。 |

## 柱法

下表给出了有用的列方法 -

| 序列号 | 方法与说明 |
| :--- | :--- |
| 1 | `col.setValue(value, duration)`用于为当前列设置新值。该`value`必须是新值，`duration`是以毫秒为单位的转换持续时间。 |
| 2 | `col.replaceValues(values, displayValues)`用于将列值和 displayValues 替换为新值。 |

每当您将 Picker 初始化为内联 Picker 时，它都用于从其 HTML 容器访问 Picker 的实例。

```
var myPicker = $$('.picker-inline')[0].f7Picker;
```

下表指定了不同类型的选择器 -

| 序列号 | 选项卡类型和描述 |
| :--- | :--- |
| 1 | [单值选择器](/framework7/picker_with_single_value.htm)它是一个功能强大的组件，允许您从列表中选择任何值。 |
| 2 | [两个值和 3D 旋转效果](/framework7/two_values_3D_effect.htm)在选择器中，您可以使用 3D 旋转效果。 |
| 3 | [相关值](/framework7/dependent_values.htm)对于指定元素，值相互依赖。 |
| 4 | [自定义工具栏](/framework7/custom_toolbar.htm)您可以在单个页面上使用一个或多个选择器进行自定义。 |
| 5 | [内联选择器/日期时间](/framework7/inline_pickerDate_time.htm)您可以在内联选择器中选择值的数量。例如日期有`date`、`month`、`year`，时间有`hours`、`minutes`、`seconds`。 |