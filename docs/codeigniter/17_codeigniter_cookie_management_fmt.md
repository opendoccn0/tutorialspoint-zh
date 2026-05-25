# CodeIgniter - Cookie 管理

Cookie 是从网络服务器发送并存储在客户端计算机上的一小段数据。CodeIgniter 有一个名为“Cookie Helper”的助手用于 cookie 管理。

## set_cookie()

| **句法** | `set_cookie($name [, $value = '' [, $expire = '' [, $domain = '' [, $path = '/' [, $prefix = '' [, $secure = FALSE[, $httponly = 假]]]]]]]])` |
| :--- | :--- |
| **参数** | |
| | *   `$name` ( *mixed* ) - Cookie 名称或该函数可用的所有参数的关联数组
| | *   `$value` ( *string* ) - Cookie 值
| | *   `$expire` ( *int* ) - 到期前的秒数
| | *   `$domain` ( *string* ) - Cookie 域（通常：.yourdomain.com）
| | *   `$path` ( *string* ) - Cookie 路径
| | *   `$prefix` ( *string* ) - Cookie 名称前缀
| | *   `$secure` ( *bool* ) - 是否仅通过 HTTPS 发送 cookie
| | *   `$httponly` ( *bool* ) - 是否对 JavaScript 隐藏 cookie
| **返回类型** | 空白 |

在 `set_cookie()` 函数中，我们可以使用两种方式传递所有值。第一种方式只能传递数组，第二种方式也可以传递单个参数。

## get_cookie()

| **句法** | `get_cookie($index [, $xss_clean = NULL ])` |
| :--- | :--- |
| **参数** | |
| | *   `$index` ( *string* ) - Cookie 名称
| | *   `$xss_clean` ( *bool* ) - 是否对返回值应用 XSS 过滤
| **返回** | cookie 值，如果未找到则为 NULL |
| **返回类型** | 混合的 |

`get_cookie()` 函数用于获取已使用 `set_cookie()` 函数设置的 cookie。

## delete_cookie()

| **句法** | `delete_cookie($name [, $domain = '' [, $path = '/' [, $prefix = '' ]]])` |
| :--- | :--- |
| **参数** | |
| | *   `$name` ( *string* ) - Cookie 名称
| | *   `$domain` ( *string* ) - Cookie 域（通常：.yourdomain.com）
| | *   `$path` ( *string* ) - Cookie 路径
| | *   `$prefix` ( *string* ) - Cookie 名称前缀
| **返回类型** | 空白 |

`delete_cookie()` 函数用于删除 cookie。

## 例子

创建一个名为 `Cookie_controller.php` 的控制器并将其保存在 `application/controller/Cookie_controller.php`。

```php
<?php 
   class Cookie_controller extends CI_Controller {

function __construct() { 
         parent::__construct(); 
         $this->load->helper(array('cookie', 'url')); 
      }

public function index() { 
         set_cookie('cookie_name','cookie_value','3600'); 
         $this->load->view('Cookie_view'); 
      }

public function display_cookie() { 
         echo get_cookie('cookie_name'); 
         $this->load->view('Cookie_view');
      }

public function deletecookie() { 
         delete_cookie('cookie_name'); 
         redirect('cookie/display'); 
      }

} 
?>
```

创建一个名为 `Cookie_view.php` 的视图文件并将其保存在 `application/views/Cookie_view.php`。

```html
<!DOCTYPE html> 
<html lang = "en">

<head> 
      <meta charset = "utf-8"> 
      <title>CodeIgniter View Example</title> 
   </head>

<body> 
      <a href = 'display'>Click Here</a> to view the cookie.<br> 
      <a href = 'delete'>Click Here</a> to delete the cookie. 
   </body>

</html>
```

更改 `application/config/routes.php` 中的 `routes.php` 文件以添加上述控制器的路由，并在文件末尾添加以下行。

```php
$route['cookie'] = "Cookie_controller"; 
$route['cookie/display'] = "Cookie_controller/display_cookie"; 
$route['cookie/delete'] = "Cookie_controller/deletecookie";
```

之后，您可以在浏览器中执行以下 URL 来执行示例。

```
http://yoursite.com/index.php/cookie
```

它将产生如下屏幕截图所示的输出。

![cookie_管理](img/8cc76c67e099efb78fa636c6ecca6fd7.png)