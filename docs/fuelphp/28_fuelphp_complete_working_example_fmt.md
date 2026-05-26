# FuelPHP - 完整的工作示例

在本章中，我们将学习如何在 FuelPHP 中创建一个完整的基于 MVC 的 BookStore 应用程序。

## 第 1 步：创建项目

使用以下命令在 FuelPHP 中创建一个名为“BookStore”的新项目。

```
oil create bookstore
```

## 第 2 步：创建布局

为我们的应用程序创建一个新布局。在`fuel/app/views/layout.php`位置创建一个文件`layout.php`。代码如下：

### 燃料/应用程序/视图/layout.php

```
<!DOCTYPE html> 
<html lang = "en"> 
   <head> 
      <meta charset = "utf-8"> 
      <meta http-equiv = "X-UA-Compatible" content = "IE = edge"> 
      <meta name = "viewport" content = "width = device-width, initial-scale = 1">  
      <title><?php echo $title; ?></title>  

      <!-- Bootstrap core CSS --> 
      <link href = "/assets/css/bootstrap.min.css" rel = "stylesheet">  
      <script src = "https://ajax.googleapis.com/ajax/libs/jquery/3.2.1/jquery.min.js">
      </script> 
      <script src = "/assets/js/bootstrap.min.js"></script> 
   </head>  

   <body> 
      <nav class = "navbar navbar-inverse navbar-fixed-top"> 
         <div class = "container"> 
            <div class = "navbar-header">

               <button type = "button" class = "navbar-toggle collapsed" 
                  datatoggle = "collapse" data-target = "#navbar" 
                  aria-expanded = "false" ariacontrols = "navbar"> 
                  <span class=  "sr-only">Toggle navigation</span> 
                  <span class = "icon-bar"></span> 
                  <span class = "icon-bar"></span> 
                  <span class = "icon-bar"></span> 
               </button> 
               <a class = "navbar-brand" href = "#">FuelPHP Sample</a> 
            </div> 

            <div id = "navbar" class = "collapse navbar-collapse"> 
               <ul class = "nav navbar-nav"> 
                  <li class = "active"><a href = "/book/index">Home</a></li> 
                  <li><a href = "/book/add">Add book</a></li> 
               </ul> 
            </div><!--/.nav-collapse --> 
         </div> 
      </nav>  

      <div class = "container"> 
         <div class = "starter-template" style = "padding: 50px 0 0 0;"> 
            <?php echo $content; ?> 
         </div> 

      </div><!-- /.container --> 
   </body>

</html>
```

在这里，我们使用引导模板。FuelPHP 对引导模板具有一流的支持。我们创建了两个变量：`$title`和`$content`。`$title`用于指定当前页面的标题，`$content`用于指定当前页面的详细信息。

## 第 3 步：创建控制器

创建一个新的控制器`Controller_Book`来显示、添加、编辑和删除书籍。创建一个新文件`Fuel/app/classes/controller/book.php`并放置以下代码。

### 燃料/应用程序/类/控制器/book.php

```
<?php  
   class Controller_Book extends Controller_Template {
      public $template = 'layout'; 
      public function action_index() { 

         // Create the view object 
         $view = View::forge('book/index');  

         // set the template variables 
         $this->template->title = "Book index page"; 
         $this->template->content = $view; 
      } 
   }
```

这里，我们通过继承模板控制器创建了书籍控制器，并将默认模板设置为`fuel/app/views/layout.php`。

## 第四步：创建索引视图

创建一个文件夹，预订在`fuel/app/views`文件夹下的`views`目录中。然后，在`book`文件夹中创建一个文件`index.php`并添加以下代码：

### 燃料/应用程序/视图/index.php

```
<h3>index page</h3>
```

到目前为止，我们已经创建了一个基本的图书控制器。

## 步骤5：修改默认路由

更新默认路由以将应用程序的主页设置为预订控制器。打开默认路由配置文件`fuel/app/config/routes.php`并进行如下更改。

### 燃料/应用程序/配置/routes.php

```
<?php 
   return array ( 
      '_root_'  => 'book/index',  // The default route 
      '_404_'   => 'welcome/404', // The main 404 route 

      'hello(/:name)?' => array('welcome/hello', 'name' => 'hello'), 
   );
```

现在，请求 URL `http://localhost:8080/` 将返回图书控制器的索引页面，如下所示：

