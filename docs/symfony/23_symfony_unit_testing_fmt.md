# Symfony - 单元测试

单元测试对于大型项目的持续开发至关重要。单元测试将自动测试应用程序的组件，并在出现问题时向您发出警报。单元测试可以手动完成，但通常是自动化的。

## PHP单元

Symfony 框架与 `PHPUnit` 单元测试框架集成。要为 Symfony 框架编写单元测试，我们需要设置 `PHPUnit`。如果未安装 `PHPUnit`，请下载并安装它。如果安装正确，您将看到以下响应。

```bash
phpunit 
PHPUnit 5.1.3 by Sebastian Bergmann and contributors
```

## 单元测试

单元测试是针对单个 PHP 类（也称为单元）的测试。

在 `AppBundle` 的 `Libs/` 目录中创建一个 `Student` 类。它位于 `"src/AppBundle/Libs/Student.php"`。

### 学生.php

```php
namespace AppBundle\Libs; 

class Student { 
   public function show($name) { 
      return $name. “ , Student name is tested!”; 
   } 
}
```

现在，在 `tests/AppBundle/Libs` 目录中创建一个 `StudentTest` 文件。

### 学生测试.php

```php
namespace Tests\AppBundle\Libs; 
use AppBundle\Libs\Student;  

class StudentTest extends \PHPUnit_Framework_TestCase { 
   public function testShow() { 
      $stud = new Student(); 
      $assign = $stud->show(‘stud1’); 
      $check = “stud1 , Student name is tested!”; 
      $this->assertEquals($check, $assign); 
   } 
}
```

### 运行测试

要在目录中运行测试，请使用以下命令。

```bash
$ phpunit
```

执行上述命令后，您将看到以下响应。

```
PHPUnit 5.1.3 by Sebastian Bergmann and contributors.  
Usage: phpunit [options] UnitTest [UnitTest.php] 
   phpunit [options] <directory>  
Code Coverage Options:  
   --coverage-clover <file>  Generate code coverage report in Clover XML format. 
   --coverage-crap4j <file>  Generate code coverage report in Crap4J XML format. 
   --coverage-html <dir>     Generate code coverage report in HTML format. 
```

现在，在 `Libs` 目录中运行测试，如下所示。

```bash
$ phpunit tests/AppBundle/Libs
```

### 结果

```
Time: 26 ms, Memory: 4.00Mb 
OK (1 test, 1 assertion)
```