# Flask – 路由

* * *

现代 Web 框架使用路由技术来帮助用户记住应用程序 URL。无需从主页导航即可直接访问所需页面，这非常有用。

Flask 中的route **()**装饰器用于将 URL 绑定到函数。例如 -

```
@app.route(‘/hello’)
def hello_world():
   return ‘hello world’

```

这里，URL **'/hello'**规则绑定到**hello_world()**函数。因此，如果用户访问**http://localhost:5000/hello URL，** **hello_world()**函数的输出将在浏览器中呈现。

应用程序对象的add_url_rule **()**函数也可用于将 URL 与函数绑定，如上例中使用的**route() 。**

装饰器的目的也可以通过以下表示来实现 -

```
def hello_world():
   return ‘hello world’
app.add_url_rule(‘/’, ‘hello’, hello_world)

```