# PHP 和 MySQL - 插入记录示例

* * *

PHP 使用**mysqli_query**函数在表中插入记录。该函数采用三个参数，成功时返回 TRUE，失败时返回 FALSE。

## 句法

```
mysqli_query ( mysqli $link, string $query, int $resultmode = MYSQLI_STORE_RESULT ) : mixed

```

| 先生。 | 参数及说明 |
| 1 | **$链接**必需 - 由 mysqli_connect() 或 mysqli_init() 返回的链接标识符。 |
| 2 | **$查询**必需 - 用于删除表的 SQL 查询。 |
| 2 | **$结果模式**可选 - 常量 MYSQLI_USE_RESULT 或 MYSQLI_STORE_RESULT，具体取决于所需的Behave。默认情况下，使用 MYSQLI_STORE_RESULT。 |

## 例子

此示例将从用户处获取三个参数并将它们插入到 MySQL 表中 -

将以下示例复制并粘贴为 mysql_example.php -

```
<html>
   <head>
      <title>Add New Record in MySQL Database</title>
   </head>
   <body>
      <?php
         if(isset($_POST['add'])) {
            $dbhost = 'localhost';
            $dbuser = 'root';
            $dbpass = 'root@123';
            $conn = mysqli_connect($dbhost, $dbuser, $dbpass);

            if(! $conn ) {
               die('Could not connect: ' . mysqli_error($conn));
            }
            if(! get_magic_quotes_gpc() ) {
               $tutorial_title = addslashes ($_POST['tutorial_title']);
               $tutorial_author = addslashes ($_POST['tutorial_author']);
            } else {
               $tutorial_title = $_POST['tutorial_title'];
               $tutorial_author = $_POST['tutorial_author'];
            }
            $submission_date = $_POST['submission_date'];
            $sql = "INSERT INTO tutorials_tbl ".
               "(tutorial_title,tutorial_author, submission_date) "."VALUES ".
               "('$tutorial_title','$tutorial_author','$submission_date')";
            mysqli_select_db( $conn, 'TUTORIALS' );
            $retval = mysqli_query( $conn, $sql );

            if(! $retval ) {
               die('Could not enter data: ' . mysqli_error($conn));
            }
            echo "Entered data successfully\n";
            mysqli_close($conn);
         } else {
      ?>  
      <form method = "post" action = "<?php $_PHP_SELF ?>">
         <table width = "600" border = "0" cellspacing = "1" cellpadding = "2">
            <tr>
               <td width = "250">Tutorial Title</td>
               <td><input name = "tutorial_title" type = "text" id = "tutorial_title"></td>
            </tr>         
            <tr>
               <td width = "250">Tutorial Author</td>
               <td><input name = "tutorial_author" type = "text" id = "tutorial_author"></td>
            </tr>         
            <tr>
               <td width = "250">Submission Date [   yyyy-mm-dd ]</td>
               <td><input name = "submission_date" type = "text" id = "submission_date"></td>
            </tr>      
            <tr>
               <td width = "250"> </td>
               <td></td>
            </tr>         
            <tr>
               <td width = "250"> </td>
               <td><input name = "add" type = "submit" id = "add"  value = "Add Tutorial"></td>
            </tr>
         </table>
      </form>
   <?php
      }
   ?>
   </body>
</html>

```

## 输出

访问部署在 apache Web 服务器上的 mysql_example.php，输入详细信息并验证提交表单时的输出。

```
Entered data successfully

```

在进行数据插入时，最好使用函数**get_magic_quotes_gpc()**来检查当前的 magic quote 配置是否已设置。如果此函数返回 false，则使用函数**addslashes()**在引号前添加斜杠。

您可以进行许多验证来检查输入的数据是否正确，并可以采取适当的操作。