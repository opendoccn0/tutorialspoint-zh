# CakePHP - 表单处理

CakePHP 提供各种内置标签来轻松、安全地处理 HTML 表单。与许多其他 PHP 框架一样，HTML 的主要元素也是使用 CakePHP 生成的。以下是用于生成 HTML 元素的各种函数。

## 生成选择选项

以下函数用于生成选择选项：

| 句法 | `_selectOptions( array*$elementsarray()*, array*$parentsarray()*, bool*$showParentsnull*, array*$attributesarray()* )` |
| :--- | :--- |
| 参数 | 要格式化的元素、OPTGROUP 家长、是否给父母看、HTML 属性 |
| 退货 | 大批 |
| 描述 | 返回格式化 OPTION/OPTGROUP 元素的数组 |

## 生成 HTML select 元素

以下函数用于生成 HTML select 元素。

| 句法 | `select( string $fieldName, array $options array(), array $attributes array() )` |
| :--- | :--- |
| 参数 | SELECT 的名称属性要在 SELECT 元素中使用的 OPTION 元素数组（作为“value”=>“Text”对）。 |
| 退货 | 格式化的 SELECT 元素。 |
| 描述 | 返回格式化的 SELECT 元素。 |

## 生成按钮

以下函数用于在 HTML 页面上生成按钮。

| 句法 | `button( string $title, array $optionsarray() )` |
| :--- | :--- |
| 参数 | 按钮的标题。不会自动进行 HTML 编码。选项和 HTML 属性数组 |
| 退货 | HTML 按钮标签。 |
| 描述 | 创建一个 `<button>` 标签。`type` 属性默认为 `type="submit"`。您可以使用 `$options['type']` 将其更改为不同的值。 |

## 生成复选框

以下函数用于在 HTML 页面上生成复选框。

| 句法 | `checkbox( string $fieldName, array $optionsarray() )` |
| :--- | :--- |
| 参数 | 字段名称，例如“Modelname.fieldname”、HTML 属性数组。可能的选项有 `value`、`checked`、`hiddenField`、`disabled`、`default`。 |
| 退货 | HTML 文本输入元素。 |
| 描述 | 创建一个复选框输入小部件。 |

## 创建表单

以下函数用于在 HTML 页面上创建表单。

| 句法 | `create( mixed*$modelnull*, array*$optionsarray()* )` |
| :--- | :--- |
| 参数 | 正在为其定义表单的模型名称。应包含插件模型的插件名称。例如 `ContactManager.Contact`。如果传递一个数组并且 `$options` 参数为空，则该数组将用作选项。如果为 `false`，则不使用任何模型。`html` 属性和选项的数组。可能的选项有 `type`、`action`、`url`、`default`、`onsubmit`、`inputDefaults`、`encoding`。 |
| 退货 | 格式化的起始 FORM 标记。 |
| 描述 | 返回 HTML FORM 元素。 |

## 提供文件上传功能

以下函数用于在 HTML 页面上提供文件上传功能。

| 句法 | `file( string $fieldName, array $optionsarray() )` |
| :--- | :--- |
| 参数 | 字段名称，格式为“Modelname.fieldname”、HTML 属性数组。 |
| 退货 | 生成的文件输入。 |
| 描述 | 创建文件输入小部件。 |

## 创建隐藏元素

以下函数用于在 HTML 页面上创建隐藏元素。

| 句法 | `hidden( string*$fieldName*, array*$optionsarray()* )` |
| :--- | :--- |
| 参数 | 字段名称，格式为“Modelname.fieldname”、HTML 属性数组。 |
| 退货 | 生成的隐藏输入 |
| 描述 | 创建隐藏的输入字段 |

## 生成输入元素

以下函数用于在 HTML 页面上生成输入元素。

| 句法 | `input( string $fieldName, array $options array() )` |
| :--- | :--- |
| 参数 | 这应该是“模型名称.字段名称”、每种类型的输入都有不同的选项 |
| 退货 | 已完成的表单小部件 |
| 描述 | 生成一个包含标签和包装 div 的表单输入元素 |

## 生成单选按钮

