# PHP - PayPal 集成

PayPal是一个支付处理系统，我们可以通过使用php将PayPal与网站集成。

## PayPal 集成文件系统

PayPal集成文件系统包括4个文件，如下所示。

*   `Constants.php` - 该文件包含 API 用户名、密码和签名。
*   `CallerService.php` - 该文件包含 PayPal 服务，用于调用 PayPal 服务。
*   `确认.php` - 该文件包含一个表单，其中包含进行付款过程所需的最少字段，它将返回付款成功或失败。
*   `PayPal_entry.php` - 此页面用于将用户数据发送到 PayPal。它充当 PayPal 和用户表单之间的适配器。

用户必须从[此处](/php/paypal.zip)下载 PayPal SDK 文件并提取 zip 文件。zip文件包含四个php文件，除了`constants.php`之外，我们不需要更改任何文件

`Constants.php` 文件包含如下所示的代码 -

```php
<?php
   define('API_USERNAME', 'YOUR USER NAME HERE');
   define('API_PASSWORD', 'YOUR PASSWORD HERE');
   define('API_SIGNATURE', 'YOUR API SIGNATURE HERE');
   define('API_ENDPOINT', 'https://api-3t.paypal.com/nvp');
   define('USE_PROXY',FALSE);
   define('PROXY_HOST', '127.0.0.1');
   define('PROXY_PORT', '808');
   define('PAYPAL_URL', 'https://www.PayPal.com/webscr&cmd=_express-checkout&token=');
   define('VERSION', '53.0');
?>
```

用户将按照上述语法声明`API_USERNAME`、`API_PASSWORD`和`API_SIGNATURE`，并将其放置在`constants.php`中。这是一个实验示例，因此最后的金额将添加到沙箱的帐户中。