# Laravel - 命名空间

* * *

命名空间可以定义为一类元素，其中每个元素都具有该关联类的唯一名称。它可以与其他类中的元素共享。

## 命名空间声明

use关键字**允许**开发人员缩短命名空间。

```
use <namespace-name>;

```

Laravel 中使用的默认命名空间是 App，但是用户可以更改命名空间以与 Web 应用程序匹配。使用 artisan 命令创建用户定义的命名空间如下 -

```
php artisan app:name SocialNet

```

![选择 Git](img/8b6f1618e5a7eae1ed11e54533f3f600.png)

创建后的命名空间可以包含可在控制器和各种类中使用的各种功能。