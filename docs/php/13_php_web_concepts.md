# PHP - 网络概念

* * *

本次会议演示了 PHP 如何根据浏览器类型、随机生成的数字或用户输入提供动态内容。它还演示了如何重定向客户端浏览器。

## 识别浏览器和平台

PHP 创建了一些有用的**环境变量**，可以在用于设置 PHP 环境的 phpinfo.php 页面中看到这些变量。

PHP 设置的环境变量之一是**HTTP_USER_AGENT**，它标识用户的浏览器和操作系统。

PHP 提供了一个函数 getenv() 来访问所有环境变量的值。HTTP_USER_AGENT 环境变量中包含的信息可用于创建适合浏览器的动态内容。

以下示例演示了如何识别客户端浏览器和操作系统。

**注意**- 函数 preg_match() 在[PHP 正则表达式](/php/php_regular_expression.htm)会话中讨论。

```
<html>
   <body>

      <?php
         function getBrowser() { 
            $u_agent = $_SERVER['HTTP_USER_AGENT']; 
            $bname = 'Unknown';
            $platform = 'Unknown';
            $version = "";

            //First get the platform?
            if (preg_match('/linux/i', $u_agent)) {
               $platform = 'linux';
            }elseif (preg_match('/macintosh|mac os x/i', $u_agent)) {
               $platform = 'mac';
            }elseif (preg_match('/windows|win32/i', $u_agent)) {
               $platform = 'windows';
            }

            // Next get the name of the useragent yes seperately and for good reason
            if(preg_match('/MSIE/i',$u_agent) && !preg_match('/Opera/i',$u_agent)) {
               $bname = 'Internet Explorer';
               $ub = "MSIE";
            } elseif(preg_match('/Firefox/i',$u_agent)) {
               $bname = 'Mozilla Firefox';
               $ub = "Firefox";
            } elseif(preg_match('/Chrome/i',$u_agent)) {
               $bname = 'Google Chrome';
               $ub = "Chrome";
            }elseif(preg_match('/Safari/i',$u_agent)) {
               $bname = 'Apple Safari';
               $ub = "Safari";
            }elseif(preg_match('/Opera/i',$u_agent)) {
               $bname = 'Opera';
               $ub = "Opera";
            }elseif(preg_match('/Netscape/i',$u_agent)) {
               $bname = 'Netscape';
               $ub = "Netscape";
            }

            // finally get the correct version number
            $known = array('Version', $ub, 'other');
            $pattern = '#(?<browser>' . join('|', $known) . ')[/ ]+(?<version>[0-9.|a-zA-Z.]*)#';

            if (!preg_match_all($pattern, $u_agent, $matches)) {
               // we have no matching number just continue
            }

            // see how many we have
            $i = count($matches['browser']);

            if ($i != 1) {
               //we will have two since we are not using 'other' argument yet

               //see if version is before or after the name
               if (strripos($u_agent,"Version") < strripos($u_agent,$ub)){
                  $version= $matches['version'][0];
               }else {
                  $version= $matches['version'][1];
               }
            }else {
               $version= $matches['version'][0];
            }

            // check if we have a number
            if ($version == null || $version == "") {$version = "?";}
            return array(
               'userAgent' => $u_agent,
               'name'      => $bname,
               'version'   => $version,
               'platform'  => $platform,
               'pattern'   => $pattern
            );
         }

         // now try it
         $ua = getBrowser();
         $yourbrowser = "Your browser: " . $ua['name'] . " " . $ua['version'] .
            " on " .$ua['platform'] . " reports: <br >" . $ua['userAgent'];

         print_r($yourbrowser);
      ?>

   </body>
</html>

```

这在我的机器上产生以下结果。根据您使用的计算机，此结果可能会有所不同。

它将产生以下结果 -

```
Your browser: Google Chrome 54.0.2840.99 on windows reports: 
Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) 
   Chrome/54.0.2840.99 Safari/537.36

```

## 随机显示图像

PHP **rand()**函数用于生成随机数。i 该函数可以生成给定范围内的数字。应为随机数生成器提供种子，以防止生成规则的数字模式。这是通过使用**srand()**函数来实现的，该函数指定种子号作为其参数。

以下示例演示了如何每次显示四个图像中的不同图像 -

[*现场演示*](http://tpcg.io/KVANB4) *```
<html>
   <body>

      <?php
         srand( microtime() * 1000000 );
         $num = rand( 1, 4 );

         switch( $num ) {
            case 1: $image_file = "/php/images/logo.png";
               break;

            case 2: $image_file = "/php/images/php.jpg";
               break;

            case 3: $image_file = "/php/images/logo.png";
               break;

            case 4: $image_file = "/php/images/php.jpg";
               break;
         }
         echo "Random Image : <img src=$image_file />";
      ?>

   </body>
</html>

```

它将产生以下结果 -

![随机显示图像](img/ae7a723e79ac861d25887843c0f652ff.png)

## 使用 HTML 表单

处理 HTML 表单和 PHP 时需要注意的最重要的一点是，HTML 页面中的任何表单元素都将自动可供 PHP 脚本使用。

通过将源代码放入 test.php 脚本中来尝试以下示例。

```
<?php
   if( $_POST["name"] || $_POST["age"] ) {
      if (preg_match("/[^A-Za-z'-]/",$_POST['name'] )) {
         die ("invalid name and name should be alpha");
      }

      echo "Welcome ". $_POST['name']. "<br />";
      echo "You are ". $_POST['age']. " years old.";

      exit();
   }
?>
<html>
   <body>

      <form action = "<?php $_PHP_SELF ?>" method = "POST">
         Name: <input type = "text" name = "name" />
         Age: <input type = "text" name = "age" />
         <input type = "submit" />
      </form>

   </body>
</html>

```

它将产生以下结果 -

![形式](img/80acd1af9a5c4f0b98529d53753e5d29.png)

*   PHP 默认变量**$_PHP_SELF**用于 PHP 脚本名称，当您单击“提交”按钮时，将调用相同的 PHP 脚本并产生以下结果 -

*   method = "POST" 用于将用户数据发布到服务器脚本。有两种将数据发送到服务器脚本的方法，这在[PHP GET 和 POST](/php/php_get_post.htm)章节中进行了讨论。

## 浏览器重定向

PHP **header()**函数向浏览器提供原始 HTTP 标头，并可用于将其重定向到另一个位置。重定向脚本应位于页面的最顶部，以防止加载页面的任何其他部分。

目标由**Location:标头指定为****header()**函数的参数。调用此函数后，可以使用**exit()**函数来停止解析其余代码。

以下示例演示了如何将浏览器请求重定向到另一个网页。通过将源代码放入 test.php 脚本中来尝试此示例。

```
<?php
   if( $_POST["location"] ) {
      $location = $_POST["location"];
      header( "Location:$location" );

      exit();
   }
?>
<html>
   <body>

      <p>Choose a site to visit :</p>

      <form action = "<?php $_SERVER['PHP_SELF'] ?>" method ="POST">
         <select name = "location">.

            <option value = "http://www.tutorialspoint.com">
               Tutorialspoint.com
            </option>

            <option value = "http://www.google.com">
               Google Search Page
            </option>

         </select>
         <input type = "submit" />
      </form>

   </body>
</html>

```

它将产生以下结果 -

![浏览器重定向](img/a3c4565f7e8c2c74ac4b1c3cc90b3a73.png)*