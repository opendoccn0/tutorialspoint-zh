# Phalcon - 路由

* * *

路由器组件允许定义映射到应接收请求的控制器或处理程序的路由。路由器根据收到的信息解析 URI。

Web 应用程序中的每个路由器都有两种模式 -

*   MVC模式
*   仅匹配模式

第一种模式非常适合使用 MVC 应用程序。以下是在 Phalcon 中定义路由的语法。

```
$router = new Router();  

// Define a route 

$router->add( 
   "<URI-Name>", 
   [ 
      "controller" => "<controller-name>", 
      "action"     => "<action-name>", 
   ] 
);

```

## 例子

为了搜索类别，让我们在config文件夹的**routes.php**中创建一个路由。

![路线](img/491ef1fecd6fe253433d89a802cc0d94.png)

考虑创建一个路由，当我们调用**“UsersController”**时，该路由将调用登录方法。在这种情况下，建议创建一个映射给定 URL 的路由。

```
<?php  

$router = new Phalcon\Mvc\Router();  

$router->add('/login', array( 
   'controller' => 'users', 
   'action' => 'login', 
));

return $router; 

```

## 输出

该代码将产生以下输出 -

![输出代码](img/0ddb4f18621e057e93d9f36ee88f9e0f.png)