![返回索引页](img/72cd6879428e2e2aed81d39c693f7fd5.png)

## 第6步：创建数据库

使用以下命令在 MySQL 服务器中创建一个新数据库：

```
create database tutorialspoint_bookdb
```

然后，使用以下命令在数据库中创建一个表：

```
CREATE TABLE book ( 
   id INT PRIMARY KEY AUTO_INCREMENT, 
   title VARCHAR(80) NOT NULL, 
   author VARCHAR(80) NOT NULL, 
   price DECIMAL(10, 2) NOT NULL 
);
```

使用以下 SQL 语句将一些示例记录插入表中。

```
INSERT 
INTO 
   book(title, 
   author, 
   price) 
VALUES( 
   'The C Programming Language', 
   'Dennie Ritchie', 
   25.00 
),( 
   'The C++ Programming Language', 
   'Bjarne Stroustrup', 
   80.00
),( 
   'C Primer Plus (5th Edition)', 
   'Stephen Prata', 
   45.00 
),('Modern PHP', 'Josh Lockhart', 10.00),( 
   'Learning PHP, MySQL & JavaScript, 4th Edition', 
   'Robin Nixon', 
   30.00 
)
```

## 第7步：配置数据库

使用位于`fuel/app/config`的数据库配置文件`db.php`配置数据库。

### 燃料/应用程序/配置/db.php

```
<?php  
   return array ( 
      'development' => array ( 
         'type'           => 'mysqli', 
         'connection'     => array ( 
            'hostname'       => 'localhost', 
            'port'           => '3306', 
            'database'       => 'tutorialspoint_bookdb', 
            'username'       => 'root', 
            'password'       => 'password', 
            'persistent'     => false, 
            'compress'       => false, 
         ), 
         'identifier'     => '`', 
         'table_prefix'   => '', 
         'charset'        => 'utf8', 
         'enable_cache'   => true, 
         'profiling'      => false, 
         'readonly'       => false, 
      ),
      'production' => array ( 
         'type'           => 'mysqli', 
         'connection'     => array ( 
            'hostname'       => 'localhost', 
            'port'           => '3306', 
            'database'       => 'tutorialspoint_bookdb', 
            'username'       => 'root', 
            'password'       => 'password', 
            'persistent'     => false, 
            'compress'       => false, 
         ), 
         'identifier'     => '`', 
         'table_prefix'   => '', 
         'charset'        => 'utf8', 
         'enable_cache'   => true, 
         'profiling'      => false, 
         'readonly'       => false, 
      ), 
   );
```

## 第8步：包含Orm包

更新主配置文件以包含 ORM 包。它位于`fuel/app/config/`。

### 燃料/应用程序/配置/config.php

```
'always_load' => array ( 
   'packages' => array ( 
      'orm' 
   ), 
),
```

## 第 9 步：创建模型

在位于`fuel/app/classes/model`的`book.php`中创建一个书籍模型。它的定义如下：

### 燃料/应用程序/类/模型/book.php

```
<?php  
   class Model_Book extends Orm\Model { 
      protected static $_connection = 'production'; 
      protected static $_table_name = 'book'; 
      protected static $_primary_key = array('id'); 

      protected static $_properties = array ( 
         'id',  
         'title' => array ( 
            'data_type' => 'varchar', 
            'label' => 'Book title', 
            'validation' => array ( 
               'required',  
               'min_length' => array(3),  
               'max_length' => array(80) 
            ), 

            'form' => array ( 
               'type' => 'text' 
            ), 
         ),  
         'author' => array ( 
            'data_type' => 'varchar', 
            'label' => 'Book author', 
            'validation' => array ( 
               'required', 
            ), 
            'form' => array ( 
               'type' => 'text' 
            ), 
         ),  
         'price' => array ( 
            'data_type' => 'decimal', 
            'label' => 'Book price', 
            'validation' => array ( 
               'required', 
            ), 
            'form' => array ( 
               'type' => 'text' 
            ), 
         ),  
      );  
      protected static $_observers = array('Orm\\Observer_Validation' => array ( 
         'events' => array('before_save') 
      )); 
   }
