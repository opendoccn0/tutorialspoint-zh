# Laravel - 刀片模板

* * *

**Laravel 5.1 引入了使用Blade**的概念，这是一个模板引擎来设计独特的布局。由此设计的布局可以被其他视图使用，并且包括一致的设计和结构。

与其他模板引擎相比，Blade 在以下方面是独一无二的 -

*   它不限制开发人员在视图中使用纯 PHP 代码。

*   由此设计的刀片视图被编译和缓存，直到它们被修改。

![欢迎刀片](img/646d36beaf7f36c4f0b877f6e07b66e6.png)

Laravel 的完整目录结构如此处给出的屏幕截图所示。

您可以观察到所有视图都存储在**resources/views**目录中，Laravel 框架的默认视图是**welcome.blade.php**。

请注意，其他刀片模板也以类似方式创建。

## 创建刀片模板布局的步骤

您将必须使用以下步骤来创建刀片模板布局 -

### 步骤1

*   **在resources/views**文件夹中创建一个布局文件夹。我们将使用此文件夹将所有布局存储在一起。

*   创建一个文件名**master.blade.php**，其中包含以下关联代码 -

```
<html>
   <head>
      <title>DemoLaravel - @yield('title')</title>
   </head>
   <body>
      @yield('content')
   </body>
</html>

```

### 第2步

在此步骤中，您应该扩展布局。扩展布局涉及定义子元素。Laravel 使用**Blade @extends**指令来定义子元素。

当您扩展布局时，请注意以下几点 -

*   刀片布局中定义的视图以独特的方式注入容器。

*   视图的各个部分被创建为子元素。

*   **子元素作为child.blade.php**存储在布局文件夹中

 **此处显示了扩展上面创建的布局的示例 -

```
@extends('layouts.app')
@section('title', 'Page Title')
@section('sidebar')
   @parent
<p>This refers to the master sidebar.</p>
@endsection
@section('content')
<p>This is my body content.</p>
@endsection

```

### 步骤3

要在视图中实现子元素，您应该按照需要的方式定义布局。

![登陆页面](img/2dfa6a33daaeb6f4d6ffd620fcdc6ec7.png)

观察此处显示的屏幕截图。您可以发现登陆页面中提到的每个链接都是超链接。请注意，您还可以使用上面给出的过程，借助刀片模板将它们创建为子元素。**