# JavaScript - 对话框

* * *

JavaScript 支持三种重要类型的对话框。这些对话框可用于引发和警报，或获得对任何输入的确认或从用户那里获得某种输入。这里我们将一一讨论每个对话框。

## 警报对话框

警报对话框主要用于向用户发出警告消息。例如，如果一个输入字段需要输入一些文本，但用户没有提供任何输入，那么作为验证的一部分，您可以使用警报框来发出警告消息。

尽管如此，警报框仍然可以用于发送更友好的消息。警报框仅提供一个“确定”按钮来选择并继续。

### 例子

[*现场演示*](http://tpcg.io/VZ1xP5) *```
<html>
   <head>   
      <script type = "text/javascript">
         <!--
            function Warn() {
               alert ("This is a warning message!");
               document.write ("This is a warning message!");
            }
         //-->
      </script>     
   </head>

   <body>
      <p>Click the following button to see the result: </p>      
      <form>
         <input type = "button" value = "Click Me" onclick = "Warn();" />
      </form>     
   </body>
</html>

```

### 输出

[/javascript/src/alert_dialog_box.htm](/javascript/src/alert_dialog_box.htm)

## 确认对话框

确认对话框主要用于征得用户对任何选项的同意。它显示一个带有两个按钮的对话框：**“确定”**和**“取消”**。

如果用户单击“确定”按钮，窗口方法**confirm()**将返回true。如果用户单击“取消”按钮，则**confirm()**返回 false。您可以按如下方式使用确认对话框。

### 例子

[*现场演示*](http://tpcg.io/naaOpq) *```
<html>
   <head>   
      <script type = "text/javascript">
         <!--
            function getConfirmation() {
               var retVal = confirm("Do you want to continue ?");
               if( retVal == true ) {
                  document.write ("User wants to continue!");
                  return true;
               } else {
                  document.write ("User does not want to continue!");
                  return false;
               }
            }
         //-->
      </script>     
   </head>

   <body>
      <p>Click the following button to see the result: </p>      
      <form>
         <input type = "button" value = "Click Me" onclick = "getConfirmation();" />
      </form>      
   </body>
</html>

```

### 输出

[/javascript/src/confirmation_dialog_box.htm](/javascript/src/confirmation_dialog_box.htm)

## 提示对话框

当你想弹出一个文本框来获取用户输入时，提示对话框非常有用。因此，它使您能够与用户交互。用户需要填写该字段，然后单击“确定”。

该对话框是使用名为**prompt()**的方法显示的，该方法采用两个参数：(i) 要在文本框中显示的标签和(ii) 要在文本框中显示的默认字符串。

该对话框有两个按钮：**“确定”**和**“取消”**。如果用户单击“确定”按钮，窗口方法**prompt()**将从文本框中返回输入的值。如果用户单击“取消”按钮，窗口方法**提示（）**将返回**null**。

### 例子

以下示例显示如何使用提示对话框 -

[*现场演示*](http://tpcg.io/2QenZz) *```
<html>
   <head>     
      <script type = "text/javascript">
         <!--
            function getValue() {
               var retVal = prompt("Enter your name : ", "your name here");
               document.write("You have entered : " + retVal);
            }
         //-->
      </script>      
   </head>

   <body>
      <p>Click the following button to see the result: </p>      
      <form>
         <input type = "button" value = "Click Me" onclick = "getValue();" />
      </form>      
   </body>
</html>

```

### 输出

[/javascript/src/prompt_dialog_box.htm](/javascript/src/prompt_dialog_box.htm)***