以下函数用于在 HTML 页面上生成单选按钮。

| 句法 | `radio( string*$fieldName*, array*$optionsarray()*, array*$attributesarray()* )` |
| :--- | :--- |
| 参数 | 字段名称，例如“Modelname.fieldname”、单选按钮选项数组。HTML 属性数组，以及上面的特殊属性。 |
| 退货 | 完成的无线电小部件集 |
| 描述 | 创建一组无线电小部件。默认情况下将创建图例和字段集。使用 `$options` 来控制它。 |

## 生成提交按钮

以下函数用于在 HTML 页面上生成提交按钮。

| 句法 | `submit( string $caption null, array $options array() )` |
| :--- | :--- |
| 参数 | 出现在按钮上的标签，或者如果字符串包含 `://` 或扩展名 `.jpg`、`.jpe`、`.jpeg`、`.gif`、`.png`。如果扩展名存在，则使用图像，并且第一个字符是 `/`，图像相对于 `webroot`，或者如果第一个字符不是 `/`，图像相对于 `webroot/img`。选项数组。可能的选项有 `div`、`before`、`after`、`type` 等。 |
| 退货 | HTML 提交按钮 |
| 描述 | 创建一个提交按钮元素。此方法将生成可用于提交的 `<input />` 元素，并使用 `$options` 重置表单。可以通过为 `$caption` 提供图像路径来创建图像提交。 |

## 生成 textarea 元素

以下函数用于在 HTML 页面上生成 textarea 元素。

| 句法 | `textarea( string $fieldName, array $options array() )` |
| :--- | :--- |
| 参数 | 字段名称，格式为“Modelname.fieldname”、HTML 属性数组，特殊选项，如转义 |
| 退货 | 生成的 HTML 文本输入元素 |
| 描述 | 创建一个文本区域小部件 |

### 例子

在 `config/routes.php` 文件中进行更改，如以下代码所示。

**config/routes.php**

```php
<?php
use Cake\Http\Middleware\CsrfProtectionMiddleware;
use Cake\Routing\Route\DashedRoute;
use Cake\Routing\RouteBuilder;
$routes->setRouteClass(DashedRoute::class);
$routes->scope('/', function (RouteBuilder $builder) {
   $builder->registerMiddleware('csrf', new CsrfProtectionMiddleware([
      'httpOnly' => true,
   ]));
   $builder->applyMiddleware('csrf');
   //$builder->connect('/pages',['controller'=>'Pages','action'=>'display', 'home']);
   $builder->connect('register',['controller'=>'Registrations','action'=>'index']);
   $builder->fallbacks();
});
```

创建一个 `RegistrationsController.php` 文件。

**src/Controller/RegistrationsController.php**

将以下代码复制到控制器文件中。

```php
<?php
   namespace App\Controller;
   use App\Controller\AppController;
   class RegistrationsController extends AppController{
      public function index(){
         $country = array('India','United State of America','United Kingdom');
         $this->set('country',$country);
         $gender = array('Male','Female');
         $this->set('gender',$gender);
      }
   }
?>
```

在 `src/Template` 处创建一个 `Registrations` 目录，并在该目录下创建一个名为 `index.php` 的视图文件。

**src/Template/Registrations/index.php**

将以下代码复制到该文件中。

```php
<?php
   echo $this->Form->create(NULL,array('url'=>'/register'));
   echo '<label for="country">Country</label>';
   echo $this->Form->select('country',$country);
   echo '<label for="gender">Gender</label>';
   echo $this->Form->radio('gender ',$gender);
   echo '<label for="address">Address</label>';
   echo $this->Form->textarea('address');
   echo $this->Form->file('profilepic');
   echo '<div>'.$this->Form->checkbox('terms').
      '<label for="country">Terms ∓ Conditions</label></div>';
   echo $this->Form->button('Submit');
   echo $this->Form->end();
?>
```

通过访问以下 URL 来执行上述示例：

`http://localhost/cakephp4/register`

### 输出

执行后，您将收到以下输出。

![健康）状况](img/6a2323642802a3733cb96c5b7159bf51.png)