# Google AMP - Timeago

* * *

Timeago 将通过与过去进行比较来提供时间戳详细信息，例如“x”小时前。在本章中，我们将详细讨论此功能。

要在我们的工作中插入此功能，我们需要将下面给出的脚本添加到 .html 页面 -

```
<script async custom-element = "amp-timeago" 
   src = "https://cdn.ampproject.org/v0/amp-timeago-0.1.js">
</script>

```

amp-timeago 标签如下所示 -

```
<amp-timeago layout = "fixed" width = "160" height = "20" 
   datetime = "2018-10-01T00:37:33.809Z"
   locale = "en">Monday 01 October 2018 00.37 
</amp-timeago>

```

让我们借助一个工作示例来理解这一点，如下所示 -

## 例子

```
<!doctype html>
<html amp lang = "en">
   <head>
      <meta charset = "utf-8">
      <script async src = "https://cdn.ampproject.org/v0.js"></script>
      <title>Google AMP - TimeAgo</title>

      <link rel = "canonical" href = " http://example.ampproject.org/article-metadata.html">

      <meta name = "viewport" content = "width = device-width,minimum-scale = 1,initial- scale = 1">

      <style amp-boilerplate>
         body{
            -webkit-animation:-amp-start 8s steps(1,end) 
            0s 1 normal both;-moz-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;-ms-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;animation:
            -amp-start 8s steps(1,end) 0s 1 normal both
         }
         @-webkit-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-moz-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-ms-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-o-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}
      </style>
      <noscript>
         <style amp-boilerplate>
            body{
            -webkit-animation:none;-moz-animation:none;-ms
            -animation:none;animation:none
         }
         </style>
      </noscript>

      <script async custom-element="amp-timeago" 
         src = "https://cdn.ampproject.org/v0/amp-timeago-0.1.js">
      </script>
   </head>
   <body>
      <h1>Google AMP - TimeAgo Example</h1>
      <amp-timeago 
         layout = "fixed" 
         width = "160"
         height = "20"
         datetime = "2018-10-01T00:37:33.809Z"
         locale = "en">Monday 01 October 2018 00.37
      </amp-timeago>
   </body>
</html>

```

## 输出

![Timeago 的示例代码](img/a216ee6dab88f6681f43afd85e2b6ea1.png)

默认情况下，区域设置设置为 en。我们可以根据需要更改相同的内容并在区域设置中显示 timeago。下表给出了可与 timeago 标签一起使用的区域设置。

| 先生编号 | 区域设置和描述 |
| 1 | **阿尔**阿拉伯 |
| 2 | **是**白俄罗斯语 |
| 3 | **是**白俄罗斯语 |
| 4 | **背景**保加利亚语 |
| 5 | **加州**加泰罗尼亚语 |
| 6 | **达**丹麦语 |
| 7 | **德**德语 |
| 8 | **埃尔**希腊语 |
| 9 | **zh**英语 |
| 10 | **简略**英语-简短 |
| 11 | **英语**西班牙语 |
| 12 | **欧洲联盟**巴斯克 |
| 13 | **菲**芬兰 |
| 14 | **FR**法语 |
| 15 | **他**希伯来语 |
| 16 | **胡**匈牙利 |
| 17 号 | **内BG**孟加拉语 |
| 18 | **HI**印地语 |
| 19 | **身份证号码**马来语 |
| 20 | **它**意大利语 |
| 21 | **贾**日本人 |
| 22 | **科**韩国人 |
| 23 | **毫升**马拉雅拉姆语 |
| 24 | **硝基苯**挪威博克马尔语 |
| 25 | **NL**荷兰语 |
| 26 | **硝基氮**挪威尼诺斯克语 |
| 27 | **PL**抛光 |
| 28 | **聚苯乙烯**葡萄牙语 |
| 29 | **罗**罗马尼亚语 |
| 30 | **茹**俄语 |
| 31 | **SV**瑞典 |
| 32 | **塔**泰米尔语 |
| 33 | **th**泰国 |
| 34 | **t**土耳其 |
| 35 | **英国**乌克兰 |
| 36 | **六**越南语 |
| 37 | **中文**中国人 |
| 38 | **中文**台湾 |

让我们使用下面给出的工作示例来讨论一些语言环境 -

## 例子

