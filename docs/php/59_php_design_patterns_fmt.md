# PHP - 设计模式

---

Microsoft 设计模式理论是，“文档介绍模式，然后将它们呈现在存储库或目录中，该存储库的组织是为了帮助您找到解决问题的正确模式组合”。

## 设计模式示例

### 辛格尔顿

一个类有一个实例，它提供了一个全局访问点，以下代码将解释单例概念。

```php
<?php
   class Singleton {
      public static function getInstance() {
         static $instance = null;

         if (null === $instance) {
            $instance = new static();
         }
         return $instance;
      }
      protected function __construct() {
      }

      private function __clone() {
      }

      private function __wakeup() {
      }
   }

   class SingletonChild extends Singleton {
   }

   $obj = Singleton::getInstance();
   var_dump($obj === Singleton::getInstance());

   $anotherObj = SingletonChild::getInstance();
   var_dump($anotherObj === Singleton::getInstance());
   var_dump($anotherObj === SingletonChild::getInstance()); 
?>
```

上面基于静态方法创建实现的示例是 `getInstance()`

### 工厂

一个 `Simple` 类创建一个对象，并且你想要使用该对象，下面的例子将解释工厂设计模式。

```php
<?php
   class Automobile {
      private $bikeMake;
      private $bikeModel;

      public function __construct($make, $model) {
         $this->bikeMake = $make;
         $this->bikeModel = $model;
      }

      public function getMakeAndModel() {
         return $this->bikeMake . ' ' . $this->bikeModel;
      }
   }

   class AutomobileFactory {
      public static function create($make, $model) {
         return new Automobile($make, $model);
      }
   }

   $pulsar = AutomobileFactory::create('ktm', 'Pulsar');
   print_r($pulsar->getMakeAndModel());

   class Automobile {
      private $bikeMake;
      private $bikeModel;

      public function __construct($make, $model) {
         $this->bikeMake = $make;
         $this->bikeModel = $model;
      }

      public function getMakeAndModel() {
         return $this->bikeMake . ' ' . $this->bikeModel;
      }
   }

   class AutomobileFactory {
      public static function create($make, $model) {
         return new Automobile($make, $model);
      }
   }
   t$pulsar = AutomobileFactory::create('ktm', 'pulsar');

   print_r($pulsar->getMakeAndModel()); 
?>
```

工厂模式的主要困难是它会增加复杂性，并且对于优秀的程序员来说并不可靠。

### 策略模式

策略模式制定了一个族算法并封装了各个算法。这里每个算法在族内应该是可以互换的。

```php
<?php
   $elements = array(
      array(
         'id' => 2,
         'date' => '2011-01-01',
      ),
      array(
         'id' => 1,
         'date' => '2011-02-01'
      )
   );

   $collection = new ObjectCollection($elements);

   $collection->setComparator(new IdComparator());
   $collection->sort();

   echo "Sorted by ID:\n";
   print_r($collection->elements);

   $collection->setComparator(new DateComparator());
   $collection->sort();

   echo "Sorted by date:\n";
   print_r($collection->elements);
?>
```

## 模型视图控制

视图充当 GUI，模型充当后端，控件充当适配器。这里三个部分是相互关联的。它将在彼此之间传递数据并访问数据。

![模型视图控制](img/87d8e4e45570a6b70bbe86550a5da6c3.png)