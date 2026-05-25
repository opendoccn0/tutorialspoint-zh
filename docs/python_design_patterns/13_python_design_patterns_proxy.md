# Python 设计模式 - 代理

* * *

代理设计模式包括一个称为“代理”的新对象来代替称为“真实主体”的现有对象。真实主体创建的代理对象必须位于同一接口上，这样客户端就不会知道代理是用来代替真实对象的。客户端向代理生成的请求通过真实主体传递。

代理模式的 UML 表示如下 -

![代理模式](img/0ace14dd08e62e2672cdac5dfb2b5e44.png)

## 如何实现代理模式？

现在让我们看看如何实现代理模式。

```
class Image:
   def __init__( self, filename ):
      self._filename = filename

   def load_image_from_disk( self ):
      print("loading " + self._filename )

   def display_image( self ):
      print("display " + self._filename)

class Proxy:
   def __init__( self, subject ):
      self._subject = subject
      self._proxystate = None

class ProxyImage( Proxy ):
   def display_image( self ):
      if self._proxystate == None:
         self._subject.load_image_from_disk()
         self._proxystate = 1
      print("display " + self._subject._filename )

proxy_image1 = ProxyImage ( Image("HiRes_10Mb_Photo1") )
proxy_image2 = ProxyImage ( Image("HiRes_10Mb_Photo2") )

proxy_image1.display_image() # loading necessary
proxy_image1.display_image() # loading unnecessary
proxy_image2.display_image() # loading necessary
proxy_image2.display_image() # loading unnecessary
proxy_image1.display_image() # loading unnecessary

```

### 输出

上述程序生成以下输出 -

![代理模式输出](img/688d912bf263f71ca6579c7cff50a662.png)

代理模式设计有助于复制我们创建的图像。display_image() 函数有助于检查命令提示符中是否打印了值。