# jQueryUI - 日期选择器

jQueryUI 中的日期选择器允许用户轻松直观地输入日期。您可以自定义日期格式和语言，限制可选择的日期范围并轻松添加按钮和其他导航选项。

jQueryUI 提供了`datepicker()`方法，该方法创建日期选择器并通过添加新的 CSS 类来更改页面上 HTML 元素的外观。将包装集中的 `<input>`、`<div>` 和 `<span>` 元素转换为日期选择器控件。

> 默认情况下，对于 `<input>` 元素，当关联的文本字段获得焦点时，日期选择器日历会在一个小的覆盖层中打开。对于内联日历，只需将日期选择器附加到 `<div>` 或 `<span>` 元素即可。

## 句法

`datepicker()`方法可以以两种形式使用 -

*   `$(selector, context).datepicker(options)`方法
*   `$(selector, context).datepicker("action", [params])`方法

## $(selector, context).datepicker(options) 方法

`datepicker(options)`方法声明 `<input>` 元素（或 `<div>` 或 `<span>`，具体取决于您选择显示日历的方式）应作为日期选择器进行管理。`options`参数是一个指定日期选择器元素的 Behave 和外观的对象。

### 句法

```
$(selector, context).datepicker(options);
```

您可以使用 Javascript 对象一次提供一个或多个选项。如果要提供多个选项，那么您将使用逗号分隔它们，如下所示 -

```
$(selector, context).datepicker({option1: value1, option2: value2..... });
```

下表列出了可以与此方法一起使用的不同选项 -

| 序号 | 选项和说明 |
| :--- | :--- |
| 1 | **选项 - altField**<br><br>此选项为字段指定一个 jQuery 选择器，该字段也会随任何日期选择而更新。`altFormat`选项可用于设置该值的格式。这对于将日期值设置到要提交到服务器的隐藏输入元素中非常有用，同时向用户显示更用户友好的格式。默认情况下它的值为`""`。<br><br>**句法**<br>```$(".selector").datepicker({ altField: "#actualDate" });``` |
| 2 | **选项 - altFormat**<br><br>当指定`altField`选项时使用此选项。它提供要写入替代元素的值的格式。默认情况下它的值为`""`。<br><br>**句法**<br>```$(".selector").datepicker({ altFormat: "yy-mm-dd" });``` |
| 3 | **选项 - appendText**<br><br>此选项是放置在 `<input>` 元素之后的字符串值，旨在向用户显示说明。默认情况下它的值为`""`。<br><br>**句法**<br>```$(".selector").datepicker({ appendText: "(yyyy-mm-dd)" });``` |
| 4 | **选项 - autoSize**<br><br>当设置为`true`时，此选项会调整 `<input>` 元素的大小，以适应使用 `dateFormat` 选项设置的日期选择器的日期格式。默认情况下它的值为`false`。<br><br>**句法**<br>```$(".selector").datepicker({ autoSize: true });``` |
| 5 | **选项 - beforeShow**<br><br>此选项是一个回调函数，在显示日期选择器之前调用，并将 `<input>` 元素和日期选择器实例作为参数传递。此函数可以返回用于修改日期选择器的选项哈希。默认情况下它的值为`""`。 |
| 6 | **选项 - beforeShowDay**<br><br>此选项是一个回调函数，它采用日期作为参数，在日期选择器中的每一天显示之前调用该函数，并将日期作为唯一参数传递。这可用于覆盖日期元素的一些默认 Behave。该函数必须返回一个三元素数组。<br><br>*   `[0]`—`true` 使日期可选，`false` 则不可选。<br>*   `[1]`—一个由空格分隔的 CSS 类名字符串，或一个空字符串表示不应用任何类。<br>*   `[2]`—一个可选的字符串，用于为日期元素应用工具提示。<br><br>默认情况下其值为`null`。 |
| 7 | **选项 - buttonImage**<br><br>此选项指定要在通过将`showOn`选项设置为`button`或`both`而启用的按钮上显示的图像的路径。如果还提供了`buttonText`，则按钮文本将成为按钮的`alt`属性。默认情况下它的值为`""`。<br><br>**句法**<br>```$(".selector").datepicker({ buttonImage: "/images/datepicker.gif" });``` |
| 8 | **选项 - buttonImageOnly**<br><br>如果此选项设置为`true`，则指定 `buttonImage` 指定的图像将独立显示（不在按钮上）。`showOn` 选项仍必须设置为`button`或`both`才能显示图像。默认情况下它的值为`false`。<br><br>**句法**<br>```$(".selector").datepicker({ buttonImageOnly: true });``` |
| 9 | **选项 - buttonText**<br><br>此选项指定通过将`showOn`选项设置为`button`或`both`来启用的按钮的标题。默认情况下，其值为`"..."`。<br><br>**句法**<br>```$(".selector").datepicker({ buttonText: "Choose" });``` |

