# FuelPHP - 表单编程

FuelPHP 提供了三个类，`Form`、`Fieldset`和`Input`来执行 Form 编程。

*   `Form`类提供了创建所有 HTML 表单元素的选项。
*   `Fieldset`类提供了通过更高级别的方法创建 html 元素的选项，集成了模型和验证。
*   `Input`类提供了一个选项来解析通过 html 表单提交的数据以及 http 参数、服务器变量和用户代理。

在本章中，让我们学习 FuelPHP 中的**表单编程**。

## Form

如前所述，`Form`类提供了创建 html 表单元素的方法，重要方法如下 -

### open()

`open()`用于创建一个新表单。它提供以下两个参数 -

*   `$attributes` - 表单标签的属性作为数组或只是操作 URL 作为字符串。
*   `$hidden` - 隐藏字段名称及其值的数组。

```php
echo Form::open('/employee/add'); 
echo Form::open(array('action' => '/employee/add', 'method' => 'post'));
```

### close()

`close()`只是关闭表单。

```php
echo Form::close();
```

### input()

`input()`创建 html 输入元素。它有以下三个参数，

*   `$field` - 输入元素的名称
*   `$value` - 输入元素的值
*   `$attributes` - 输入元素的属性作为数组

```php
echo Form::input('name', 'jon', array('style' => 'border: 20px;'));
```

### label

`label`创建 html 标签元素。它有以下三个参数，

*   `$label` - 要显示的标签
*   `$id` - 关联的表单元素 id
*   `$attributes` - 标签元素的属性作为数组

```php
echo Form::label('Employee Name', 'employee_name');
```

### hide

`hide`与`input`方法类似，只不过它将输入元素的类型设置为隐藏。

### password

`password`与`input`方法类似，只不过它将输入元素的类型设置为密码。

### radio

`radio`与`input`方法类似，只不过它将输入元素的类型设置为 radio。它有以下四个参数，

*   `$field` - 输入元素的名称
*   `$value` - 输入元素的值
*   `$checked` - 是否检查该项目（true / false）
*   `$attributes` - 输入元素的属性作为数组

```php
echo Form::label('Male', 'gender'); 
echo Form::radio('gender', 'Male', true); 
echo Form::label('Female', 'gender'); 
echo Form::radio('gender', 'Female');
```

### checkbox

`checkbox`与`input`方法类似，只不过它将输入元素的类型设置为 checkbox。它有以下四个参数，

*   `$field` - 输入元素的名称
*   `$value` - 输入元素的值
*   `$checked` - 是否检查该项目（true / false）
*   `$attributes` - 输入元素的属性作为数组

```php
echo Form::label('Male', 'gender'); 
echo Form::checkbox('gender', 'Male', true);
echo Form::label('Female', 'gender'); 
echo Form::checkbox('gender', 'Female');
```

### file

`file`与`input`方法类似，只不过它将输入元素的类型设置为 file。

### textarea

`textarea`创建 html textarea 元素。它有以下三个参数，

*   `$field` - 文本区域元素的名称
*   `$value` - 文本区域元素的值
*   `$attributes` - textarea 元素的属性作为数组

```php
echo Form::textarea ('description', 'original data (value)', array ('rows' => 6, 
      'cols' => 8));
```

### select

`select`创建一个 HTML select 元素。它有以下四个参数 -

*   `$field` - 选择元素的名称
*   `$values` - 初始选择值
*   `$options` - 选项作为数组。可以使用嵌套数组对选项进行分组
*   `$attributes` - 输入元素的属性作为数组

```php
echo Form::select ( 
   'country',  
   'none',  
   array ( 
      'none'  => 'None', 
      'asia'  => array ( 
         'in' > 'India', 
         'cn' => 'China' 
      ), 
      'us' => 'United States' 
   ) 
);
```

### submit

`submit`与`input`方法类似，只不过它设置要提交的输入元素的类型。

### button

`button`创建 html 按钮元素。它有以下三个参数，

*   `$field` - 按钮元素的名称
*   `$value` - 按钮元素的值
*   `$attributes` - 按钮元素的属性作为数组

```php
echo Form::button('emp_submit', 'Submit');
```

### reset

`reset`与`input`方法类似，只不过它设置要重置的输入元素的类型。

### fieldset_open

`fieldset_open`创建 html 字段集和图例元素。它有以下两个参数 -

*   `$attributes` - 字段集元素的属性作为数组
*   `$legend` - 要创建的图例的名称

```php
// returns <fieldset class = "example-class" id = "example-id">
<legend>
   Custom Legend
</legend> 

echo Form::fieldset_open (array (
   'class'  => 'example-class', 
   'id'     => 'exampleid', 
   'legend' => 'Custom Legend'
));
```

### fieldset_close

`fieldset_close`创建 HTML 字段集关闭标记。

```php
// returns </fieldset> 
echo Form::fieldset_close();
```

## Input 类

`Input`类提供了读取所有请求数据以及表单详细信息的方法。一些重要的方法如下 -

### uri

`uri`返回请求的当前 URI

```php
// request: http://localhost:8080/employee/welcome  
echo Input::uri(); // return /employee/welcome
```

### method

`method`返回请求中使用的 HTTP 方法

```php
echo Input::method() // "POST"
```

### get

`get`允许读取 `$_GET` 变量。它有以下两个参数，

*   `$index` - `$_GET` 数组的索引
*   `$default` - 如果未找到索引，则使用默认值。

```php
echo Input::get('age', '20'); // returns $_GET['age']
```

### post

`post`可以读取 `$_POST` 变量。它有以下两个参数，

*   `$index` - `$_POST` 数组的索引
*   `$default` - 默认值，如果未找到索引

