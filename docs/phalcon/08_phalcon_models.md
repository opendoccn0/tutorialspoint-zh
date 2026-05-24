# Phalcon - 模型

* * *

MVC架构中的模型包含应用程序的逻辑。模型是与数据库交互的核心。它应该能够根据用户的请求管理记录的更新、删除、插入和获取。

为了理解 Phalcon PHP 框架中的模型交互，应遵循以下步骤。

**步骤 1** - 创建数据库。

对于任何**LAMP、WAMP、XAMPP**软件堆栈，借助**phpmyadmin**数据库工具创建数据库都非常容易。

以下是创建数据库的 SQL 查询。

```
create database <database-name> 

```

**步骤 2** - 在**phpmyadmin**部分中，单击“数据库”选项卡，提及数据库名称，然后单击“创建”按钮，如以下屏幕截图所示。

![phpmyadmin](img/c9140eb4536fb4b4944869e4e538d9f5.png)

**步骤 3** - 成功创建数据库后，创建一个表，该表将有助于其关联以在 Phalcon 框架中创建模型。

使用以下查询创建一个名为“users”的新表。

```
DROP TABLE IF EXISTS `users`;  

CREATE TABLE `users` ( 
   `id` int(11) NOT NULL AUTO_INCREMENT, 
   `name` varchar(25), 
   `emailid` varchar(50), 
   `contactNumber` number 
   PRIMARY KEY (`id`) 
) 
ENGINE = InnoDB DEFAULT CHARSET = utf8; 

```

创建表后，其结构如下图所示。

![表已创建](img/1a7d5986d83666d050493a13e0a98f6f.png)

**步骤 4** - 要创建与我们在上一步中创建的“用户”表关联的模型，请打开命令提示符实例。重定向到适当的项目路径很重要。在此之前，检查数据库配置是否正确设置至关重要，如下图所示。

![用户](img/45b9a6e90cf63e17529b262120f47e7a.png)

**步骤 5** - 使用以下命令在 Phalcon 框架中创建任何模型。

```
phalcon model <model-name> 

```

以下是执行上述命令的输出。

![结果](img/d0c2b9ade67e5062e30b5723d77e7a29.png)

这表明模型已经创建成功。

**步骤 6** - 成功创建的模型存在于模型文件夹中。使用以下路径查看模型的创建位置。

```
C:\xampp\htdocs\demo1\app\models 

```

**以下是Users.php**的完整代码。

```
<?php  

class Users extends \Phalcon\Mvc\Model {
   /**      
      *      
      * @var integer 
      * @Primary 
      * @Identity
      * @Column(type = "integer", length = 11, nullable = false)      
   */      

   public $id; 
   /**
      *
      * @var string
      * @Column(type = "string", length = 25, nullable = true)      
   */ 

   public $name; 
   /**
      *
      * @var string
      * @Column(type = "string", length = 50, nullable = true)
   */      

   public $emailid; 
   /**
      *
      * @var integer
      * @Column(type = "integer", length = 11, nullable = true)
   */      

   public $contactNumber; 
   /**
      * Returns table name mapped in the model.
      *
      * @return string
   */      

   public function getSource() {
      return 'users';
   }  
   /**
      * Allows to query a set of records that match the specified conditions
      *
      * @param mixed $parameters
      * @return Users[]
   */ 

   public static function find($parameters = null) { 
      return parent::find($parameters);
   }  
   /**
      * Allows to query the first record that match the specified conditions
      *
      * @param mixed $parameters
      * @return Users
   */   

   public static function findFirst($parameters = null) {
      return parent::findFirst($parameters);
   } 
}

```

**步骤 7** - 控制器与模型和视图交互以获得必要的输出。与模型一样，使用以下命令终端创建控制器。

```
Phalcon controller <controller-name> 

```

成功执行上述命令后，输出如下。

![成功执行](img/3199fce6f4d2b20679c5f62e73accc15.png)

**以下是UserController.php**的代码。

```
<?php  

class UsersController extends \Phalcon\Mvc\Controller { 
   public function indexAction() { 
      echo "Users Controller has been called"; 
   } 
}

```

如果我们点击以下 URL，将会显示输出 - **http://localhost/demo1/users**

![演示1窗口](img/4044f879a5db4479a95f554b2acea5b3.png)