## Option - calculateWeek

此选项是一个自定义函数，用于计算并返回作为单独参数传递的日期的周数。默认实现是由`$.datepicker.iso8601Week()`实用函数提供的。

This option is a custom function to calculate and return the week number for a date passed as the lone parameter. The default implementation is that provided by the `$.datepicker.iso8601Week()` utility function.

**Syntax**

```
$(".selector").datepicker(
   { calculateWeek: myWeekCalc }
);
```

## Option - changeMonth

如果此选项设置为`true`，则会显示月份下拉列表，允许用户直接更改月份，而无需使用箭头按钮逐步浏览。默认情况下它的值为`false`。

This option if set to `true`, a month dropdown is displayed, allowing the user to directly change the month without using the arrow buttons to step through them. By default its value is `false`.

**Syntax**

```
$(".selector").datepicker(
   { changeMonth: true }
);
```

## Option - changeYear

如果此选项设置为`true`，则会显示年份下拉列表，允许用户直接更改年份，而无需使用箭头按钮逐步浏览。选项`yearRange`可用于控制可供选择的年份。默认情况下它的值为`false`。

This option if set to `true`, a year dropdown is displayed, allowing the user to directly change the year without using the arrow buttons to step through them. Option `yearRange` can be used to control which years are made available for selection. By default its value is `false`.

**Syntax**

```
$(".selector").datepicker(
   { changeYear: true }
);
```

## Option - closeText

此选项指定用于替换关闭按钮的默认标题“完成”的文本。当通过`showButtonPanel`选项显示按钮面板时使用它。默认情况下，其值为`"完成"`。

This option specifies the text to replace the default caption of Done for the close button. It is used when the button panel is displayed via the `showButtonPanel` option. By default its value is `"Done"`.

**Syntax**

```
$(".selector").datepicker(
   { closeText: "Close" }
);
```

## Option - constrainInput

如果此选项设置为`true`（默认值），则`<input>`元素中的文本输入将限制为当前`dateformat`选项允许的字符。默认情况下它的值为`true`。

This option if set `true` (the default), text entry into the `<input>` element is constrained to characters allowed by the current `dateformat` option. By default its value is `true`.

**Syntax**

```
$(".selector").datepicker(
   { constrainInput: false }
);
```

## Option - currentText

此选项指定用于替换当前按钮今天默认标题的文本。如果通过`showButtonPanel`选项显示按钮面板，则使用此选项。默认情况下，其值为`Today`。

This option specifies the text to replace the default caption of Today for the current button. This is used if the button panel is displayed via the `showButtonPanel` option. By default its value is `Today`.

**Syntax**

```
$(".selector").datepicker(
   { currentText: "Now" }
);
```

## Option - dateFormat

该选项指定要使用的日期格式。默认情况下，其值为`mm/dd/yy`。

This option specifies the date format to be used. By default its value is `mm/dd/yy`.

**Syntax**

```
$(".selector").datepicker(
   { dateFormat: "yy-mm-dd" }
);
```

## Option - dayNames

此选项是一个 7 元素数组，提供全天名称，第 0 个元素代表星期日。可用于本地化控制。默认情况下，其值为`[ "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday" ]`。

This option is a 7-element array providing the full day names with the 0th element representing Sunday. Can be used to localize the control. By default its value is `[ "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday" ]`.

**Syntax**

```
$(".selector").datepicker(
   { dayNames: [ "Sonntag", "Montag", "Dienstag", "Mittwoch", "Donnerstag", "Freitag", "Samstag" ] }
);
```

## Option - dayNamesMin

此选项是一个 7 元素数组，提供最小日期名称，第 0 个元素代表星期日，用作列标题。可用于本地化控制。默认情况下，其值为`[ "Su", "Mo", "Tu", "We", "Th", "Fr", "Sa" ]`。