```php
echo Input::post('age', '20'); // returns $_POST['age']
```

### param

`param`允许从 `$_GET`、`$_POST`、`$_PUT` 或 `$_DELETE` 变量中获取项目。它有以下两个参数，

*   `$index` - 数组的索引
*   `$default` - 默认值，如果未找到索引

如果不指定参数，则返回所有项目。

```php
echo Input::param('age', '20'); // returns $_POST['age']
```

### file

`file`允许读取 `$_FILE` 变量。它有以下两个参数，

*   `$index` - `$_POST` 数组的索引
*   `$default` - 默认值，如果未找到索引

```php
echo Input::file();
```

### is_ajax

如果请求是通过 AJAX 发出的，`is_ajax`返回 true。

```php
echo Input::is_ajax() // return false
```

### protocol

`protocol`返回请求中使用的 HTTP 协议。

```php
echo Input::protocol() // returns "HTTP"
```

### ip

`ip`返回发出请求的 IP 地址。

```php
echo Input::ip() // returns "84.45.34.24" (Public IP Address)
```

### real_ip

`real_ip`尝试返回发出请求的真实 IP 地址（如果客户端位于代理后面）。

```php
echo Input::real_ip() // returns "10.76.12.1" (local private IP Address)
```

### server

`server`允许读取 `$_SERVER` 变量。它有以下两个参数，

*   `$index` - `$_POST` 数组的索引
*   `$default` - 如果未找到索引，则使用默认值。

```php
echo Input::server('HTTP_HOST'); // returns localhost:8080
```

### referrer

`referrer`从 `$_SERVER` 变量返回引用者。这是获取当前请求的 http referrer 的快捷方法。

### user_agent

`user_agent`从 `$_SERVER` 变量返回用户代理。这是获取当前请求的 http 用户代理的快捷方法。

### query_string

`query_string`从 `$_SERVER` 变量返回查询字符串。这是获取当前请求的查询字符串的快捷方法。

### headers

`headers`返回特定或所有标头。它有以下两个参数 -

*   `$index` - HTTP 标头的名称
*   `$default` - 如果未找到索引，则使用默认值。

```php
echo Input::headers('Content-Type'); // returns "text/html"
```

### extension

`extension`返回当前请求的 URI 扩展名。

```php
// Example URL: http://localhost/test/ 
echo Input::extension();  // NULL  

// Example URL: http://localhost/test.html 
echo Input::extension();  // 'html'
```

## 工作示例

让我们创建一个简单的表单来使用 `Form` 和 `Input` 类添加新员工。

### 创建表格

在员工控制器中创建新操作 `get_add`，如下所示。

```php
public function get_add() { 
   return Response::forge(View::forge('employee/add')); 
}
```

现在，添加操作视图，`fuel/app/views/employee/add.php`，如下所示。

```php
<!DOCTYPE html> 
<html lang = "en"> 
   <head> 
      <title>Employee :: add page</title> 
      <meta charset = "utf-8"> 
      <meta name = "viewport" content = "width = device-width, initial-scale = 1"> 
      <?php echo Asset::css('bootstrap.css'); ?> 
   </head>

   <body> 
      <div class = "container"> 
         <?php 
            echo Form::open(array('action' => 'employee/add', 'method' => 'post')); 
         ?>  

         <div class = "form-group"> 
            <?php 
               echo Form::label('Employee name:', 'name'); 
               echo Form::input('name', '', array('class' => 'form-control')); 
            ?> 
         </div> 

         <div class = "form-group"> 
            <?php 
               echo Form::label('Employee age:', 'age'); 
               echo Form::input('age', '', array('class' => 'form-control')); 
            ?> 
         </div> 

         <?php echo Form::button('frmbutton', 'Submit', array(
            'class' => 'btn btn-default')); 
         ?> 

         <?php 
            echo Form::close(); 
         ?> 
      </div> 
   </body> 

</html>
```

在这里，我们使用`bootstrap`来设计表单。FuelPHP 提供对引导组件的全面支持。现在，请求页面 http://localhost:8080/employee/add 将显示以下表单。

![表格设计](img/fb2866af4556de63a052931b940635a0.png)

### 流程表

创建新操作 `post_add` 来处理表单并将用户输入的员工数据添加到员工控制器的数据库中，如下所示。

```php
public function post_add() { 
   $name = Input::post('name'); 
   $age = Input::post('age'); 
   $model = new model_employee(); 
   $model->name = $name; 
   $model->age = $age; 
   $model->save();  
   Response::redirect('employee/list'); 
}
```

在这里，一旦用户输入的数据被保存到数据库中，我们就被重定向到员工列表页面。接下来，我们将创建员工列表页面。

### 列出员工

创建新操作 `action_list` 以列出数据库中的员工，如下所示。

```php
public function action_list() { 
   $data = array(); 
   $data['emps'] = model_employee::find('all');
   return Response::forge(view::forge('employee/list', $data)); 
}
```

为上述操作创建新视图 `fuel/app/views/employee/list`，如下所示。

```php
<ul> 
   <?php 
      foreach($emps as $emp) {  
   ?> 
   <li><?php echo $emp['name']; ?></li> 
   <?php 
   } 
   ?> 
</ul>
```

### 检查表格

现在，请求 URL http://localhost:8080/employee/add，输入一些员工数据（如下面的屏幕截图所示）并提交表单。

![员工资料](img/6f309bc043e29154020fd83487db9885.png)

然后，它显示数据库中可用的所有员工（包括新添加的员工），如下所示 -

![数据库](img/3217cba05d81d8eea7983c087a4ebd7b.png)