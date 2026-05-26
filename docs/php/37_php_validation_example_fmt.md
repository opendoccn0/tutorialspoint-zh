# PHP - 验证示例

必填字段将检查该字段是否以正确的方式填写。大多数情况下，我们将使用`*`符号作为必填字段。

## 什么是验证？

验证是指检查用户提交的输入。PHP 中有两种类型的验证可用。它们如下 -

*   **客户端验证** - 验证在客户端计算机的 Web 浏览器上执行。
*   **服务器端验证** - 数据提交后，数据已发送到服务器并在服务器计算机中执行验证检查。

## 字段的一些验证规则

| 场地 | 验证规则 |
| --- | --- |
| 姓名 | 应要求字母和空格 |
| 电子邮件 | 应该需要`@`和`.` |
| 网站 | 应该需要一个有效的 URL |
| 收音机 | 必须至少可选择一次 |
| 复选框 | 必须至少可检查一次 |
| 下拉式菜单 | 必须至少可选择一次 |

## 有效网址

下面的代码显示了 URL 的验证

```php
$website = input($_POST["site"]);

if (!preg_match("/\b(?:(?:https?|ftp):\/\/|www\.)[-a-z0-9+&@#\/%?=~_|!:,.;]*[-a-z0-9+&@#\/%=~_|]/i",$website)) {
   $websiteErr = "Invalid URL"; 
}
```

上面的语法将验证给定的 URL 是否有效。它应该允许一些关键字，如 https、ftp、www、az、0-9 等。

## 有效电子邮件

下面的代码显示了电子邮件地址的验证

```php
$email = input($_POST["email"]);

if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
   $emailErr = "Invalid format and please re-enter valid email"; 
}
```

上面的语法将验证给定的电子邮件地址是否格式正确。如果格式错误，则会显示错误消息。

### 例子

下面的示例显示了具有必填字段验证的表单

```html
<html>

   <head>
      <style>
         .error {color: #FF0000;}
      </style>
   </head>

   <body>
      <?php
         // define variables and set to empty values
         $nameErr = $emailErr = $genderErr = $websiteErr = "";
         $name = $email = $gender = $comment = $website = "";

         if ($_SERVER["REQUEST_METHOD"] == "POST") {
            if (empty($_POST["name"])) {
               $nameErr = "Name is required";
            }else {
               $name = test_input($_POST["name"]);
            }

            if (empty($_POST["email"])) {
               $emailErr = "Email is required";
            }else {
               $email = test_input($_POST["email"]);

               // check if e-mail address is well-formed
               if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
                  $emailErr = "Invalid email format"; 
               }
            }

            if (empty($_POST["website"])) {
               $website = "";
            }else {
               $website = test_input($_POST["website"]);
            }

            if (empty($_POST["comment"])) {
               $comment = "";
            }else {
               $comment = test_input($_POST["comment"]);
            }

            if (empty($_POST["gender"])) {
               $genderErr = "Gender is required";
            }else {
               $gender = test_input($_POST["gender"]);
            }
         }

         function test_input($data) {
            $data = trim($data);
            $data = stripslashes($data);
            $data = htmlspecialchars($data);
            return $data;
         }
      ?>

      <h2>Absolute classes registration</h2>

      <p><span class = "error">* required field.</span></p>

      <form method = "post" action = "<?php 
         echo htmlspecialchars($_SERVER["PHP_SELF"]);?>">
         <table>
            <tr>
               <td>Name:</td>
               <td><input type = "text" name = "name">
                  <span class = "error">* <?php echo $nameErr;?></span>
               </td>
            </tr>

            <tr>
               <td>E-mail: </td>
               <td><input type = "text" name = "email">
                  <span class = "error">* <?php echo $emailErr;?></span>
               </td>
            </tr>

            <tr>
               <td>Time:</td>
               <td> <input type = "text" name = "website">
                  <span class = "error"><?php echo $websiteErr;?></span>
               </td>
            </tr>

            <tr>
               <td>Classes:</td>
               <td> <textarea name = "comment" rows = "5" cols = "40"></textarea></td>
            </tr>

            <tr>
               <td>Gender:</td>
               <td>
                  <input type = "radio" name = "gender" value = "female">Female
                  <input type = "radio" name = "gender" value = "male">Male
                  <span class = "error">* <?php echo $genderErr;?></span>
               </td>
            </tr>

            <td>
               <input type = "submit" name = "submit" value = "Submit"> 
            </td>

         </table>

      </form>

      <?php
         echo "<h2>Your given values are as:</h2>";
         echo $name;
         echo "<br>";

         echo $email;
         echo "<br>";

         echo $website;
         echo "<br>";

         echo $comment;
         echo "<br>";

         echo $gender;
      ?>

   </body>
</html>
```

它将产生以下结果 -

![验证示例](img/98a2f40f1438d80e6ab38a10702ab913.png)