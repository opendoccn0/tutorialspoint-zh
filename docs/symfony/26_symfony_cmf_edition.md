# Symfony - CMF 版

* * *

内容管理系统是Web应用场景中最大的市场之一。有很多可用于内容管理系统的框架，几乎支持所有语言。大多数框架作为最终客户很容易使用，但作为开发人员很难使用，反之亦然。

Symfony 为开发人员提供了一个简单易用的入门框架。它还具有最终客户期望的所有基本功能。简而言之，开发者有责任为最终客户提供良好的体验。

让我们看看如何使用 Symfony CMF 版本安装 CMS 应用程序模板。

**步骤 1** - 使用以下命令下载 Symfony CMF 沙箱。

```
composer create-project symfony-cmf/sandbox cmf-sandbox 

```

这将下载 Symfony CMF。

**步骤 2** - 尝试通过询问一些问题来配置它。对于除数据库之外的所有问题，请选择默认答案。对于数据库，选择 pdo_sqlite。如果尚未安装，您可能需要启用 PHP 的 sqlite 扩展。

**步骤 3** - 使用控制台应用程序创建演示数据库，如下所示。

```
php app/console doctrine:database:create

```

**步骤 4** - 使用以下命令将演示数据加载到数据库中。

```
php app/console doctrine:phpcr:init:dbal --force 
php app/console doctrine:phpcr:repository:init 
php app/console doctrine:phpcr:fixtures:load -n 

```

**步骤 5** - 现在，使用以下命令运行应用程序。

```
php app/console server:run  

```

**步骤 6** - 最后，使用 http://localhost:8000/ 在浏览器中打开应用程序。

它将产生以下输出 -

![CMF沙盒](img/5db60f69c5235d5083c1d743131675cc.png)