```

在这里，我们将数据库详细信息指定为模型的属性。它还具有验证详细信息。

## 第10步：展示书籍

更新图书控制器中的索引操作以列出数据库中的可用图书。

### 燃料/应用程序/类/控制器/book.php

```
<?php  
   class Controller_Book extends Controller_Template { 
      public $template = 'layout'; 
      public function action_index() { 

         // Create the view object 
         $view = View::forge('book/index');  

         // fetch the book from database and set it to the view 
         $books = Model_Book::find('all'); 
         $view->set('books', $books);  

         // set the template variables
         $this->template->title = "Book index page"; 
         $this->template->content = $view; 
      } 
   }
```

在这里，我们使用`orm`从数据库中获取书籍详细信息，然后将书籍详细信息传递给视图。

# 第11步：更新索引视图

更新位于`fuel/app/views/book`的视图文件`index.php`。完整的更新代码如下，

## 燃料/应用程序/视图/书/index.php

```
<table class = "table"> 
   <thead> 
      <tr> 
         <th>#</th> 
         <th>Title</th> 
         <th>Author</th> 
         <th>Price</th> 
         <th></th> 
      </tr> 
   </thead> 

   <tbody> 
      <?php 
         foreach($books as $book) {  
      ?> 

      <tr> 
         <td><?php echo $book['id']; ?></td> 
         <td><?php echo $book['title']; ?></td> 
         <td><?php echo $book['author']; ?></td> 
         <td><?php echo $book['price']; ?></td> 
         <td> 
            <a href = "/book/edit/<?php echo $book['id']; ?>">Edit</a> 
            <a href = "/book/delete/<?php echo $book['id']; ?>">Delete</a> 
         </td>
      </tr> 

      <?php 
      } 
      ?> 
   </tbody> 
</table> 
<ul>
</ul> 
```

现在，请求 URL `http://localhost:8080/` 将显示如下页面 -

![索引视图](img/d4ff217901c6d3753dd37c08bcc5f713.png)

# 第 12 步：创建添加图书的操作

创建将新书添加到书店的功能。在`book`控制器中创建一个新的`action`，`action_add`如下，

```
public function action_add() { 

   // create a new fieldset and add book model 
   $fieldset = Fieldset::forge('book')->add_model('Model_Book');  

   // get form from fieldset 
   $form = $fieldset->form();  

   // add submit button to the form 
   $form->add('Submit', '', array('type' => 'submit', 'value' => 'Submit'));

   // build the form  and set the current page as action  
   $formHtml = $fieldset->build(Uri::create('book/add'));  
   $view = View::forge('book/add'); 
   $view->set('form', $formHtml, false);  

   if (Input::param() != array()) { 
      try { 
         $book = Model_Book::forge(); 
         $book->title = Input::param('title'); 
         $book->author = Input::param('author'); 
         $book->price = Input::param('price'); 
         $book->save();  
         Response::redirect('book'); 
      } catch (Orm\ValidationFailed $e) { 
         $view->set('errors', $e->getMessage(), false); 
      } 
   }  
   $this->template->title = "Book add page";  
   $this->template->content = $view; } 
```

这里正在执行以下两个过程，

*   使用 `Fieldset` 方法和 `Book` 模型构建书籍表单以添加书籍。
*   当用户输入图书信息并提交回表单时，处理图书表单。可以通过检查任何提交的数据的`Input::param()`方法来找到它。处理表格涉及以下步骤 -
    *   收集书籍信息。
    *   验证图书信息。我们已经将验证设置为在`save`方法之前调用。如果验证失败，会抛出`Orm\ValidationFailed`异常。
    *   将图书信息存储到数据库中。
    *   成功时将用户重定向到索引页面。否则，请再次显示表单。

我们同时做这两件事，即在同一操作中显示表单并处理表单。当用户第一次调用该操作时，它将显示该表单。当用户输入图书信息并提交数据时，它将处理该表单。

# 第 13 步：创建添加图书操作的视图

创建添加图书操作的视图。创建一个新文件`fuel/app/views/book/add.php`并输入以下代码，

