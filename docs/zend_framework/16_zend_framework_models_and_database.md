# Zend 框架 - 模型和数据库

* * *

在本章中，我们将讨论 Zend Framework 的各种模型和数据库。

## Zend 框架中的模型

模型定义应用程序的逻辑数据表示。例如，在购物车应用程序中 - 产品、客户、购物车和订单都是模型。它们定义了它所拥有的实体的属性。模型的一些概念如下 -

*   控制器与模型通信并要求它们检索所需的信息。然后，检索到的信息由控制器传递到视图。最后，View 会将模型渲染为用户可使用的演示数据。

*   模型直接与视图交互的情况很少见，但有时可能会发生。

*   模型可以相互交谈，但不是独立的。他们彼此之间有关系。这些关系使控制器能够更容易、更快速地获取信息，因为它不必与不同的模型交互；模型可以自己做到这一点。

让我们看一个简单的模型**——MyModel**

```
<?php  
namespace Tutorial\Model;  
class Book { 
   public $id; 
   public $author; 
   public $title; 
}

```

## Zend 框架中的数据库

Zend 框架提供了一个简单且功能丰富的类 Zend\Db\TableGateway\TableGateway 来查找、插入、更新和删除数据库表中的数据。

让我们通过以下步骤看看如何在Zend框架中通过PHP的PDO驱动连接**MySqlservice 。**

### 第1步：在MySQL中创建数据库

在本地MySQL服务器中创建数据库**教程。**我们可以使用**phpmyadmin**或任何其他 MySQL GUI 工具来实现此目的。让我们在命令提示符下使用**MySQL 客户端。**连接到 mysql 服务器并运行以下命令来创建**教程**数据库。

```
create database tutorials

```

### 第 2 步：在教程数据库中创建表

现在让我们使用以下 SQL 命令在**教程数据库中创建数据库****书籍。**

 **```
use tutorials;  
CREATE TABLE book ( 
   id int(11) NOT NULL auto_increment, 
   author varchar(100) NOT NULL, 
   title varchar(100) NOT NULL, 
   PRIMARY KEY (id) 
);

```

### 步骤3：在book表中填充数据

使用示例数据填充**book表。**使用以下 SQL 命令。

```
INSERT INTO book (author, title) VALUES ('Dennis Ritchie', 'C Programming'); 
INSERT INTO book (author, title) VALUES ('James gosling', 'Java Programming'); 
INSERT INTO book (author, title) VALUES ('Rasmus Lerdorf', 'Programming PHP');

```

### 步骤 4：更新数据库连接

使用必要的数据库驱动器信息更新全局配置文件 - myapp/config/autoload/global.php。

```
<?php 
return array( 
   'db' => array( 
      'driver' => 'Pdo', 
      'dsn' => 'mysql:dbname = tutorials;host = localhost', 
      'driver_options' => array( 
         PDO::MYSQL_ATTR_INIT_COMMAND => 'SET NAMES \'UTF8\'' 
      ), 
   ), 
   'service_manager' => array( 
      'factories' => array(  
         'Zend\Db\Adapter\Adapter' => 'Zend\Db\Adapter\AdapterServiceFactory', 
      ), 
   ), 
);

```

### 第 5 步：更新数据库凭据

更新本地配置文件（myapp/config/autoload/local.php）中的数据库凭据。这样，我们就可以将本地和实时数据库连接凭据分开。

```
<?php 
return array( 
   'db' => array( 
      'username' => '<user_name>', 
      'password' => '<password>', 
   ), 
); 

```

### 第6步：为书籍创建模型

让我们在模块**src**目录中创建一个模型**Book**。通常，模型分组在模型文件夹下 - /myapp/module/Tutorial/src/Model/Book.php。

 **```
<?php  
namespace Tutorial\Model;  
class Book { 
   public $id; 
   public $author; 
   public $title; 
}

```

### 第7步：在书籍模型中实现exchangeArray

TableGateway通过**ExchangeArray函数与****模型**交互。ExchangeArray 函数的标准参数是存储为 PHP 数组的数据库结果集。使用**ExchangeArrayfunction**，模型的属性可以轻松地与相应的数据库表同步。

 ****更新模型，**预订**如下所示 -

