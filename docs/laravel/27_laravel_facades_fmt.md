# Laravel - 外观

外观为应用程序服务容器中可用的类提供`静态接口`。`Laravel`外观充当服务容器中底层类的`静态代理`，提供简洁、富有表现力的语法的优点，同时保持比传统静态方法更高的可测试性和灵活性。

## 如何创建门面

以下是在 Laravel 中创建 Facade 的步骤 -

*   **步骤 1** - 创建 PHP 类文件。
*   **步骤 2** - 将该类绑定到服务提供者。
*   **步骤 3** - 将该服务提供商注册到 `Config\app.php` 作为提供者。
*   **步骤 4** - 创建该类扩展至的类 `Illuminate\Support\Facades\Facade`。
*   **步骤 5** - 将点 4 注册到 `Config\app.php` 作为别名。

## 外观类参考

Laravel 附带了许多 Facade。下表显示了内置的 Facade 类引用 -

| 正面 | 班级 | 服务容器绑定 |
| :--- | :--- | :--- |
| `App` | `Illuminate\Foundation\Application` | `app` |
| `Artisan` | `Illuminate\Contracts\Console\Kernel` | `artisan` |
| `Auth` | `Illuminate\Auth\AuthManager` | `auth` |
| `Auth (instance)` | `Illuminate\Auth\Guard` |  |
| `Blade` | `Illuminate\View\Compilers\BladeCompiler` | `blade.compiler` |
| `Bus` | `Illuminate\Contracts\Bus\Dispatcher` |  |
| `Cache` | `Illuminate\Cache\Repository` | `cache` |
| `Config` | `Illuminate\Config\Repository` | `config` |
| `Cookie` | `Illuminate\Cookie\CookieJar` | `cookie` |
| `Crypt` | `Illuminate\Encryption\Encrypter` | `encrypter` |
| `DB` | `Illuminate\Database\DatabaseManager` | `db` |
| `DB (instance)` | `Illuminate\Database\Connection` |  |
| `Event` | `Illuminate\Events\Dispatcher` | `events` |
| `File` | `Illuminate\Filesystem\Filesystem` | `files` |
| `Gate` | `Illuminate\Contracts\Auth\Access\Gate` |  |
| `Hash` | `Illuminate\Contracts\Hashing\Hasher` | `hash` |
| `Input` | `Illuminate\Http\Request` | `request` |
| `Lang` | `Illuminate\Translation\Translator` | `translator` |
| `Log` | `Illuminate\Log\Writer` | `log` |
| `Mail` | `Illuminate\Mail\Mailer` | `mailer` |
| `Password` | `Illuminate\Auth\Passwords\PasswordBroker` | `auth.password` |
| `Queue` | `Illuminate\Queue\QueueManager` | `queue` |
| `Queue (instance)` | `Illuminate\Contracts\Queue\Queue` |  |
| `Queue (base class)` | `Illuminate\Queue\Queue` |  |
| `Redirect` | `Illuminate\Routing\Redirector` | `redirect` |
| `Redis` | `Illuminate\Redis\Database` | `redis` |
| `Request` | `Illuminate\Http\Request` | `request` |
| `Response` | `Illuminate\Contracts\Routing\ResponseFactory` |  |
| `Route` | `Illuminate\Routing\Router` | `router` |
| `Schema` | `Illuminate\Database\Schema\Blueprint` |  |
| `Session` | `Illuminate\Session\SessionManager` | `session` |
| `Session (instance)` | `Illuminate\Session\Store` |  |
| `Storage` | `Illuminate\Contracts\Filesystem\Factory` | `filesystem` |
| `URL` | `Illuminate\Routing\UrlGenerator` | `url` |
| `Validator` | `Illuminate\Validation\Factory` | `validator` |
| `Validator (instance)` | `Illuminate\Validation\Validator` |  |
| `View` | `Illuminate\View\Factory` | `view` |
| `View (instance)` | `Illuminate\View\View` |  |

### 例子

**步骤 1** -通过执行以下命令创建一个名为 `TestFacadesServiceProvider` 的服务提供者。

```bash
php artisan make:provider TestFacadesServiceProvider
```

**步骤 2** - 成功执行后，您将收到以下输出 -

![外墙服务提供商](img/d668d26189e33ade0f38cd685f12888e.png)

**步骤 3** -在 `App/Test` 中创建一个名为 `TestFacades.php` 的类。

`App/Test/TestFacades.php`

```php
<?php
   namespace App\Test;
   class TestFacades{
      public function testingFacades() {
         echo "Testing the Facades in Laravel.";
      }
   }
?>
```

**步骤 4** -在 `App/Test/Facades` 创建一个名为 `TestFacades.php` 的 Facade 类。

`App/Test/Facades/TestFacades.php`

```php
<?php

namespace app\Test\Facades;

use Illuminate\Support\Facades\Facade;

class TestFacades extends Facade {
   protected static function getFacadeAccessor() { return 'test'; }
}
?>
```

**步骤 5** -在 `App/Test/Facades` 中创建一个名为 `TestFacadesServiceProviders.php` 的 Facade 类。

`App/Providers/TestFacadesServiceProviders.php`

```php
<?php

namespace App\Providers;

use App;
use Illuminate\Support\ServiceProvider;

class TestFacadesServiceProvider extends ServiceProvider {
   public function boot() {
      //
   }
   public function register() {
      App::bind('test',function() {
         return new \App\Test\TestFacades;
      });
   }
}
?>
```

**步骤 6** - 在文件 `config/app.php` 中添加服务提供者，如下图所示。

`config/app.php`

![服务提供者](img/2b7893f7c27a18db4bd64844a3cfa851.png)

**步骤 7** - 在文件 `config/app.php` 中添加别名，如下图所示。

`config/app.php`

![别名](img/7b719c77624af29f13fe020c886197a7.png)

**步骤 8** - 在 `app/Http/routes.php` 中添加以下行。

`app/Http/routes.php`

```php
Route::get('/facadeex', function() {
   return TestFacades::testingFacades();
});
```

**步骤 9** - 访问以下 URL 来测试外观。

```bash
http://localhost:8000/facadeex
```

**步骤 10** - 访问 URL 后，您将收到以下输出 -

![测试外墙](img/26058cc16da3952d115e9084af108b91.png)