This option is a 7-element array providing the minimal day names with the 0th element representing Sunday, used as column headers. Can be used to localize the control. By default its value is `[ "Su", "Mo", "Tu", "We", "Th", "Fr", "Sa" ]`.

**Syntax**

```
$(".selector").datepicker(
   { dayNamesMin: [ "So", "Mo", "Di", "Mi", "Do", "Fr", "Sa" ] }
);
```

## 19. dayNamesShort

此选项指定一个 7 元素数组，提供短日名称，其中第 0 个元素代表星期日。可用于本地化控制。默认情况下，其值为 `[ "Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat" ]`。

This option specifies a 7-element array providing the short day names with the 0th element representing Sunday. Can be used to localize the control. By default its value is `[ "Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat" ]`.

**Syntax**

```javascript
$(".selector").datepicker(
   { dayNamesShort: [ "Son", "Mon", "Die", "Mit", "Don", "Fre", "Sam" ] }
);
```

## 20. defaultDate

如果 `<input>` 元素没有值，此选项设置控件的初始日期，覆盖今天的默认值。这可以是 `Date` 实例、从今天算起的天数或指定绝对或相对日期的字符串。默认情况下它的值为 `null`。

This option sets the initial date for the control, overriding the default value of today, if the `<input>` element has no value. This can be a `Date` instance, the number of days from today, or a string specifying an absolute or relative date. By default its value is `null`.

**Syntax**

```javascript
$(".selector").datepicker(
   { defaultDate: +7 }
);
```

## 21. duration

此选项指定日期选择器出现的动画速度。可以是 `slow`、`normal` 或 `fast` 之一，也可以是动画跨越的毫秒数。默认情况下其值为 `normal`。

This option specifies the speed of the animation that makes the datepicker appear. Can be one of `slow`, `normal`, or `fast`, or the number of milliseconds for the animation to span. By default its value is `normal`.

**Syntax**

```javascript
$(".selector").datepicker(
   { duration: "slow" }
);
```

## 22. firstDay

此选项指定哪一天被视为一周的第一天，并将显示为最左边的列。默认情况下其值为 `0`。

This option specifies which day is considered the first day of the week, and will be displayed as the left-most column. By default its value is `0`.

**Syntax**

```javascript
$(".selector").datepicker(
   { firstDay: 1 }
);
```

## 23. gotoCurrent

当此选项设置为 `true` 时，当天链接将设置为所选日期，覆盖今天的默认值。默认情况下它的值为 `false`。

This option when set to `true`, the current day link is set to the selected date, overriding the default of today. By default its value is `false`.

**Syntax**

```javascript
$(".selector").datepicker(
   { gotoCurrent: true }
);
```

## 24. hideIfNoPrevNext

如果此选项设置为 `true`，则当下一个和上一个链接不适用时会隐藏它们（而不是仅仅禁用它们），具体取决于 `minDate` 和 `maxDate` 选项的设置。默认情况下它的值为 `false`。

This option if set to `true`, hides the next and previous links (as opposed to merely disabling them) when they aren’t applicable, as determined by the settings of the `minDate` and `maxDate` options. By default its value is `false`.

**Syntax**

```javascript
$(".selector").datepicker(
   { hideIfNoPrevNext: true }
);
```

## 25. isRTL

当此选项设置为 `true` 时，将本地化指定为从右到左的语言。默认情况下它的值为 `false`。

This option when set to `true`, specifies the localizations as a right-to-left language. By default its value is `false`.

**Syntax**

```javascript
$(".selector").datepicker(
   { isRTL: true }
);
```

## 26. maxDate

此选项设置控件的最大可选日期。这可以是 `Date` 实例、从今天算起的天数或指定绝对或相对日期的字符串。默认情况下它的值为 `null`。

This option sets the maximum selectable date for the control. This can be a `Date` instance, the number of days from today, or a string specifying an absolute or relative date. By default its value is `null`.

**Syntax**

```javascript
$(".selector").datepicker(
   { maxDate: "+1m +1w" }
);
```

## 27. minDate

此选项设置控件的最小可选日期。这可以是 `Date` 实例、从今天算起的天数或指定绝对或相对日期的字符串。默认情况下它的值为 `null`。

This option sets the minimum selectable date for the control. This can be a `Date` instance, the number of days from today, or a string specifying an absolute or relative date. By default its value is `null`.