```
<!doctype html>
<html amp lang = "en">
   <head>
      <meta charset = "utf-8">
      <script async src = "https://cdn.ampproject.org/v0.js"></script>
      <title>Google AMP - TimeAgo Using Locale</title>
      <link rel = "canonical" href = "http://example.ampproject.org/article-metadata.html">
      <meta name = "viewport" content = "width = device-width,minimum-scale = 1, initial-scale = 1">

      <style amp-boilerplate>
         body{
            -webkit-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;-moz-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;-ms-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;animation:
            -amp-start 8s steps(1,end) 0s 1 normal both
            }
         @-webkit-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-moz-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-ms-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-o-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}
      </style>
      <noscript>
         <style amp-boilerplate>
            body{
               -webkit-animation:none;
               -moz-animation:none;-ms
               -animation:none;
               animation:none
            }
         </style>
      </noscript>
      <script async custom-element = "amp-timeago" 
         src = "https://cdn.ampproject.org/v0/amp-timeago-0.1.js">
      </script>
   </head>
   <body>
      <h1>Google AMP - TimeAgo Example Using Locale</h1>

      <h3>Locale : Russian</h3>
      <amp-timeago layout = "fixed" 
         width = "160" height = "20" 
         datetime = "2018-10-01T00:37:33.809Z"
         locale = "ru">

         Monday 01 October 2018 00.37
      </amp-timeago>

      <h3>Locale : Korean</h3>
      <amp-timeago 
         layout = "fixed" 
         width = "160"
         height = "20"
         datetime = "2018-10-01T00:37:33.809Z"
         locale = "ko">
            Monday 01 October 2018 00.37
      </amp-timeago>
      <h3>Locale : Hindi</h3>

      <amp-timeago 
         layout = "fixed" 
         width = "160"
         height = "20"
         datetime = "2018-10-01T00:37:33.809Z"
         locale = "inHI">

         Monday 01 October 2018 00.37
      </amp-timeago>

      <h3>Locale : Spanish</h3>
      <amp-timeago 
         layout = "fixed" 
         width = "160"
         height = "20"
         datetime = "2018-10-01T00:37:33.809Z"
         locale = "es">

         Monday 01 October 2018 00.37
      </amp-timeago>

      <h3>Locale : French</h3>
      <amp-timeago 
         layout = "fixed" 
         width = "160"
         height = "20"
         datetime = "2018-10-01T00:37:33.809Z"
         locale = "fr">

         Monday 01 October 2018 00.3
         </amp-timeago>
   </body>
</html>

```

## 输出

上述代码的输出如下所示 -

![区域设置示例代码](img/060bf7f389600941bc870fe26c727f71.png)

如果需要更改“X 时间之前”的显示，我们可以使用 timeago 的“cutoff”属性。截止时间以秒为单位获取值以消除之前的显示。

让我们借助下面给出的工作示例来理解这一点 -

## 例子

```
<!doctype html>
<html amp lang = "en">
   <head>
      <meta charset = "utf-8">
      <script async src = "https://cdn.ampproject.org/v0.js"></script>
      <title>Google AMP - TimeAgo</title>
      <link rel = "canonical" href = "http://example.ampproject.org/article-metadata.html">
      <meta name = "viewport" content = "width = device-width,minimum-scale=1, initial-scale=1">

      <style amp-boilerplate>
         body{
            -webkit-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;-moz-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;-ms-animation:
            -amp-start 8s steps(1,end) 0s 1 normal both;animation:
            -amp-start 8s steps(1,end) 0s 1 normal both
         }
         @-webkit-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-moz-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-ms-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@-o-keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}@keyframes 
         -amp-start{from{visibility:hidden}to{visibility:visible}}
      </style>
      <noscript>
         <style amp-boilerplate>
            body{
               -webkit-animation:none;
               -moz-animation:none;
               -ms-animation:none;
               animation:none
            }
         </style>
      </noscript>

      <script async custom-element = "amp-timeago" 
         src = "https://cdn.ampproject.org/v0/amp-timeago-0.1.js">
      </script>
   </head>
   <body>
      <h1>Google AMP - TimeAgo Example</h1>
      <amp-timeago 
         layout = "fixed" 
         width = "160"
         height = "20"
         datetime = "2018-10-01T00:37:33.809Z"
         locale = "en"
         cutoff = "300">

         Monday 01 October 2018 00.37
      </amp-timeago>
   </body>
</html>

```

## 输出

![区域设置示例](img/2ea2e7c70c1f0a0ee39e57afe54e9f8f.png)