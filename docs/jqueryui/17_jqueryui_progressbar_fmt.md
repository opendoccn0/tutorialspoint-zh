# jQueryUI - 进度条

进度条指示操作或流程的完成百分比。我们可以将进度条分为**确定进度条**和**不确定进度条**。

**确定进度条**仅适用于系统能够准确更新当前状态的情况。对于单个进程，确定的进度条不应该从左到右填充，然后循环回空。

如果无法计算实际状态，则应使用**不确定的进度条**来提供用户反馈。

jQueryUI 提供了一个易于使用的进度条小部件，我们可以使用它来让用户知道我们的应用程序正在努力执行请求的操作。jQueryUI 提供了 `progressbar()` 方法来创建进度条。

### 句法

`progressbar()` 方法可以以两种形式使用：

*   `$(selector, context).progressbar(options)` 方法
*   `$(selector, context).progressbar("action", params)` 方法

## `$(selector, context).progressbar(options)` 方法

`ProgressBar(options)` 方法声明可以以进度条的形式管理 HTML 元素。`options` 参数是一个指定进度条的外观和行为的对象。

### 句法

```
$(selector, context).progressbar(options);
```

您可以使用 Javascript 对象一次提供一个或多个选项。如果要提供多个选项，那么您将使用逗号分隔它们，如下所示：

```
$(selector, context).progressbar({option1: value1, option2: value2, ..... });
```

下表列出了可以与此方法一起使用的不同选项：

| 序号 | 选项和说明 |
| :--- | :--- |
| 1 | **disabled**<br>此选项当设置为 `true` 时，将禁用进度条。默认情况下它的值为 `false`。<br>**句法**<br>`$( ".selector" ).progressbar({ disabled: true });` |
| 2 | **max**<br>此选项设置进度条的最大值。默认情况下其值为 `100`。<br>**句法**<br>`$( ".selector" ).progressbar({ max: 500 });` |
| 3 | **value**<br>该选项指定进度条的初始值。默认情况下其值为 `0`。<br>**句法**<br>`$( ".selector" ).progressbar({ value: 20 });` |

以下部分将向您展示进度条功能的一些工作示例。

### 默认功能

以下示例演示了进度条功能的简单示例，未向 `progressbar()` 方法传递任何参数。

```
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI ProgressBar functionality</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <style>
         .ui-widget-header {
            background: #cedc98;
            border: 1px solid #DDDDDD;
            color: #333333;
            font-weight: bold;
         }
      </style>

      <script>
         $(function() {
            $( "#progressbar-1" ).progressbar({
               value: 30
            });
         });
      </script>
   </head>

   <body> 
      <div id = "progressbar-1"></div> 
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件 `progressbarexample.htm` 中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 - [/jqueryui/src/progressbar.htm](/jqueryui/src/progressbar.htm)

此示例显示使用 `progressbar()` 方法创建进度条。这是默认的确定进度条。

### 使用最大值和值

下面的例子演示了 jQueryUI 的 `progressbar` 函数中两个选项 `value` 和 `max` 的用法。

```
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI ProgressBar functionality</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <style>
         .ui-widget-header {
            background: #cedc98;
            border: 1px solid #DDDDDD;
            color: #333333;
            font-weight: bold;
         }
      </style>

      <script>
         $(function() {
            var progressbar = $( "#progressbar-2" );
            $( "#progressbar-2" ).progressbar({
               value: 30,
               max:300
            });
            function progress() {
               var val = progressbar.progressbar( "value" ) || 0;
               progressbar.progressbar( "value", val + 1 );
               if ( val < 99 ) {
                  setTimeout( progress, 100 );
               }
            }
            setTimeout( progress, 3000 );
         });
      </script>
   </head>

   <body>
      <div id = "progressbar-2"></div>
   </body>