**Syntax**

```javascript
$(".selector").datepicker(
   { minDate: new Date(2007, 1 - 1, 1) }
);
```

## 28. monthNames

此选项是一个 12 元素数组，提供完整的月份名称，其中第 0 个元素代表一月。可用于本地化控制。默认情况下，其值为 `[ "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December" ]`。

This option is a 12-element array providing the full month names, with the 0th element representing January. Can be used to localize the control. By default its value is `[ "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December" ]`.

## monthNames

此选项是一个 12 元素数组，提供完整的月份名称，其中第 0 个元素代表一月。可用于本地化控件。默认情况下，其值为 **[ "January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December" ]**。

### 语法

```javascript
$(".selector").datepicker(
   { monthNames: [ "janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre" ]  }
);
```

## monthNamesShort

此选项指定一个 12 元素数组，提供短月份名称，其中第 0 个元素代表一月。可用于本地化控件。默认情况下，其值为 **[ "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec" ]**。

### 语法

```javascript
$(".selector").datepicker(
   { monthNamesShort: [ "jan", "fév", "mar", "avr", "mai", "Jui", "Jul", "aoû", "sep", "Oot", "nov", "déc" ] }
);
```

## navigationAsDateFormat

如果此选项设置为 `true`，则 `nextText`、`prevText` 和 `currentText` 的导航链接将在显示之前通过 `$.datepicker.formatDate()` 函数传递。这允许为那些被相关值替换的选项提供日期格式。默认情况下它的值为 `false`。

### 语法

```javascript
$(".selector").datepicker(
   { navigationAsDateFormat: true }
);
```

## nextText

此选项指定用于替换下个月导航链接的“下一个”默认标题的文本。ThemeRoller 将此文本替换为图标。默认情况下，其值为 `Next`。

### 语法

```javascript
$(".selector").datepicker(
   {  nextText: "Later" }
);
```

## numberOfMonths

此选项指定日期选择器中显示的月数。默认情况下其值为 `1`。支持多种类型：

*   **Number** - 在单行中显示的月数。
*   **Array** - 定义要显示的行数和列数的数组。

### 语法

```javascript
$(".selector").datepicker(
   { numberOfMonths: [ 2, 3 ] }
);
```

## onChangeMonthYear

此选项是当日期选择器移动到新的月份或年份时调用的回调，其中选定的年、月（从 1 开始）和日期选择器实例作为参数传递，并且函数上下文设置为输入字段元素。默认情况下它的值为 `null`。

## onClose

此选项是每当日期选择器关闭时调用的回调，将选定的日期作为文本传递（如果没有选择，则为空字符串），以及日期选择器实例，并将函数上下文设置为输入字段元素。默认情况下它的值为 `null`。

## onSelect

此选项是每当选择日期时调用的回调，将所选日期作为文本传递（如果没有选择则为空字符串）和日期选择器实例，并且函数上下文设置为输入字段元素。默认情况下它的值为 `null`。

## prevText

此选项指定用于替换上个月导航链接的 `Prev` 默认标题的文本。（请注意，ThemeRoller 将此文本替换为图标）。默认情况下，其值为 `Prev`。

## Option - prevText

此选项指定用于替换上个月导航链接默认标题“Prev”的文本。（注意，ThemeRoller 会将此文本替换为图标）。默认情况下，其值为 `Prev`。

```javascript
$(".selector").datepicker(
   { prevText: "Earlier" }
);
```

## Option - selectOtherMonths

如果此选项设置为 `true`，则可以选择显示的月份之前或之后显示的天数。除非 `showOtherMonths` 选项为 `true`，否则不会显示此类日期。默认情况下，其值为 `false`。

```javascript
$(".selector").datepicker(
   { selectOtherMonths: true }
);
```

## Option - shortYearCutoff

如果此选项是数字，则指定 0 到 99 年之间的值，在此之前的任何 2 位年份值都将被视为属于上一个世纪。如果此选项是字符串，则该值将进行数字转换并添加到当前年份。默认值为 `+10`，表示从当前年份起 10 年。

```javascript
$(".selector").datepicker(
   { shortYearCutoff: 50 }
);
```

## Option - showAnim

