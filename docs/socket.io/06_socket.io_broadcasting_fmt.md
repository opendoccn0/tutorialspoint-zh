# Socket.IO - 广播

* * *

## 概述

广播意味着向所有连接的客户端发送消息。广播可以在多个级别上进行。我们可以将消息发送给所有连接的客户端、命名空间上的客户端以及特定房间中的客户端。要将事件广播给所有客户端，我们可以使用`io.sockets.emit`方法。

**注意 - 这将向所有连接的客户端发出事件（事件可能触发此事件的套接字）。**

在此示例中，我们将向所有用户广播连接的客户端数量。更新`app.js`文件以包含以下内容 -

```javascript
var app = require('express')();
var http = require('http').Server(app);
var io = require('socket.io')(http);

app.get('/', function(req, res){
   res.sendFile('E:/test/index.html');
});

var clients = 0;

io.on('connection', function(socket){
   clients++;
   io.sockets.emit('broadcast',{ description: clients + ' clients connected!'});
   socket.on('disconnect', function () {
      clients--;
      io.sockets.emit('broadcast',{ description: clients + ' clients connected!'});
   });
});

http.listen(3000, function(){
   console.log('listening on localhost:3000');
});
```

在客户端，我们只需要处理广播事件 -

```html
<!DOCTYPE html>
<html>
   <head><title>Hello world</title></head>
   <script src="/socket.io/socket.io.js"></script>
   <script>
      var socket = io();
      socket.on('broadcast',function(data){
         document.body.innerHTML = '';
         document.write(data.description);
      });
   </script>
   <body>Hello world</body>
</html>
```

如果连接四个客户端，您将得到以下结果 -

![全部广播](img/4ad53828e4c1b0a04da2d47bd57cee61.png)

## 排除发送者

这是为了向大家发送一个事件。现在，如果我们想向每个人发送一个事件，但不包括引起该事件的客户端（在前面的示例中，它是由连接时的新客户端引起的），我们可以使用`socket.broadcast.emit`。

让我们向新用户发送一条欢迎消息，并向其他客户通报他/她的加入情况。因此，在您的`app.js`文件中，在客户端连接时向他发送一条欢迎消息并向所有其他人广播连接的客户端号码。

```javascript
var app = require('express')();
var http = require('http').Server(app);
var io = require('socket.io')(http);

app.get('/', function(req, res){
   res.sendFile('E:/test/index.html');
});
var clients = 0;

io.on('connection', function(socket){
   clients++;
   socket.emit('newclientconnect',{ description: 'Hey, welcome!'});
   socket.broadcast.emit('newclientconnect',{ description: clients + ' clients connected!'})
   socket.on('disconnect', function () {
      clients--;
      socket.broadcast.emit('newclientconnect',{ description: clients + ' clients connected!'})
   });
});
http.listen(3000, function(){
   console.log('listening on localhost:3000');
});
```

和你的html来处理这个事件 -

```html
<!DOCTYPE html>
<html>
   <head><title>Hello world</title></head>
   <script src="/socket.io/socket.io.js"></script>
   <script>
      var socket = io();
      socket.on('newclientconnect',function(data){
               document.body.innerHTML = '';
               document.write(data.description);
      });
   </script>
   <body>Hello world</body>
</html>
```

现在，最新的客户端会收到一条欢迎消息，其他客户端会收到当前连接到服务器的客户端数量。