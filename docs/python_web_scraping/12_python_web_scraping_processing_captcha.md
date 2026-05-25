# Python 网页抓取 - 处理验证码

* * *

在本章中，让我们了解如何执行网络抓取和处理用于测试人类或机器人用户的验证码。

## 什么是验证码？

验证码的完整形式是**Completely Automated Public Turing test to Tell Computers and Humans Apart**，这清楚地表明这是一个确定用户是否是人类的测试。

验证码是一种扭曲的图像，通常不容易被计算机程序检测到，但人类可以以某种方式设法理解它。大多数网站都使用验证码来防止机器人交互。

## 使用 Python 加载验证码

假设我们要在一个网站上进行注册，并且有一个带有验证码的表单，那么在加载验证码图像之前我们需要了解该表单所需的具体信息。借助下一个 Python 脚本，我们可以了解名为[http://example.webscrapping.com 的网站上的注册表单的表单要求。](http://example.webscrapping.com)

```
import lxml.html
import urllib.request as urllib2
import pprint
import http.cookiejar as cookielib
def form_parsing(html):
   tree = lxml.html.fromstring(html)
   data = {}
   for e in tree.cssselect('form input'):
      if e.get('name'):
         data[e.get('name')] = e.get('value')
   return data
REGISTER_URL = '<a target="_blank" rel="nofollow" 
   href="http://example.webscraping.com/user/register">http://example.webscraping.com/user/register'</a>
ckj = cookielib.CookieJar()
browser = urllib2.build_opener(urllib2.HTTPCookieProcessor(ckj))
html = browser.open(
   '<a target="_blank" rel="nofollow" 
      href="http://example.webscraping.com/places/default/user/register?_next">
      http://example.webscraping.com/places/default/user/register?_next</a> = /places/default/index'
).read()
form = form_parsing(html)
pprint.pprint(form)

```

在上面的 Python 脚本中，首先我们定义了一个函数，该函数将使用 lxml python 模块解析表单，然后它将打印表单要求，如下所示 -

```
{
   '_formkey': '5e306d73-5774-4146-a94e-3541f22c95ab',
   '_formname': 'register',
   '_next': '/places/default/index',
   'email': '',
   'first_name': '',
   'last_name': '',
   'password': '',
   'password_two': '',
   'recaptcha_response_field': None
}

```

**您可以从上面的输出中检查到，除了recpatcha_response_field**之外的所有信息都是可以理解和简单的。现在的问题是我们如何处理这些复杂的信息并下载验证码。可以借助 Pillow Python 库来完成，如下所示；

## Pillow蟒蛇包

Pillow 是 Python 图像库的一个分支，具有用于操作图像的有用函数。可以借助以下命令进行安装 -

```
pip install pillow

```

在下一个示例中，我们将使用它来加载验证码 -

```
from io import BytesIO
import lxml.html
from PIL import Image
def load_captcha(html):
   tree = lxml.html.fromstring(html)
   img_data = tree.cssselect('div#recaptcha img')[0].get('src')
   img_data = img_data.partition(',')[-1]
   binary_img_data = img_data.decode('base64')
   file_like = BytesIO(binary_img_data)
   img = Image.open(file_like)
   return img

```

上面的Python脚本使用**pillow** python包并定义一个用于加载CAPTCHA图像的函数。它必须与前面脚本中定义的名为**form_parser()**的函数一起使用，以获取有关注册表单的信息。该脚本将以有用的格式保存验证码图像，该格式可以进一步提取为字符串。

## OCR：使用 Python 从图像中提取文本

以有用的格式加载验证码后，我们可以借助光学字符识别 (OCR) 来提取它，这是从图像中提取文本的过程。为此，我们将使用开源 Tesseract OCR 引擎。可以借助以下命令进行安装 -

```
pip install pytesseract

```

### 例子

这里我们将扩展上面的Python脚本，它使用Pillow Python包加载CAPTCHA，如下所示 -

```
import pytesseract
img = get_captcha(html)
img.save('captcha_original.png')
gray = img.convert('L')
gray.save('captcha_gray.png')
bw = gray.point(lambda x: 0 if x < 1 else 255, '1')
bw.save('captcha_thresholded.png')

```

上面的 Python 脚本将以黑白模式读取验证码，这将是清晰且易于传递给 tesseract 的，如下所示 -

```
pytesseract.image_to_string(bw)

```

运行上述脚本后，我们将得到注册表单的验证码作为输出。