</html>
```

让我们将上面的代码保存在 HTML 文件 `progressbarexample.htm` 中，并在支持 javascript 的标准浏览器中打开它，您还必须看到以下输出。现在，您可以使用结果 - [/jqueryui/src/values_max.htm](/jqueryui/src/values_max.htm)

在这里您可以看到进度条从右向左填充，并在值达到 300 时停止。

## `$(selector, context).progressbar("action", params)` 方法

`ProgressBar("action", params)` 方法可以对进度条执行操作，例如更改填充的百分比。该操作被指定为第一个参数中的字符串（例如，用于更改填充百分比的 `"value"`）。查看下表中可以通过的操作。

### 句法

```
$(selector, context).progressbar("action", params);
```

下表列出了可以与此方法一起使用的不同动作：

| 序号 | 动作与描述 |
| :--- | :--- |
| 1 | **destroy**<br>此操作完全删除元素的进度条功能。元素返回到其初始化前的状态。此方法不接受任何参数。<br>**句法**<br>`$( ".selector" ).progressbar("destroy");` |
| 2 | **disable**<br>此操作会禁用元素的进度条功能。此方法不接受任何参数。<br>**句法**<br>`$( ".selector" ).progressbar("disable");` |
| 3 | **enable**<br>此操作启用进度条功能。此方法不接受任何参数。<br>**句法**<br>`$( ".selector" ).progressbar("enable");` |
| 4 | **option( optionName )**<br>此操作检索当前与指定 `optionName` 关联的值。其中 `optionName` 是一个字符串。<br>**句法**<br>`var isDisabled = $( ".selector" ).progressbar( "option", "disabled" );` |
| 5 | **option**<br>此操作获取一个对象，其中包含表示当前进度条选项哈希的键/值对。此方法不接受任何参数。<br>**句法**<br>`var options = $( ".selector" ).progressbar( "option" );` |
| 6 | **option( optionName, value )**<br>此操作设置与指定 `optionName` 关联的进度条选项的值。参数 `optionName` 是要设置的选项名称，`value` 是要为该选项设置的值。<br>**句法**<br>`$( ".selector" ).progressbar( "option", "disabled", true );` |
| 7 | **option( options )**<br>此操作为进度条设置一个或多个选项。参数 `options` 是要设置的选项值对的映射。<br>**句法**<br>`$( ".selector" ).progressbar( "option", { disabled: true } );` |
| 8 | **value**<br>此操作检索 `options.value` 的当前值，即进度条中的填充百分比。<br>**句法**<br>`$( ".selector" ).progressbar("value");` |
| 9 | **value( value )**<br>此操作指定进度条中填充的百分比的新值。参数 `value` 可以是数字或布尔值。<br>**句法**<br>`$( ".selector" ).progressbar( "value", 50 );` |
| 10 | **widget**<br>此操作返回一个包含进度条的 jQuery 对象。此方法不接受任何参数。<br>**句法**<br>`$( ".selector" ).progressbar("widget");` |

### 例子

现在让我们看一个使用上表中的操作的示例。以下示例演示了`disable()`和`option(optionName, value)`方法的使用。

```
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI ProgressBar functionality</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <style>
         .ui-widget-header {
            background: #cedc98;
            border: 1px solid #DDDDDD;
            color: #333333;
            font-weight: bold;
         }
      </style>

      <script>
         $(function() {
            $( "#progressbar-3" ).progressbar({
               value: 30
            });
            $( "#progressbar-3" ).progressbar('disable');
            $( "#progressbar-4" ).progressbar({
               value: 30
            });
            var progressbar = $( "#progressbar-4" );
            $( "#progressbar-4" ).progressbar( "option", "max", 1024 );
            function progress() {
               var val = progressbar.progressbar( "value" ) || 0;
               progressbar.progressbar( "value", val + 1 );
               if ( val < 99 ) {
                  setTimeout( progress, 100 );
               }
            }
            setTimeout( progress, 3000 );
         });
      </script>
   </head>

   <body>
      <h3>Disabled Progressbar</h3>
      <div id = "progressbar-3"></div><br>
      <h3>Progressbar with max value set</h3>
      <div id = "progressbar-4"></div>
   </body>
