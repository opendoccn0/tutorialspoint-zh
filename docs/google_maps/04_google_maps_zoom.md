# 谷歌地图 - 缩放

* * *

## 增加/减少缩放值

您可以通过修改地图选项中**缩放**属性的值来增大或减小地图的缩放值。

### 句法

我们可以使用缩放选项来增加或减少地图的缩放值。下面给出的是更改当前地图的缩放值的语法。

```
var mapOptions = {
   zoom:required zoom value
};

```

## 示例：缩放 6

以下代码将显示 Vishakhapatnam 城市的路线图，缩放值为 6。

[*现场演示*](http://tpcg.io/es8Hsp) *```
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap() {

            var mapOptions = {
               center:new google.maps.LatLng(17.609993, 83.221436),
               zoom:6,
               mapTypeId:google.maps.MapTypeId.*ROADMAP*
            };

            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "sample" style = "width:587px; height:400px;"></div>
   </body>

</html>

```

它将产生以下输出 -

[/google_maps/src/zoom_6.htm](/google_maps/src/zoom_6.htm)

## 示例：缩放 10

以下代码将显示 Vishakhapatnam 城市的路线图，缩放值为 10。

[*现场演示*](http://tpcg.io/fW9W1A) *```
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap() {

            var mapOptions = {
               center:new google.maps.LatLng(17.609993, 83.221436),
               zoom:10,
               mapTypeId:google.maps.MapTypeId.*ROADMAP*
            };

            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "sample" style = "width:587px; height:400px;"></div>
   </body>

</html>

```

它将产生以下输出 -

[/google_maps/src/zoom_10.htm](/google_maps/src/zoom_10.htm)**