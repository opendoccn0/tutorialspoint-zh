# CodeIgniter - 添加 JS 和 CSS

* * *

在 CodeIgniter 中添加 JavaScript 和 CSS（层叠样式表）文件非常简单。您必须在根目录中创建 JS 和 CSS 文件夹，并复制 JS 文件夹中的所有 .js 文件和 CSS 文件夹中的 .css 文件，如图所示。

![添加 JS 和 CSS](img/bd6150502324ad694b07a14d9ba9d470.png)

例如，假设您创建了一个 JavaScript 文件**example.js**和一个 CSS 文件**style.css**。现在，要将这些文件添加到您的视图中，请在控制器中加载 URL 帮助程序，如下所示。

```
$this->load->helper('url');

```

在控制器中加载 URL 帮助程序后，只需在视图文件中添加以下给定的行，即可在视图中加载 example.js 和 style.css 文件，如下所示。

```
<link rel = "stylesheet" type = "text/css" 
   href = "<?php echo base_url(); ?>css/style.css">

<script type = 'text/javascript' src = "<?php echo base_url(); 
   ?>js/sample.js"></script>

```

## 例子

创建一个名为**Test.php**的控制器并将其保存在**application/controller/Test.php中**

```
<?php 
   class Test extends CI_Controller {

      public function index() { 
         $this->load->helper('url'); 
         $this->load->view('test'); 
      } 
   } 
?>

```

**创建一个名为test.php**的视图文件并将其保存在**application/views/test.php**

```
<!DOCTYPE html> 
<html lang = "en">

   <head> 
      <meta charset = "utf-8"> 
      <title>CodeIgniter View Example</title> 
      <link rel = "stylesheet" type = "text/css" 
         href = "<?php echo base_url(); ?>css/style.css"> 
      <script type = 'text/javascript' src = "<?php echo base_url(); 
         ?>js/sample.js"></script> 
   </head>

   <body> 
      <a href = 'javascript:test()'>Click Here</a> to execute the javascript function. 
   </body>

</html>

```

创建一个名为**style.css**的 CSS 文件并将其保存在**css/style.css**

```
body { 
   background:#000; 
   color:#FFF; 
}

```

创建一个名为**sample.js的**JS文件并将其保存在**js/sample.js**

```
function test() { 
   alert('test'); 
}

```

更改**application/config/routes.php中的****routes.php**文件以添加上述控制器的路由，并在文件末尾添加以下行。

 **```
$route['profiler'] = "Profiler_controller"; 
$route['profiler/disable'] = "Profiler_controller/disable"

```

在浏览器中使用以下 URL 来执行上述示例。

```
http://yoursite.com/index.php/test

```**