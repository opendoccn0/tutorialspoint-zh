# CodeIgniter - 发送电子邮件

在 CodeIgniter 中发送电子邮件要容易得多。您还可以在 CodeIgniter 中配置有关电子邮件的首选项。CodeIgniter 提供以下用于发送电子邮件的功能 -

*   多种协议 - Mail、Sendmail 和 SMTP
*   SMTP 的 TLS 和 SSL 加密
*   多个收件人
*   抄送和密件抄送
*   HTML 或纯文本电子邮件
*   附件
*   自动换行
*   优先事项
*   BCC 批处理模式，使大型电子邮件列表能够分成小批 BCC。
*   电子邮件调试工具

`Email` 类具有以下函数来简化发送电子邮件的工作。

| 序列号 | 句法 | 参数 | 返回 | 返回类型 |
| :--- | :--- | :--- | :--- | :--- |
| 1 | `from($from [, $name = '' [, $return_path = NULL ]])` | `$from` (string) - “发件人”电子邮件地址<br>`$name` (string) - “发件人”显示名称<br>`$return_path` (string) - 可选电子邮件地址，用于将未送达的电子邮件重定向到 | `CI_Email` 实例（方法链接） | `CI_Email` |
| 2 | `replyto($replyto [, $name = '' ])` | `$replyto` (string) - 用于回复的电子邮件地址<br>`$name` (string) - 回复电子邮件地址的显示名称 | `CI_Email` 实例（方法链接） | `CI_Email` |
| 3 | `to($to)` | `$to` (mixed) - 逗号分隔的字符串或电子邮件地址数组 | `CI_Email` 实例（方法链接） | `CI_Email` |
| 4 | `cc($cc)` | `$cc` (mixed) - 逗号分隔的字符串或电子邮件地址数组 | `CI_Email` 实例（方法链接） | `CI_Email` |
| 5 | `bcc($bcc [, $limit = '' ])` | `$bcc` (mixed) - 逗号分隔的字符串或电子邮件地址数组<br>`$limit` (int) - 每批发送的最大电子邮件数 | `CI_Email` 实例（方法链接） | `CI_Email` |
| 6 | `subject($subject)` | `$subject` (string) - 电子邮件主题行 | `CI_Email` 实例（方法链接） | `CI_Email` |
| 7 | `message($body)` | `$body` (string) - 电子邮件正文 | `CI_Email` 实例（方法链接） | `CI_Email` |
| 8 | `set_alt_message($str)` | `$str` (string) - 替代电子邮件正文 | `CI_Email` 实例（方法链接） | `CI_Email` |
| 9 | `set_header($header, $value)` | `$header` (string) - 标头名称<br>`$value` (string) - 标头值 | `CI_Email` 实例（方法链接） | `CI_Email` |
| 10 | `clear([$clear_attachments = FALSE])` | `$clear_attachments` (bool) – 是否清除附件 | `CI_Email` 实例（方法链接） | `CI_Email` |
| 11 | `send([$auto_clear = TRUE])` | `$auto_clear` (bool) - 是否自动清除消息数据 | `CI_Email` 实例（方法链接） | `CI_Email` |
| 12 | `attach($filename[, $disposition = ''[, $newname = NULL[, $mime = '']]])` | `$filename` (string) - 文件名<br>`$disposition` (string) - 附件的“处置”。无论此处使用的 MIME 规范如何，大多数电子邮件客户端都会做出自己的决定。[伊安娜](https://www.iana.org/assignments/cont-disp/cont-disp.xhtml)<br>`$newname` (string) - 电子邮件中使用的自定义文件名<br>`$mime` (string) - 要使用的 MIME 类型（对于缓冲数据有用） | `CI_Email` 实例（方法链接） | `CI_Email` |
| 13 | `attachment_cid($filename)` | `$filename` (string) - 现有附件文件名 | 附件 Content-ID 或 FALSE（如果未找到） | string |

## 发送电子邮件

要使用 CodeIgniter 发送电子邮件，首先您必须使用以下命令加载电子邮件库 -

```
$this->load->library('email');
```

加载库后，只需执行以下函数即可设置发送电子邮件所需的元素。`from()` 函数用于设置 - 电子邮件从何处发送，`to()` 函数用于设置 - 电子邮件发送给谁。`subject()` 和 `message()` 函数用于设置电子邮件的主题和消息。

```
$this->email->from('your@example.com', 'Your Name');
$this->email->to('someone@example.com');

$this->email->subject('Email Test');
$this->email->message('Testing the email class.');
```

之后，执行如下所示的 `send()` 函数来发送电子邮件。

```
$this->email->send();
```

### 例子

创建一个控制器文件 `Email_controller.php` 并将其保存在 `application/controller/Email_controller.php` 中。

```
<?php 
   class Email_controller extends CI_Controller {

      function __construct() { 
         parent::__construct(); 
         $this->load->library('session'); 
         $this->load->helper('form'); 
      }

      public function index() {
         $this->load->helper('form'); 
         $this->load->view('email_form'); 
      }

      public function send_mail() { 
         $from_email = "your@example.com"; 
         $to_email = $this->input->post('email');

         //Load email library 
         $this->load->library('email');

         $this->email->from($from_email, 'Your Name'); 
         $this->email->to($to_email);
         $this->email->subject('Email Test'); 
         $this->email->message('Testing the email class.');

         //Send mail 
         if($this->email->send()) 
            $this->session->set_flashdata("email_sent","Email sent successfully."); 
         else 
            $this->session->set_flashdata("email_sent","Error in sending Email."); 
         $this->load->view('email_form'); 
      } 
   } 
?>
```

创建一个名为 `email_form.php` 的视图文件并将其保存在 `application/views/email_form.php`。

```
<!DOCTYPE html> 
<html lang = "en">

   <head> 
      <meta charset = "utf-8"> 
      <title>CodeIgniter Email Example</title> 
   </head>

   <body> 
      <?php 
         echo $this->session->flashdata('email_sent'); 
         echo form_open('/Email_controller/send_mail'); 
      ?>

      <input type = "email" name = "email" required /> 
      <input type = "submit" value = "SEND MAIL">

      <?php 
         echo form_close(); 
      ?> 
   </body>

</html>
```

在 `application/config/routes.php` 文件中进行更改，并在文件末尾添加以下行。

```
$route['email'] = 'Email_Controller';
```

通过访问以下链接来执行上述示例。将 `yoursite.com` 替换为您网站的 URL。

```
http://yoursite.com/index.php/email
```