# CodeIgniter - 基准测试

* * *

## 设置基准点

如果您想测量执行一组行所花费的时间或内存使用情况，您可以使用 CodeIgniter 中的 Benchmarking 点来计算。CodeIgniter 中有一个单独的“ **Benchmarking** ”类用于此目的。

该类是自动加载的；您不必加载它。它可以在控制器、视图和模型类中的任何位置使用。您所要做的就是标记起点和终点，然后在这两个标记点之间执行**elapsed_time()**函数，您就可以获得执行该代码所需的时间，如下所示。

```
<?php 
   $this->benchmark->mark('code_start');

   // Some code happens here  

   $this->benchmark->mark('code_end');

   echo $this->benchmark->elapsed_time('code_start', 'code_end'); 
?>

```

要显示内存使用情况，请使用函数**memory_usage()**，如以下代码所示。

```
<?php 
   echo $this->benchmark->memory_usage(); 
?>

```

### 例子

**创建一个名为Profiler_controller.php**的控制器并将其保存在**application/controller/Profiler_controller.php中**

```
<?php 
   class Profiler_controller extends CI_Controller {

      public function index() {

         //enable profiler
         $this->output->enable_profiler(TRUE); 
         $this->load->view('test'); 
      } 

      public function disable() {

         //disable profiler 
         $this->output->enable_profiler(FALSE); 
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
   </head>

   <body> 
      CodeIgniter View Example 
   </body>

</html>

```

**更改application/config/routes.php**中的routes.php 文件以添加上述控制器的路由，并在文件末尾添加以下行。

```
$route['profiler'] = "Profiler_controller"; 
$route['profiler/disable'] = "Profiler_controller/disable"

```

之后，您可以在浏览器的地址栏中输入以下 URL 来执行示例。

```
http://yoursite.com/index.php/profiler

```

上面的 URL 将启用探查器，并将生成如下屏幕截图所示的输出。

![查看示例](img/0d1a891ce9df154f4651d252305d064b.png)

要禁用分析，请执行以下 URL。

```
http://yoursite.com/index.php/profiler/disable

```