此选项指定用于显示和隐藏日期选择器的动画的名称。如果指定，则必须是 `show`（默认）、`fadeIn`、`slideDown` 或任何 jQuery UI 显示/隐藏动画之一。默认情况下，其值为 `show`。

```javascript
$(".selector").datepicker(
   { showAnim: "fold" }
);
```

## Option - showButtonPanel

如果将此选项设置为 `true`，则会在日期选择器底部显示一个按钮面板，其中包含当前按钮和关闭按钮。这些按钮的标题可以通过 `currentText` 和 `closeText` 选项提供。默认情况下，其值为 `false`。

```javascript
$(".selector").datepicker(
   { showButtonPanel: true }
);
```

## Option - showCurrentAtPos

此选项指定从左上角开始的从 0 开始的索引，包含当前日期的月份应放置在多月显示中的位置。默认情况下，其值为 `0`。

```javascript
$(".selector").datepicker(
   { showCurrentAtPos: 3 }
);
```

## Option - showMonthAfterYear

此选项指定如果设置为 `true`，则月份和年份在日期选择器标题中的位置会颠倒。默认情况下，其值为 `false`。

```javascript
$(".selector").datepicker(
   { showMonthAfterYear: true }
);
```

## Option - showOn

此选项指定日期选择器应何时出现。可能的值为 `focus`、`button` 或 `both`。默认情况下，其值为 `focus`。

- `focus`（默认）导致日期选择器在 `<input>` 元素获得焦点时显示。
- `button` 导致在 `<input>` 元素之后（但在任何附加文本之前）创建一个按钮，单击该按钮会触发日期选择器。
- `both` 导致创建触发按钮，并且焦点事件也会触发日期选择器。

```javascript
$(".selector").datepicker(
   { showOn: "both" }
);
```

## Option - showOptions

当为 `showAnim` 选项指定 jQuery UI 动画时，此选项提供要传递给动画的哈希值。默认情况下，其值为 `{}`。

```javascript
$(".selector").datepicker(
   { showOptions: { direction: "up" } }
);
```

## Option - showOtherMonths

如果此选项设置为 `true`，则显示当月第一天和最后一天之前或之后的日期。除非 `selectOtherMonths` 选项也设置为 `true`，否则这些日期不可选。默认情况下，其值为 `false`。

```javascript
$(".selector").datepicker(
   { showOtherMonths: true }
);
```

## Option - showWeek

如果此选项设置为 `true`，周数将显示在月份显示左侧的列中。`calculateWeek` 选项可用于更改确定该值的方式。默认情况下，其值为 `false`。

```javascript
$(".selector").datepicker(
   { showWeek: true }
);
```

## Option - stepMonths

此选项指定单击月份导航控件之一时要移动的月份数。默认情况下，其值为 `1`。

```javascript
$(".selector").datepicker(
   { stepMonths: 3 }
);
```

## Option - weekHeader

此选项指定要在周数列中显示的文本，当 `showWeek` 为 `true` 时，将覆盖 `Wk` 的默认值。默认情况下，其值为 `Wk`。

```javascript
$(".selector").datepicker(
   { weekHeader: "W" }
);
```

## Option - yearRange

此选项指定当 `changeYear` 为 `true` 时，以 `from:to` 形式在下拉列表中显示的年份的限制。这些值可以是绝对值或相对值（例如：`2005:+2`，表示 2005 年到 2 年后）。前缀 `c` 可用于使相对值相对于所选年份而不是当前年份进行偏移（例如：`c-2:c+3`）。默认情况下，其值为 `c-10:c+10`。

```javascript
$(".selector").datepicker(
   { yearRange: "2002:2012" }
);
```

## Option - yearSuffix

此选项在日期选择器标题中的年份之后显示附加文本。默认情况下，其值为 `""`。

```javascript
$(".selector").datepicker(
   { yearSuffix: "CE" }
);
```

以下部分将向您展示日期选择器功能的一些工作示例。

### 默认功能

以下示例演示了 datepicker 功能的简单示例，不向 `datepicker()` 方法传递任何参数。

