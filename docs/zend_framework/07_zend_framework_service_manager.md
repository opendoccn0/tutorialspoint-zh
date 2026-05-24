# Zend 框架 - 服务管理器

* * *

Zend Framework 包含一个强大的服务定位器模式实现，称为**zend-servicemanager**。Zend 框架广泛使用服务管理器来实现其所有功能。服务管理器为 Zend Framework 提供了高级抽象。它还与 Zend Framework 的所有其他组件完美集成。

## 安装服务管理器

可以使用**Composer**工具安装 Service Manager 组件。

```
composer require zendframework/zend-servicemanager

```

### 例子

首先，所有的服务都需要注册到服务管理器中。一旦服务注册到服务器管理系统中，就可以随时轻松访问。服务管理器提供了很多注册服务的选项。一个简单的例子如下 -

```
use Zend\ServiceManager\ServiceManager; 
use Zend\ServiceManager\Factory\InvokableFactory; 
use stdClass;  
$serviceManager = new ServiceManager([ 
   'factories' => [stdClass::class => InvokableFactory::class,], 
]);

```

上面的代码使用**Factory选项将****stdClass**注册到系统中。现在，我们可以随时使用服务管理器的**get()**方法获取 stdClass 的实例，如下所示。

 ****```
use Zend\ServiceManager\ServiceManager;  
$object = $serviceManager->get(stdClass::class);

```

get() 方法共享检索到的对象，因此多次调用 get() 方法返回的对象是同一个实例。为了每次获得不同的实例，服务管理器提供了另一种方法，即**build()**方法。

```
use Zend\ServiceManager\ServiceManager;  
$a = $serviceManager->build(stdClass::class); 
$b = $serviceManager->build(stdClass::class);

```

### 服务经理注册

服务管理器提供了一组注册组件的方法。一些最重要的方法如下 -

*   工厂方法
*   抽象工厂方法
*   初始化方法
*   委托者工厂方法

我们将在接下来的章节中详细讨论其中的每一个。

## 工厂方法

工厂基本上是任何可调用的或任何实现**FactoryInterface** (Zend\ServiceManager\Factory\FactoryInterface) 的类。

FactoryInterface 有一个方法 -

```
public function __invoke(ContainerInterface $container, $requestedName, array 
   $options = null)

```

FactoryInterface 的参数详细信息如下 -

*   **容器 (ContainerInterface)** - 它是 ServiceManager 的基本接口。它提供了获取其他服务的选项。

*   **requestName** - 这是服务名称。

*   **options** - 它提供了服务所需的附加选项。

让我们创建一个实现 FactoryInterface 的简单类，并看看如何注册该类。

### 类测试 - 要检索的对象

```
use stdClass;  
class Test { 
   public function __construct(stdClass $sc) { 
      // use $sc 
   } 
} 

```

Test类取决于 stdClass **。**

### Class TestFactory - 初始化测试对象的类

```
class TestFactory implements FactoryInterface { 
   public function __invoke(ContainerInterface $container, $requestedName, 
      array $options = null) { 
      $dep = $container->get(stdClass::class); 
      return new Test($dep); 
   } 
}

```

TestFactory 使用容器来检索 stdClass、创建 Test 类的实例并返回它。

### Zend框架的注册和使用

现在让我们了解如何注册和使用 Zend Framework。

```
serviceManager $sc = new ServiceManager([ 
   'factories' => [stdClass::class => InvokableFactory::class, 
      Test::class => TestFactory::class] 
]); 
$test = $sc->get(Test::class);

```

服务管理器提供了一个名为**InvokableFactory**的特殊工厂来检索任何没有依赖关系的类。例如，可以使用 InvokableFactory 配置**stdClass ，因为 stdClass 不依赖于任何其他类。**

```
serviceManager $sc = new ServiceManager([ 
   'factories' => [stdClass::class => InvokableFactory::class] 
]);  
$stdC = $sc->get(stdClass::class); 

```

**在不实现FactoryInterface**或使用**InvokableFactory 的情况**下检索对象的另一种方法是使用内联方法，如下所示。

```
$serviceManager = new ServiceManager([ 
   'factories' => [ 
      stdClass::class => InvokableFactory::class, 
      Test::class => function(ContainerInterface $container, $requestedName) { 
         $dep = $container->get(stdClass::class); 
         return new Test($dep); 
      }, 
   ], 
]);

```

## 抽象工厂方法

有时，我们可能需要创建对象，而我们只有在运行时才知道这些对象。这种情况可以使用**AbstractFactoryInterface**来处理，它派生自 FactoryInterface。

AbstractFactoryInterface 定义了一个方法来检查是否可以在请求的实例上创建对象。如果可以创建对象，它将使用FactoryInterface 的**__invoke 方法创建对象并返回它。**

AbstractFactoryInterface 的签名如下 -

```
public function canCreate(ContainerInterface $container, $requestedName) 

```

## 初始化方法

初始化方法是一个特殊选项，用于为已创建的服务注入额外的依赖项。它实现了**InitializerInterface**，唯一可用方法的签名如下 -

```
public function(ContainerInterface $container, $instance)  
function(ContainerInterface $container, $instance) { 
   if (! $instance instanceof EventManagerAwareInterface) { 
      return; 
   } 
   $instance->setEventManager($container->get(EventManager::class)); 
} 

```

在上面的示例中，该方法检查实例是否属于 EventManagerAwareInterface 类型。**如果它是EventManagerAwareInterface**类型，则设置事件管理器对象，否则不设置。由于该方法可能会也可能不会设置依赖关系，因此它不可靠并且会产生许多运行时问题。

## 委托工厂方法

**Zend Framework 通过DelegatorFactoryInterface**支持委托者模式。它可以用来装饰服务。

该函数的签名如下 -

```
public function __invoke(ContainerInterface $container, 
   $name, callable $callback, array $options = null 
); 

```

这里，**$callback**负责装饰服务实例。

### 懒惰服务

惰性服务是在创建时不会完全初始化的服务之一。它们只是被引用，并且仅在真正需要时才被初始化。最好的例子之一是数据库连接，但可能并非所有地方都需要它。它是一种昂贵的资源，并且创建过程非常耗时。Zend 框架提供了从**DelegatorFactoryInterface派生的****La​​zyServiceFactory**，它可以借助**Delegator**概念和第三方代理管理器（称为**ocramius 代理管理器）**来生成惰性服务。

 ******## 插件管理器

插件管理器扩展了服务管理器并提供了附加功能，例如实例验证。Zend Framework 广泛使用插件管理器。

例如，所有验证服务都位于**ValidationPluginManager**下。

## 配置选项

服务管理器提供了一些选项来扩展服务管理器的功能。它们是**共享的、共享的默认值**和**别名**。正如我们之前讨论的，默认情况下，检索到的对象在请求的对象之间共享，我们可以使用**build()**方法来获取不同的对象。我们还可以使用**共享**选项来指定要共享的服务。shared_by_default与**共享**功能相同，只是它适用于所有服务***。***

 **```
$serviceManager = new ServiceManager([ 
   'factories' => [ 
      stdClass::class => InvokableFactory::class 
   ], 
   'shared' => [ 
      stdClass::class => false // will not be shared 
   ], 
   'shared_by_default' => false, // will not be shared and applies to all service 
]);

```

别名选项可用于为注册服务提供替代名称**。**这既有优点也有缺点。从积极的一面来看，我们可以为服务提供替代的短名称。但与此同时，该名称可能会脱离上下文并引入错误。

```
aliases' => ['std' => stdClass::class, 'standard' => 'std'] 

```************