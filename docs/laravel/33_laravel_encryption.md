# Laravel - 加密

* * *

加密是使用某些算法将纯文本转换为消息的过程，使得任何第三方用户都无法读取该信息。这对于传输敏感信息很有帮助，因为入侵者瞄准所传输的信息的机会较小。

**加密是使用称为密码学的**过程来执行的。要加密的文本称为**纯文本**，加密后获得的文本或消息称为**密文**。将密文转换为明文的过程称为**解密**。

Laravel 使用**AES-256**和**AES-128**加密器，它使用 Open SSL 进行加密。Laravel 中包含的所有值均使用**消息身份验证代码协议**进行签名，因此底层值一旦加密就无法被篡改。

## 配置

**用于在 Laravel 中生成密钥的**命令如下所示 -

```
php artisan key:generate

```

请注意，此命令使用 PHP 安全随机字节生成器，您可以看到输出，如下面的屏幕截图所示 -

![工匠钥匙](img/8b5b5404dcadf8c829fa5b845ed9f8b5.png)

上面给出的命令有助于生成可在 Web 应用程序中使用的密钥。观察下面显示的屏幕截图 -

### 笔记

加密值在**config/app.php**文件中正确对齐，其中包括两个加密参数，即**key**和**cipher**。如果使用此密钥的值未正确对齐，则 Laravel 中加密的所有值都将不安全。

## 加密过程

值的加密可以通过使用Laravel 类控制器中的**加密助手来完成。**这些值使用 OpenSSL 和 AES-256 密码进行加密。所有加密值均使用消息身份验证代码 (MAC) 进行签名，以检查加密字符串是否有任何修改。

![默认命令](img/b64b51cf1f01a0d5fa3b178a31e4af00.png)

下面显示的代码在控制器中提到，用于存储秘密或敏感消息。

```
<?php

namespace App\Http\Controllers;

use Illuminate\Http\Request;
use App\Http\Controllers\Controller;

class DemoController extends Controller{
   **
      * Store a secret message for the user.
      *
      * @param Request $request
      * @param int $id
      * @return Response
   */

   public function storeSecret(Request $request, $id) {
      $user = User::findOrFail($id);
      $user->fill([
         'secret' => encrypt($request->secret)
      ])->save();
   }
}

```

## 解密过程

值的解密是使用**解密助手**完成的。观察以下代码行 -

```
use Illuminate\Contracts\Encryption\DecryptException;

// Exception for decryption thrown in facade
try {
   $decrypted = decrypt($encryptedValue);
} catch (DecryptException $e) {
   //
}

```

请注意，如果由于使用无效 MAC 导致解密过程不成功，则会引发相应的异常。