```html
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Datepicker functionality</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <!-- Javascript -->
      <script>
         $(function() {
            $( "#datepicker-1" ).datepicker();
         });
      </script>
   </head>

   <body>
      <!-- HTML --> 
      <p>Enter Date: <input type = "text" id = "datepicker-1"></p>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件 `datepickerexample.htm` 中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/datepicker.htm](/jqueryui/src/datepicker.htm)

### 内联日期选择器

以下示例演示了内联日期选择器功能的简单示例。

```
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Datepicker functionality</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <!-- Javascript -->
      <script>
         $(function() {
            $( "#datepicker-2" ).datepicker();
         });
      </script>
   </head>

   <body>
      <!-- HTML --> 
      Enter Date: <div id = "datepicker-2"></div>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`datepickerexample.htm`中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/inline_datepicker.htm](/jqueryui/src/inline_datepicker.htm)

在上面的示例中，我们使用 `<div>` 元素来获取内联日期选择器。

### 使用appendText、dateFormat、altField 和altFormat

下面的例子展示了JqueryUI的`datepicker()`函数中三个重要选项**(a)appendText(b)dateFormat** **(c)altField** 和**(d)altFormat**的用法。

```
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Datepicker functionality</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <!-- Javascript -->
      <script>
         $(function() {
            $( "#datepicker-3" ).datepicker({
               appendText:"(yy-mm-dd)",
               dateFormat:"yy-mm-dd",
               altField: "#datepicker-4",
               altFormat: "DD, d MM, yy"
            });
         });
      </script>
   </head>

   <body>
      <!-- HTML --> 
      <p>Enter Date: <input type = "text" id = "datepicker-3"></p>
      <p>Alternate Date: <input type = "text" id = "datepicker-4"></p>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`datepickerexample.htm`中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/appendtext_dateformat_altfield_format.htm](/jqueryui/src/appendtext_dateformat_altfield_format.htm)

在上面的示例中，您可以看到第一个输入的日期格式设置为`yy-mm-dd`。如果您从日期选择器中选择某个日期，则相同的日期将反映在第二个输入字段中，其日期格式设置为“DD，d MM，yy”。

### beforeShowDay 的使用

以下示例显示了JqueryUI 的 `datepicker()` 函数中选项**beforeShowDay**的用法。

```
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Datepicker functionality</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <!-- Javascript -->
      <script>
         $(function() {
            $( "#datepicker-5" ).datepicker({
               beforeShowDay : function (date) {
                  var dayOfWeek = date.getDay ();
                  // 0 : Sunday, 1 : Monday, ...
                  if (dayOfWeek == 0 || dayOfWeek == 6) return [false];
                  else return [true];
               }
            });
         });
      </script>
   </head>

   <body>
      <!-- HTML --> 
      <p>Enter Date: <input type = "text" id = "datepicker-5"></p>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`datepickerexample.htm`中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/beforeshowday.htm](/jqueryui/src/beforeshowday.htm)

在上面的示例中，星期日和星期六被禁用。

### showOn、buttonImage 和 buttonImageOnly 的使用

下面的示例展示了JqueryUI 的 `datepicker()` 函数中三个重要选项**（a）showOn（b）buttonImage**和**（c）buttonImageOnly**的用法。

```
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Datepicker functionality</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <!-- Javascript -->
      <script>
         $(function() {
            $( "#datepicker-6" ).datepicker({
               showOn:"button",
               buttonImage: "/jqueryui/images/calendar-icon.png",
               buttonImageOnly: true
            });
         });
      </script>
   </head>

   <body>
      <!-- HTML --> 
      <p>Enter Date: <input type = "text" id = "datepicker-6"></p>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`datepickerexample.htm`中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/showon_buttonimage_only.htm](/jqueryui/src/showon_buttonimage_only.htm)

在上面的示例中，显示了一个图标，需要单击该图标才能打开日期选择器。

### 使用 defaultDate、dayNamesMin 和持续时间

以下示例显示了JqueryUI 的 `datepicker()` 函数中三个重要选项**(a) dayNamesMin (b) dayNamesMin**和**(c)uration**的用法。

```
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Datepicker functionality</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <!-- Javascript -->
      <script>
         $(function() {
            $( "#datepicker-7" ).datepicker({
               defaultDate:+9,
               dayNamesMin: [ "So", "Mo", "Di", "Mi", "Do", "Fr", "Sa" ],
               duration: "slow"
            });
         });
      </script>
   </head>

   <body>
      <!-- HTML --> 
      <p>Enter Date: <input type = "text" id = "datepicker-7"></p>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`datepickerexample.htm`中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/defaultdate_daynamesmin_duration.htm](/jqueryui/src/defaultdate_daynamesmin_duration.htm)

