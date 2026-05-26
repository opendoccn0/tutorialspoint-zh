# FuelPHP - 活动

事件是程序识别的可以由程序本身处理的动作或事件。例如，我们可以定义一个名为`my_fuel_event`的操作或事件，然后在调用该事件`my_fuel_event`时执行一些工作。FuelPHP提供了`Event`类来处理应用程序中的事件。

## 系统事件

FuelPHP定义了一些事件，每当应用程序调用或触发定义的事件时，我们都可以通过这些事件执行一些工作。此帮助正在更改FuelPHP的Behave，而不更改FuelPHP的核心代码文件。预定义事件如下：

*   `app_created` - FuelPHP框架初始化后将触发此事件。
*   `request_created` - 在伪造新的`Request`对象后将触发此事件。
*   `request_started` - 当请求执行请求时将触发此事件。
*   `controller_started` - 该事件将在调用控制器`before()`方法之前触发。
*   `controller_finished` - 调用控制器`after()`方法并收到响应后将触发此事件。
*   `response_created` - 在伪造新的`Response`对象后将触发此事件。
*   `request_finished` - 当请求执行完成并收到响应时将触发此事件。
*   `shutdown` - 在处理主请求并发送输出后将触发此事件。

我们可以在特殊配置文件`fuel/app/config/events.php`中处理事件，如下所示：

```php
<?php  
   return array ( 
      'fuelphp' => array ( 
         'app_created' => function() { 
            // After FuelPHP initialised
         }, 
         'request_created' => function() { 
            // After Request forged 
         }, 
         'request_started' => function() { 
            // Request is requested 
         }, 
         'controller_started' => function() { 
            // Before controllers before() method called 
         }, 
         'controller_finished' => function() { 
            // After controllers after() method called 
         }, 
         'response_created' => function() { 
            // After Response forged 
         }, 
         'request_finished' => function() { 
            // Request is complete and Response received 
         }, 
         'shutdown' => function() { 
            // Output has been send out 
         }, 
      ), 
   );
```

## 事件方法

`Event`类提供注册、取消注册和触发事件的方法。它们如下：

### `register()`

`register`方法允许文件注册一个对象，该对象将在调用`trigger`方法时运行。

```php
$my_event_code = function() { 
   echo 'my event'; 
} 
Event::register('my_event', $my_event_code);
```

### `unregister()`

`unregister`方法允许文件取消注册在调用`trigger`方法时将运行的对象。

```php
Event::unregister('my_event', $my_event_code);
```

### `trigger()`

`trigger`方法用于触发或激活通过`register`方法关联的回调。

```php
Event::trigger('my_event');
```

### `has_events()`

`has_events`方法可用，因此您可以检查特定的注册事件是否有触发器。

```php
Event::has_events('my_event');
```

### `forge()`

`forge`方法返回一个新的事件对象。

```php
$event = Event::forge();
```

### `instance()`

`instance`方法返回一个新的事件对象单例。

```php
$event = Event::instance('event_instance');
```