```
<?php  
namespace Tutorial\Model;  
class Book { 
   public $id; 
   public $author; 
   public $title;  
   public function exchangeArray($data) { 
      $this->id = (!empty($data['id'])) ? $data['id'] : null; 
      $this->Author = (!empty($data['author'])) ? $data['author'] : null; 
      $this->Title = (!empty($data['title'])) ? $data['title'] : null; 
   } 
}

```

### 步骤8：使用TableGateway取书

**创建一个BookTable**类来从数据库中获取书籍信息。**在Model**文件夹本身中创建类 BookTable 。

```
<?php  
namespace Tutorial\Model;  
use Zend\Db\TableGateway\TableGatewayInterface;  
class BookTable {
   protected $tableGateway; 
   public function __construct(TableGatewayInterface $tableGateway) { 
      $this->tableGateway = $tableGateway; 
   }  
   public function fetchAll() { 
      $resultSet = $this->tableGateway->select(); 
      return $resultSet; 
   } 
}

```

我们使用TableGateway 类的**select()**方法从数据库中获取书籍信息。但是，我们没有在代码中使用任何对表-**书的引用。**TableGateway 本质上是通用的，它可以通过使用某些配置从任何表中获取数据。通常，这些配置是在**module.config.php**文件中完成的，我们将在后续步骤中讨论该文件。

### 第9步：配置BookTable类

使用**getServiceConfig()**方法更新教程模块**Module.php**。

 **```
<?php
namespace Tutorial;
use Zend\Db\Adapter\AdapterInterface;
use Zend\Db\ResultSet\ResultSet;
use Zend\Db\TableGateway\TableGateway;
use Zend\ModuleManager\Feature\ConfigProviderInterface;

class Module implements ConfigProviderInterface {

   public function getConfig() {
      return include __DIR__ . '/../config/module.config.php';
   }
   public function getServiceConfig() {
      return [
         'factories' => [
            Model\BookTable::class => function ($container) {
               $tableGateway = $container->get(Model\BookTableGateway::class);
               $table = new Model\BookTable($tableGateway);
               return $table;
            },
            Model\BookTableGateway::class => function ($container) {
               $dbAdapter = $container->get(AdapterInterface::class);
               $resultSetPrototype = new ResultSet();
               $resultSetPrototype->setArrayObjectPrototype(new Model\Book());
               return new TableGateway('book', $dbAdapter, null, $resultSetPrototype);
            },
         ],
      ];
   }
}

```

在这里，我们使用服务管理器注册了**BookTable类。**BookTable类用于获取书籍信息，通过注册它，我们可以在需要的地方访问它。由于注册的服务是共享的，因此它们可以提高性能，减少内存消耗等。

另一项 Model\BookTableGateway::class 是专门用于**Book模型的 TableGateway 对象，并且是****BookTable**的依赖项。

### 第10步：更新TutorialController配置

我们需要教程控制器中的**BookTable**服务来获取书籍信息。要获取 BookTable 服务，请将其注册为 TutorialController 中的构造函数依赖项。

当控制器本身处于初始化阶段时，此构造函数依赖项有助于获取 BookTable 服务。**更新教程模块配置module.config.php**的控制器部分，如下所示。

```
'controllers' => [ 
   'factories' => [ 
      Controller\TutorialController::class => function($container) { 
         return new Controller\TutorialController( 
            $container->get(Model\BookTable::class) 
         ); 
      }, 
   ], 
],

```

### 第11步：更新教程控制器

这是通过遵循以下三个步骤来完成的。

*   添加以*BookTable*作为参数的构造函数。

```
private $table;
public function __construct(BookTable $table) { 
   $this->table = $table; 
}

```

*   使用**BookTable 的 fetchAll()**方法获取书籍信息并将其注册到视图中。

```
public function indexAction() { 
   $view = new ViewModel([ 
      'data' => $this->table->fetchAll(), 
   ]);  
   return $view; 
}

```

*   在视图脚本中显示书籍信息。

```
<table class = "table"> 
   <tr> 
      <th>Author</th> 
      <th>Title</th> 
      <th> </th> 
   </tr> 
   <?php foreach ($data as $sampledata) : ?> 
   <tr> 
      <td><?php echo $this->escapeHtml($data->author);?></td>  
      <td><?php echo $this->escapeHtml($data->title);?></td> 
   </tr> 
   <?php endforeach ?> 
</table>

```

### 第 12 步：运行应用程序

通过运行检查应用程序 - **http://localhost:8080/tutorial**。

![运行应用程序](img/9ed8098b6a430ccd22bd8d5da4d8db25.png)**********