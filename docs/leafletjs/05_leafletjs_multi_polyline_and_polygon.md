# LeafletJS - 多段线和多边形

* * *

在上一章中，我们学习了如何添加圆形、多边形、矩形、折线等各种形状。在本章中，我们将讨论如何添加多个多边形、多个矩形和折线。

## 多段线

要使用 Leaflet JavaScript 库在地图上绘制多段线叠加层，请按照以下步骤操作 -

**步骤 1** -通过传递 <div>*元素（字符串或对象）和地图选项（可选）来创建***地图**对象。

 ***步骤 2** -通过传递所需图块的 URL创建一个**Layer对象。**

**步骤 3 - 使用****Map类的****addLayer()**方法将图层对象添加到地图。

 ****步骤 4** - 创建一个 latlangs 变量来保存绘制多段线的点。

```
// Creating latlng object
var latlang = [
   [[17.385044, 78.486671], [16.506174, 80.648015], [17.686816, 83.218482]],
   [[13.082680, 80.270718], [12.971599, 77.594563],[15.828126, 78.037279]]
];

```

**步骤 5 - 使用****L.multiPolyline()**函数创建多段线。将位置作为变量传递以绘制多段线以及指定线条颜色和粗细的选项。

```
// Creating multi polyline options
var multiPolyLineOptions = {color:'red'};

// Creating multi polylines
var multipolyline = L.multiPolyline(latlang , multiPolyLineOptions);

```

**步骤 6 - 使用****Multipolyline类的****addTo()**方法将多段线添加到地图。

 **```
// Adding multi polyline to map
multipolyline.addTo(map);

```

### 例子

以下是绘制覆盖海得拉巴、维杰亚瓦达和维沙卡帕特南等城市的多段线的代码；以及库努尔、班加罗尔和金奈。

```
<!DOCTYPE html>
<html>
   <head>
      <title>Leaflet Multi Polylines</title>
      <link rel = "stylesheet" href = "http://cdn.leafletjs.com/leaflet-0.7.3/leaflet.css"/>
      <script src = "http://cdn.leafletjs.com/leaflet-0.7.3/leaflet.js"></script>
   </head>

   <body>
      <div id = "map" style = "width: 900px; height: 580px"></div>
      <script>
         // Creating map options
         var mapOptions = {
            center: [16.506174, 80.648015],
            zoom: 7
         }
         // Creating a map object
         var map = new L.map('map', mapOptions);

         // Creating a Layer object
         var layer = new L.TileLayer('http://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png');

         // Adding layer to the map
         map.addLayer(layer);

         // Creating latlng object
         var latlang = [
            [[17.385044, 78.486671], [16.506174, 80.648015], [17.686816, 83.218482]],
            [[13.082680, 80.270718], [12.971599, 77.594563],[15.828126, 78.037279]]
         ];

         // Creating poly line options
         var multiPolyLineOptions = {color:'red'};

         // Creating multi poly-lines
         var multipolyline = L.multiPolyline(latlang , multiPolyLineOptions);

         // Adding multi poly-line to map
         multipolyline.addTo(map);
      </script>
   </body>

</html>

```

它生成以下输出 -

![多折线地图](img/30400c0088acf16ce166f7cf16987d37.png)

## 多多边形

要使用 Leaflet JavaScript 库在地图上绘制多多边形叠加层，请按照以下步骤操作 -

**步骤 1** -通过传递 <div>*元素（字符串或对象）和地图选项（可选）来创建***地图**对象。

 ***步骤 2** -通过传递所需图块的 URL创建一个**Layer对象。**

**步骤 3 - 使用****Map类的****addLayer()**方法将图层对象添加到地图。

 ****步骤 4** - 创建一个 latlangs 变量来保存绘制多多边形的点。

```
// Creating latlng object
var latlang = [
   [[17.385044, 78.486671], [16.506174, 80.648015], [17.686816, 83.218482]],
   [[13.082680, 80.270718], [12.971599, 77.594563],[15.828126, 78.037279]]
];

```

**步骤 5 - 使用****L.multiPolygon()**函数创建多多边形。将位置作为变量传递以绘制多边形，并传递一个选项以指定线条的颜色和粗细。

```
// Creating multi polygon options
var multiPolygonOptions = {color:'red'};

// Creating multi polygon
var multipolygon = L.multiPolygon(latlang , multiPolygonOptions);

```

**步骤 6 - 使用****MultiPolygon类的****addTo()**方法将多多边形添加到地图。

 **```
// Adding multi polygon to map
multipolygon.addTo(map);

```

### 例子

以下是绘制连接海得拉巴、维杰亚瓦达和维沙卡帕特南等城市的多边形的代码；以及库努尔、班加罗尔和金奈。

```
<!DOCTYPE html>
<html>
   <head>
      <title>Leaflet Multi Polygons</title>
      <link rel = "stylesheet" href = "http://cdn.leafletjs.com/leaflet-0.7.3/leaflet.css"/>
      <script src = "http://cdn.leafletjs.com/leaflet-0.7.3/leaflet.js"></script>
   </head>

   <body>
      <div id = "map" style = "width: 900px; height: 580px"></div>
      <script>
         // Creating map options
         var mapOptions = {
            center: [16.506174, 80.648015],
            zoom: 7
         }
         // Creating a map object
         var map = new L.map('map', mapOptions);

         // Creating a Layer object
         var layer = new L.TileLayer('http://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png');

         // Adding layer to the map
         map.addLayer(layer);

         // Creating latlng object
         var latlang = [
            [[17.385044, 78.486671], [16.506174, 80.648015], [17.686816, 83.218482]],
            [[13.082680, 80.270718], [12.971599, 77.594563],[15.828126, 78.037279]]
         ];
         // Creating multi polygon options
         var multiPolygonOptions = {color:'red', weight:8};

         // Creating multi polygons
         var multipolygon = L.multiPolygon(latlang , multiPolygonOptions);

         // Adding multi polygon to map
         multipolygon.addTo(map);
      </script>
   </body>

</html>

```

它生成以下输出 -

![多多边形地图](img/c580aeb3c828d228550cc3d4248a6fcd.png)**********