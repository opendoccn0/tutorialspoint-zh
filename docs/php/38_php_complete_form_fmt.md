# PHP - 完整表格

本页介绍了带有操作的时间实时表单。下面的示例将输入字段作为文本、单选按钮、下拉菜单和复选框。

## 例子

[现场演示](http://tpcg.io/upnzGr)

```html
<html>
<head>
    <style>
        .error{color:#FF0000;}
    </style>
</head>
<body>
    <?php
        // 定义变量并设置为空值
        $nameErr = $emailErr = $genderErr = $websiteErr = "";
        $name = $email = $gender = $class = $course = $subject = "";

        if ($_SERVER["REQUEST_METHOD"] == "POST") {
            if (empty($_POST["name"])) {
                $nameErr = "姓名为必填项";
            } else {
                $name = test_input($_POST["name"]);
            }

            if (empty($_POST["email"])) {
                $emailErr = "电子邮件为必填项";
            } else {
                $email = test_input($_POST["email"]);
                // 检查电子邮件地址是否格式正确
                if (!filter_var($email, FILTER_VALIDATE_EMAIL)) {
                    $emailErr = "电子邮件格式无效";
                }
            }

            if (empty($_POST["course"])) {
                $course = "";
            } else {
                $course = test_input($_POST["course"]);
            }

            if (empty($_POST["class"])) {
                $class = "";
            } else {
                $class = test_input($_POST["class"]);
            }

            if (empty($_POST["gender"])) {
                $genderErr = "性别为必填项";
            } else {
                $gender = test_input($_POST["gender"]);
            }

            if (empty($_POST["subject"])) {
                $subjectErr = "您必须选择 1 个或多个";
            } else {
                $subject = $_POST["subject"];
            }
        }

        function test_input($data) {
            $data = trim($data);
            $data = stripslashes($data);
            $data = htmlspecialchars($data);
            return $data;
        }
    ?>

    <h2>绝对类注册</h2>
    <p><span class="error">* 必填字段。</span></p>

    <form method="POST" action="<?php echo htmlspecialchars($_SERVER["PHP_SELF"]);?>">
        <table>
            <tr>
                <td>姓名：</td>
                <td><input type="text" name="name">
                    <span class="error">* <?php echo $nameErr;?></span>
                </td>
            </tr>
            <tr>
                <td>电子邮件：</td>
                <td><input type="text" name="email">
                    <span class="error">* <?php echo $emailErr;?></span>
                </td>
            </tr>
            <tr>
                <td>时间：</td>
                <td><input type="text" name="course">
                    <span class="error"><?php echo $websiteErr;?></span>
                </td>
            </tr>
            <tr>
                <td>课程：</td>
                <td><textarea name="class" rows="5" cols="40"></textarea></td>
            </tr>
            <tr>
                <td>性别：</td>
                <td>
                    <input type="radio" name="gender" value="female">女性
                    <input type="radio" name="gender" value="male">男性
                    <span class="error">* <?php echo $genderErr;?></span>
                </td>
            </tr>
            <tr>
                <td>选择：</td>
                <td>
                    <select name="subject[]" size="4" multiple>
                        <option value="Android">Android</option>
                        <option value="Java">Java</option>
                        <option value="C#">C#</option>
                        <option value="数据库">数据库</option>
                        <option value="Hadoop">Hadoop</option>
                        <option value="VB脚本">VB脚本</option>
                    </select>
                </td>
            </tr>
            <tr>
                <td>同意</td>
                <td><input type="checkbox" name="checked" value="1"></td>
                <?php if(!isset($_POST['checked'])){ ?>
                <span class="error">* <?php echo "您必须同意条款";?></span>
                <?php } ?>
            </tr>
            <tr>
                <td>
                    <input type="submit" name="submit" value="提交">
                </td>
            </tr>
        </table>
    </form>

    <?php
        echo "<h2>您给定的值如下：</h2>";
        echo ("<p>你的名字是$name</p>");
        echo ("<p>您的电子邮件地址是 $email</p>");
        echo ("<p>你在$course的上课时间</p>");
        echo ("<p>你的班级信息$class </p>");
        echo ("<p>你的性别是$gender</p>");

        for($i = 0; $i < count($subject); $i++) {
            echo ($subject[$i]." ");
        }
    ?>
</body>
</html>
```

它将产生以下结果 -

![完整表格](img/0169ff4f097b81a6072f491313347c7a.png)