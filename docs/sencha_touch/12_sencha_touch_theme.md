# Sencha Touch - 主题

* * *

Sencha Touch 提供了许多可在您的应用程序中使用的主题。您可以添加不同的主题来代替经典主题，并根据我们用于应用程序的设备查看输出的差异。只需替换主题 CSS 文件即可完成此操作，如以下示例中所述。

## 桌面主题

考虑您的第一个 Hello World 应用程序。应用程序中的以下 CSS 用于桌面主题。

```
https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/sencha-touch.css

```

要查看效果，请尝试以下程序 -

[*现场演示*](http://tpcg.io/Yk7Xgl) *```
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/sencha-touch.css" rel = "stylesheet" />
      <script type="text/javascript" src = "https://cdn.sencha.com/touch/sencha-touch-2.4.2/sencha-touch-all.js"></script>
      <script type = "text/javascript">
         Ext.application({
            name: 'Sencha',
            launch: function() {
               Ext.create("Ext.tab.Panel", {
                  fullscreen: true,
                  items: [{
                     title: 'Home',
                     iconCls: 'home',
                     html: 'Welcome to sencha touch'
                  }]
               });
            }
         });
      </script>
   </head>
</html>

```

这将产生以下结果 -

[/sencha_touch/src/desktop_theme.htm](/sencha_touch/src/desktop_theme.htm)

## Windows 主题

考虑您的第一个 Hello World 应用程序。从应用程序中删除以下 CSS -

```
https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/sencha-touch.css

```

添加以下 CSS 以使用 Windows 主题。

```
https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/wp.css

```

要查看效果，请尝试以下程序 -

[*现场演示*](http://tpcg.io/s4I0Ka) *```
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/wp.css" rel = "stylesheet" />
      <script type = "text/javascript" src = "https://cdn.sencha.com/touch/sencha-touch-2.4.2/sencha-touch-all.js"></script>
      <script type = "text/javascript">
         Ext.application({
            name: 'Sencha',
            launch: function() {
               Ext.create("Ext.tab.Panel", {
                  fullscreen: true,
                  items: [{
                     title: 'Home',
                     iconCls: 'home',
                     html: 'Welcome to sencha touch'
                  }]
               });
            }
         });
      </script>
   </head>
</html>

```

这将产生以下结果 -

[/sencha_touch/src/windows_theme.htm](/sencha_touch/src/windows_theme.htm)

## IOS主题

考虑您的第一个 Hello World 应用程序。从应用程序中删除以下 CSS。

```
https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/sencha-touch.css

```

添加以下 CSS 以使用 Windows 主题

```
https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/cupertino.css

```

要查看效果，请尝试以下程序 -

[*现场演示*](http://tpcg.io/FCnau1) *```
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/cupertino.css" rel = "stylesheet" />
      <script type = "text/javascript" src = "https://cdn.sencha.com/touch/sencha-touch-2.4.2/sencha-touch-all.js"></script>
      <script type = "text/javascript">
         Ext.application({
            name: 'Sencha',
            launch: function() {
               Ext.create("Ext.tab.Panel", {
                  fullscreen: true,
                  items: [{
                     title: 'Home',
                     iconCls: 'home',
                     html: 'Welcome to sencha touch'
                  }]
               });
            }
         });
      </script>
   </head>
</html>

```

这将产生以下结果 -

[/sencha_touch/src/ios_theme.htm](/sencha_touch/src/ios_theme.htm)

## iOS经典主题

考虑您的第一个 Hello World 应用程序。从应用程序中删除以下 CSS -

```
https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/sencha-touch.css

```

添加以下 CSS 以使用 Windows 主题 -

```
https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/cupertino-classic.css

```

要查看效果，请尝试以下程序 -

[*现场演示*](http://tpcg.io/ROa9bA) *```
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/cupertino-classic.css" rel = "stylesheet" />
      <script type = "text/javascript" src = "https://cdn.sencha.com/touch/sencha-touch-2.4.2/sencha-touch-all.js"></script>
      <script type = "text/javascript">
         Ext.application({
            name: 'Sencha',
            launch: function() {
               Ext.create("Ext.tab.Panel", {
                  fullscreen: true,
                  items: [{
                     title: 'Home',
                     iconCls: 'home',
                     html: 'Welcome to sencha touch'
                  }]
               });
            }
         });
      </script>
   </head>
</html>

```

这将产生以下结果 -

[/sencha_touch/src/ios_classic_theme.htm](/sencha_touch/src/ios_classic_theme.htm)

## 安卓主题

考虑您的第一个 Hello World 应用程序。从应用程序中删除以下 CSS。

```
https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/sencha-touch.css

```

添加以下 CSS 以使用 Windows 主题。

```
https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/mountainview.css

```

要查看效果，请尝试以下程序 -

[*现场演示*](http://tpcg.io/hyrce6) *```
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/mountainview.css" rel = "stylesheet" />
      <script type = "text/javascript" src = "https://cdn.sencha.com/touch/sencha-touch-2.4.2/sencha-touch-all.js"></script>
      <script type = "text/javascript">
         Ext.application({
            name: 'Sencha',
            launch: function() {
               Ext.create("Ext.tab.Panel", {
                  fullscreen: true,
                  items: [{
                     title: 'Home',
                     iconCls: 'home',
                     html: 'Welcome to sencha touch'
                  }]
               });
            }
         });
      </script>
   </head>
</html>

```

这将产生以下结果 -

[/sencha_touch/src/android_theme.htm](/sencha_touch/src/android_theme.htm)

## 黑莓主题

考虑您的第一个 Hello World 应用程序。从应用程序中删除以下 CSS。

```
https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/sencha-touch.css

```

添加以下 CSS 以使用 Windows 主题。

```
https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/bb10.css

```

要查看效果，请尝试以下程序 -

[*现场演示*](http://tpcg.io/GI6g7e) *```
<!DOCTYPE html>
<html>
   <head>
      <link href = "https://cdn.sencha.com/touch/sencha-touch-2.4.2/resources/css/bb10.css" rel = "stylesheet" />
      <script type = "text/javascript" src = "https://cdn.sencha.com/touch/sencha-touch-2.4.2/sencha-touch-all.js"></script>
      <script type = "text/javascript">
         Ext.application({
            name: 'Sencha',
            launch: function() {
               Ext.create("Ext.tab.Panel", {
                  fullscreen: true,
                  items: [{
                     title: 'Home',
                     iconCls: 'home',
                     html: 'Welcome to sencha touch'
                  }]
               });
            }
         });
      </script>
   </head>
</html>

```

这将产生以下结果 -

[/sencha_touch/src/bb_theme.htm](/sencha_touch/src/bb_theme.htm)******