</html>
```

让我们将上述代码保存在一个HTML文件`progressbarexample.htm`中，并在一个支持javascript的标准浏览器中打开它，您还应该看到以下输出 −

[/jqueryui/src/disable_option_method.htm](/jqueryui/src/disable_option_method.htm)

#### Disabled Progress bar

#### Progress bar with max value set

### Event Management on progress bar elements

除了我们在前面章节中看到的`progressbar(options)`方法外，JqueryUI还提供了事件方法，这些方法会在特定事件触发时执行。这些事件方法如下所列 −

| Sr.No. | Event Method & Description |
| --- | --- |
| 1 | [change(event, ui)](#event_change) 此事件在进度条的值发生变化时触发。其中`event`是`Event`类型，`ui`是`Object`类型。 |
| 2 | [complete(event, ui)](#event_complete) 此事件在进度条达到最大值时触发。其中`event`是`Event`类型，`ui`是`Object`类型。 |
| 3 | [create(event, ui)](#event_create) 此事件在进度条被创建时触发。其中`event`是`Event`类型，`ui`是`Object`类型。 |

**Event - change(event, ui)**

此事件在进度条的值发生变化时触发。其中`event`是`Event`类型，`ui`是`Object`类型。

**Syntax**

```
$( ".selector" ).progressbar({
   change: function( event, ui ) {}
});
```

**Event - complete(event, ui)**

此事件在进度条达到最大值时触发。其中`event`是`Event`类型，`ui`是`Object`类型。

**Syntax**

```
$( ".selector" ).progressbar({
   complete: function( event, ui ) {}
});
```

**Event - create(event, ui)**

此事件在进度条被创建时触发。其中`event`是`Event`类型，`ui`是`Object`类型。

**Syntax**

```
$( ".selector" ).progressbar({
   create: function( event, ui ) {}
});
```

### Example

以下示例演示了在进度条功能中使用事件方法。此示例演示了`change`和`complete`事件的使用。

```
<!doctype html>
<html lang = "en">
   <head>
      <meta charset = "utf-8">
      <title>jQuery UI ProgressBar functionality</title>
      <link href = "https://code.jquery.com/ui/1.10.4/themes/ui-lightness/jquery-ui.css"
         rel = "stylesheet">
      <script src = "https://code.jquery.com/jquery-1.10.2.js"></script>
      <script src = "https://code.jquery.com/ui/1.10.4/jquery-ui.js"></script>

      <style>
         .ui-widget-header {
            background: #cedc98;
            border: 1px solid #DDDDDD;
            color: #333333;
            font-weight: bold;
         }
         .progress-label {
            position: absolute;
            left: 50%;
            top: 13px;
            font-weight: bold;
            text-shadow: 1px 1px 0 #fff;
         }
      </style>

      <script>
         $(function() {
            var progressbar = $( "#progressbar-5" );
            progressLabel = $( ".progress-label" );
            $( "#progressbar-5" ).progressbar({
               value: false,
               change: function() {
                  progressLabel.text( 
                     progressbar.progressbar( "value" ) + "%" );
               },
               complete: function() {
                  progressLabel.text( "Loading Completed!" );
               }
            });
            function progress() {
               var val = progressbar.progressbar( "value" ) || 0;
               progressbar.progressbar( "value", val + 1 );
               if ( val < 99 ) {
                  setTimeout( progress, 100 );
               }
            }
            setTimeout( progress, 3000 );
         });
      </script>
   </head>

   <body>
      <div id = "progressbar-5">
         <div class = "progress-label">
            Loading...
         </div>
      </div>
   </body>
</html>
```

让我们将上述代码保存在一个HTML文件`progressbarexample.htm`中，并在一个支持javascript的标准浏览器中打开它，您还应该看到以下输出 −

[/jqueryui/src/events_change_complete.htm](/jqueryui/src/events_change_complete.htm)

在这里，您可以看到随着进度条的变化，其改变的值会被打印出来，并且在完成事件时，会显示“Loading Completed!”消息。