```
<style>  
   #form table { 
      width: 90%; 
   }  
   #form table tr { 
      width: 90% 
   }  
   #form table tr td { 
      width: 50% 
   }  
   #form input[type = text], select { 
      width: 100%; 
      padding: 12px 20px; 
      margin: 8px 0; 
      display: inline-block; 
      border: 1px solid #ccc; 
      border-radius: 4px; 
      box-sizing: border-box; 
   }  
   #form input[type = submit] { 
      width: 100%;
      background-color: #3c3c3c; 
      color: white; 
      padding: 14px 20px; 
      margin: 8px 0; 
      border: none; 
      border-radius: 4px; 
      cursor: pointer; 
   }  
   #form div { 
      border-radius: 5px; 
      background-color: #f2f2f2; 
      padding: 20px; 
   }  
</style>  

<div id = "form">  
   <h2>Book form</h2> 

   <?php   
      if(isset($errors)) { 
         echo $errors; 
      } 
      echo $form;  
   ?> 
</div> 
```

在这里，我们仅显示在操作方法中创建的表单。此外，我们还会显示错误（如果有）。

# 第 14 步：检查添加图书操作

请求 url `http://localhost:8080/book/add` 或单击添加图书导航链接，将显示如下形式，

## 形式

![更新视图](img/42b6a6a1513cebf57f92c0b5f197a770.png)

## 带有数据的表格

![表格与数据](img/c137150dcebf2d2909ce66f14110de2b.png)

输入图书信息并提交页面后，图书信息将被存储到数据库中，页面将重定向到索引页面，如下所示。

## 新增图书的图书列表

![图书清单](img/e4d9c23de59028de7f621694e59ac3d2.png)

# 第 15 步：创建编辑书籍的动作

创建编辑和更新现有图书信息的功能。在图书控制器中创建一个新操作`action_edit`，如下所示。

```
public function action_edit($id = false) { 
   if(!($book = Model_Book::find($id))) { 
      throw new HttpNotFoundException(); 
   }  

   // create a new fieldset and add book model 
   $fieldset = Fieldset::forge('book')->add_model('Model_Book'); 
   $fieldset->populate($book);  

   // get form from fieldset 
   $form = $fieldset->form();  

   // add submit button to the form
   $form->add('Submit', '', array('type' => 'submit', 'value' => 'Submit'));  

   // build the form  and set the current page as action  
   $formHtml = $fieldset->build(Uri::create('book/edit/' . $id));  
   $view = View::forge('book/add'); 
   $view->set('form', $formHtml, false);  

   if (Input::param() != array()) { 
      try { 
         $book->title = Input::param('title'); 
         $book->author = Input::param('author'); 
         $book->price = Input::param('price'); 
         $book->save(); 
         Response::redirect('book'); 
      } catch (Orm\ValidationFailed $e) { 
         $view->set('errors', $e->getMessage(), false); 
      } 
   }  
   $this->template->title = "Book edit page"; 
   $this->template->content = $view; 
}
```

它与添加操作类似，不同之处在于它在处理页面之前通过`id`搜索所请求的书籍。如果在数据库中找到任何书籍信息，它将继续并在表单中显示书籍信息。否则，它将抛出文件未找到异常并退出。

# 步骤 16：创建编辑操作的视图

创建编辑书籍操作的视图。在这里，我们使用与添加操作相同的视图。

# 步骤17：检查编辑簿动作。

单击图书列表页面中任意图书的编辑链接，将显示相应的图书表格，如下 -

## 包含书籍详细信息的表格

![表格册详细信息](img/923317e1759076db67bfefa29f011d58.png)

# 第 18 步：创建删除图书的操作

创建从书店删除书籍的功能。在`book`控制器中创建一个新动作`action_delete`，如下所示，

```
public function action_delete($id = null) { 
   if ( ! ($book = Model_Book::find($id))) { 
      throw new HttpNotFoundException(); 

   } else { 
      $book->delete(); 
   } 
   Response::redirect('book'); 
} 
```

在这里，我们使用提供的图书`id`检查数据库中是否存在图书。如果找到该书，则会将其删除并重定向到索引页面。否则，将显示页面未找到信息。

# 第19步：检查删除操作

通过单击图书列表页面中的删除链接来检查删除操作。它将删除所请求的书籍，然后再次重定向到索引页面。

最后，添加、编辑、删除、列出图书信息的所有功能就创建完成了。

与其他基于 MVC 的 PHP 框架相比，FuelPHP 简单、灵活、可扩展且易于配置。它提供了现代 MVC 框架的所有功能。它可以按原样使用，也可以完全更改以满足我们的需要。最重要的是，它是 Web 开发的绝佳选择。