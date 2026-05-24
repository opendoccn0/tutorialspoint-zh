# Laravel - 哈希

* * *

散列是将字符串转换为较短的固定值或表示原始字符串的键的过程。Laravel 使用**哈希**门面，它提供了一种以哈希方式存储密码的安全方法。

## 基本用法

下面的屏幕截图显示了如何创建一个名为**passwordController**的控制器，用于存储和更新密码 -

![密码](img/42a3675fdeaa661bb83ef5b68a0a2a07.png)

以下代码行解释了passwordController的功能和**用法**-

```
<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use Illuminate\Support\Facades\Hash;
use App\Http\Controllers\Controller

class passwordController extends Controller{
   /**
      * Updating the password for the user.
      *
      * @param Request $request
      * @return Response
   */

   public function update(Request $request) {
      // Validate the new password length...
      $request->user()->fill([
         'password' => Hash::make($request->newPassword) // Hashing passwords
      ])->save();
   }
}

```

**散列密码使用make**方法存储。此方法允许管理Laravel 中广泛使用的**bcrypt**哈希算法的工作因子。

## 根据哈希值验证密码

您应该根据哈希值验证密码，以检查用于转换的字符串。为此，您可以使用**检查**方法。这显示在下面给出的代码中 -

```
if (Hash::check('plain-text', $hashedPassword)) {
   // The passwords match...
}

```

请注意，**check**方法将纯文本与**hashedPassword**变量进行比较，如果结果为 true，则返回 true 值。