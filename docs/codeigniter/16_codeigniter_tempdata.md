# CodeIgniter - 临时数据

* * *

**在某些情况下，如果您希望在某个特定时间段后删除存储在会话中的数据，可以使用 CodeIgniter 中的临时数据**功能来完成。

## 添加临时数据

要将数据添加为**tempdata**，我们必须使用**mark_as_tempdata()**函数。该函数需要两个参数项或要存储为**临时数据的**项，这些项的过期时间如下所示。

```
// 'item' will be erased after 300 seconds(5 minutes) 
$this->session->mark_as_temp('item',300);

```

您还可以传递一个数组来存储多个数据。下面存储的所有项目将在 300 秒后过期。

```
$this->session->mark_as_temp(array('item','item2'),300);

```

您还可以为每个项目设置不同的过期时间，如下所示。

```
// 'item' will be erased after 300 seconds, while 'item2' 
// will do so after only 240 seconds 

$this->session->mark_as_temp(array( 
   'item'=>300, 
   'item2'=>240 
));

```

## 检索临时数据

**我们可以使用tempdata()**函数检索临时数据。此函数可确保您仅获取临时数据，而不获取任何其他数据。查看下面给出的示例以了解如何检索临时数据。**tempdata()**函数将采用要获取的项目的一个参数。

```
$this->session->tempdata('item');

```

如果省略该参数，则可以检索所有现有的临时数据。

## 删除临时数据

**Tempdata 在过期时间后会自动删除，但如果您想在此之前删除 tempdata，则可以使用unset_tempdata()**函数执行如下所示的操作，该函数采用要删除的项目的一个参数。

```
$this->session->unset_tempdata('item');

```

### 例子

**创建一个名为Tempdata_controller.php 的**类并将其保存在**application/controller/Tempdata_controller.php**中。

```
<?php 
   class Tempdata_controller extends CI_Controller {

      public function index() { 
         $this->load->library('session'); 
         $this->load->view('tempdata_view'); 
      } 

      public function add() { 
         $this->load->library('session'); 
         $this->load->helper('url'); 

         //tempdata will be removed after 5 seconds 
         $this->session->set_tempdata('item','item-value',5); 

         redirect('tempdata'); 
      } 
   } 
?>

```

**创建一个名为tempdata_view.php**的文件并将其保存在**application/views/tempdata_view.php中**

```
<!DOCTYPE html> 
<html lang = "en">

   <head> 
      <meta charset = "utf-8"> 
      <title>CodeIgniter Tempdata Example</title> 
   </head>

   <body> 
      Temp Data Example 
      <h2><?php echo $this->session->tempdata('item'); ?></h2>
      <a href = 'tempdata/add'>Click Here</a> to add temp data. 
   </body>

</html>

```

**在 application/config/routes.php 中的paths.php**文件中进行更改，并在文件末尾添加以下行。

```
$route['tempdata'] = "Tempdata_controller"; 
$route['tempdata/add'] = "Tempdata_controller/add";

```

通过访问以下链接来执行上述示例。将 yoursite.com 替换为您网站的 URL。

```
http://yoursite.com/index.php/tempdata

```

访问上述 URL 后，您将看到如下所示的屏幕。

![临时数据](img/e5feacb8ab649810d6aeb8cddf4e1cc0.png)

单击**“Click Here”**链接，您将看到如下所示的屏幕。

在此屏幕中，您将看到临时数据变量的值。五秒后再次刷新同一页面，因为我们已将临时数据设置为五秒，您将看到如上所示的屏幕，并且临时数据变量将在五秒后自动删除。如果您在 5 秒之前刷新同一页面，则临时数据不会被删除，因为该时间段尚未结束。

![添加临时数据](img/c15379a3582888174f8f42a31c5f219b.png)

## 销毁会话

在 PHP 中，我们使用**session_destroy()**函数来销毁会话，在 CodeIgniter 中我们可以销毁该函数，如下所示。

```
$this->session->sess_destroy();

```

调用此函数后，所有会话数据（包括**flashdata**和**tempdata）**将被永久删除且无法恢复。