在上面的示例中，使用`dayNamesMin`更改日期的名称。您还可以看到设置了默认日期。

### 使用 prevText、nextText、showOtherMonths 和 selectOtherMonths

下面的示例显示了JqueryUI 的 `datepicker()` 函数中三个重要选项**(a) prevText (b) nextText (c) showOtherMonths** 和**(d) selectOtherMonths**的用法。

```
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Datepicker functionality</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>
      <!-- Javascript -->

      <script>
         $(function() {
            $( "#datepicker-8" ).datepicker({
               prevText:"click for previous months",
               nextText:"click for next months",
               showOtherMonths:true,
               selectOtherMonths: false
            });
            $( "#datepicker-9" ).datepicker({
               prevText:"click for previous months",
               nextText:"click for next months",
               showOtherMonths:true,
               selectOtherMonths: true
            });
         });
      </script>
   </head>

   <body>
      <!-- HTML --> 
      <p>Enter Start Date: <input type = "text" id = "datepicker-8"></p>
      <p>Enter End Date: <input type = "text" id = "datepicker-9"></p>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`datepickerexample.htm`中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 -

[/jqueryui/src/prevtext_next_showothermonths_select.htm](/jqueryui/src/prevtext_next_showothermonths_select.htm)

在上面的示例中，`prev` 和 `next` 链接都有标题。如果单击该元素，则会打开日期选择器。现在，在第一个日期选择器中，其他月份日期被禁用，因为`selectOtherMonths`设置为`false`。在第二个输入类型的第二个日期选择器中，`selectOtherMonths`设置为`true`。

### 使用`changeMonth`、`changeYear` 和 `numberOfMonths`

下面的示例展示了JqueryUI 的 `datepicker` 函数中三个重要选项`(a)changeMonth`、`(b)changeYear`和`(c)numberOfMonths`的用法。

```html
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Datepicker functionality</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <!-- Javascript -->
      <script>
         $(function() {
            $( "#datepicker-10" ).datepicker({
               changeMonth:true,
               changeYear:true,
               numberOfMonths:[2,2]
            });
         });
      </script>
   </head>

   <body>
      <!-- HTML --> 
      <p>Enter Date: <input type = "text" id = "datepicker-10"></p>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`datepickerexample.htm`中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 -

`/jqueryui/src/changemonth_year_numberofmonths.htm`

在上面的示例中，您可以看到月份和年份字段的下拉菜单。我们以 `[2,2]` 的数组结构显示 4 个月。

### 使用`showWeek`、`yearSuffix` 和 `showAnim`

下面的示例展示了JqueryUI 的 `datepicker` 函数中三个重要选项`(a)showWeek`、`(b)yearSuffix`和`(c)showAnim`的用法。

```html
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI Datepicker functionality</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <!-- Javascript -->
      <script>
         $(function() {
            $( "#datepicker-11" ).datepicker({
               showWeek:true,
               yearSuffix:"-CE",
               showAnim: "slide"
            });
         });
      </script>
   </head>

   <body>
      <!-- HTML --> 
      <p>Enter Date: <input type = "text" id = "datepicker-11"></p>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件`datepickerexample.htm`中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 -

`/jqueryui/src/showweek_anim_yearsuffix.htm`

在上面的示例中，您可以看到当`showWeek`设置为`true`时，周数显示在 datepicker 的左侧。年份有后缀“-CE”。

## `$(selector, context).datepicker("action", [params])` 方法

`datepicker(action, params)`方法可以对日历执行操作，例如选择新日期。该`操作`在第一个参数中指定为字符串，并且可以根据给定的操作提供一个或多个`参数（可选）`。

> 基本上，这里的操作什么都不是，只是我们可以以字符串形式使用的 jQuery 方法。

### 句法

```
$(selector, context).datepicker ("action", [params]);
```

下表列出了此方法的操作 -

| 序号 | 动作与描述 |
| :--- | :--- |
| 1 | **`Action - destroy()`**<br>此操作完全删除了日期选择器功能。这将使元素返回到其预初始化状态。此方法不接受任何参数。<br>**Syntax**<br>```$(".selector").datepicker("destroy");``` |
| 2 | **`Action - dialog( date [, onSelect] [, settings] [, pos ] )`**<br>此操作在 jQuery UI 对话框中显示日期选择器。 |