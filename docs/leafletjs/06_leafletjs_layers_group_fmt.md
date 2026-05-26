# LeafletJS - 图层组

## 层组

使用图层组，您可以将多个图层添加到地图并将它们作为单个图层进行管理。

按照下面给出的步骤创建`LayerGroup`并将其添加到地图中。

**步骤 1** - 通过传递 `<div>` 元素（字符串或对象）和地图选项（可选）来创建 `地图` 对象。

**步骤 2** - 通过传递所需图块的 URL 创建一个 `Layer` 对象。

**步骤 3** - 使用 `Map` 类的 `addLayer()` 方法将图层对象添加到地图。

**步骤 4** - 通过实例化相应的类来创建所需的元素（图层），例如标记、多边形、圆形等，如下所示。

```javascript
// Creating markers
var hydMarker = new L.Marker([17.385044, 78.486671]);
var vskpMarker = new L.Marker([17.686816, 83.218482]);
var vjwdMarker = new L.Marker([16.506174, 80.648015]);

// Creating latlng object
var latlngs = [
   [17.385044, 78.486671],
   [16.506174, 80.648015],
   [17.686816, 83.218482]
];
// Creating a polygon
var polygon = L.polygon(latlngs, {color: 'red'});
```

**步骤 5** - 使用 `l.layerGroup()` 创建图层组。传递上面创建的标记、多边形等，如下图。

```javascript
// Creating layer group
var layerGroup = L.layerGroup([hydMarker, vskpMarker, vjwdMarker, polygon]);
```

**步骤 6** - 使用 `addTo()` 方法添加在上一步中创建的图层组。

```javascript
// Adding layer group to map
layerGroup.addTo(map);
```

### 例子

以下代码创建一个包含 3 个标记和一个多边形的图层组，并将其添加到地图中。

```html
<!DOCTYPE html>
<html>
   <head>
      <title>Leaflet Layer Group</title>
      <link rel = "stylesheet" href = "http://cdn.leafletjs.com/leaflet-0.7.3/leaflet.css"/>
      <script src = "http://cdn.leafletjs.com/leaflet-0.7.3/leaflet.js"></script>
   </head>

   <body>
      <div id = "map" style = "width: 900px; height: 580px"></div>
      <script>
         // Creating map options
         var mapOptions = {
            center: [17.385044, 78.486671],
            zoom: 7
         }
         var map = new L.map('map', mapOptions); // Creating a map object

         // Creating a Layer object
         var layer = new L.TileLayer('http://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png');
         map.addLayer(layer);      // Adding layer to the map

         // Creating markers
         var hydMarker = new L.Marker([17.385044, 78.486671]);
         var vskpMarker = new L.Marker([17.686816, 83.218482]);
         var vjwdMarker = new L.Marker([16.506174, 80.648015]);

         // Creating latlng object
         var latlngs = [
            [17.385044, 78.486671],
            [16.506174, 80.648015],
            [17.686816, 83.218482]
         ];
         // Creating a polygon
         var polygon = L.polygon(latlngs, {color: 'red'});

         // Creating layer group
         var layerGroup = L.layerGroup([hydMarker, vskpMarker, vjwdMarker, polygon]);
         layerGroup.addTo(map);    // Adding layer group to map
      </script>
   </body>

</html>
```

它生成以下输出 -

![图层组图](img/24ba0eef257f301cc2ff429de99d922f.png)

### 添加图层（元素）

您可以使用 `addLayer()` 方法将图层添加到要素组。对于此方法，您需要传递要添加的元素。

您可以添加一个以海得拉巴市为中心的圆圈。

```javascript
// Creating a circle
var circle = L.circle([16.506174, 80.648015], 50000, {color: 'red', fillColor:
   '#f03', fillOpacity: 0} );

// Adding circle to the layer group
layerGroup.addLayer(circle);
```

它将产生以下输出。-

![添加图层组地图](img/0b6309ead628ebf51e33a86a04d94c69.png)

### 删除层（元素）

您可以使用 `removeLayer()` 方法从要素组中删除图层。对于此方法，您需要传递要删除的元素。

您可以删除名为 Vijayawada 的城市上的标记，如下所示。

```javascript
// Removing layer from map
layerGroup.removeLayer(vjwdMarker);
```

它将产生以下输出 -

![删除图层图](img/28875a20759edbca7adfbe2531be6d2d.png)

## 功能组

它与 `LayerGroup` 类似，但它允许鼠标事件并将弹出窗口绑定到它。您还可以使用 `setStyle()` 方法为整个组设置样式。

按照下面给出的步骤创建要素组并将其添加到地图中。

**步骤 1** - 通过传递 `<div>` 元素（字符串或对象）和地图选项（可选）来创建 `地图` 对象。

**步骤 2** - 通过传递所需图块的 URL 创建一个 `Layer` 对象。

**步骤 3** - 使用 `Map` 类的 `addLayer()` 方法将图层对象添加到地图。

**步骤 4** - 通过实例化相应的类来创建所需的元素（图层），例如标记、多边形和圆形，如下所示。

```javascript
// Creating markers
var hydMarker = new L.Marker([17.385044, 78.486671]);
var vskpMarker = new L.Marker([17.686816, 83.218482]);
var vjwdMarker = new L.Marker([16.506174, 80.648015]);

// Creating latlng object
var latlngs = [
   [17.385044, 78.486671],
   [16.506174, 80.648015],
   [17.686816, 83.218482]
];
// Creating a polygon
var polygon = L.polygon(latlngs, {color: 'red'});
```

**步骤 5** - 使用 `l.featureGroup()` 创建功能组。传递上面创建的标记、多边形等，如下图。

```javascript
// Creating feature group
var featureGroup = L.featureGroup([hydMarker, vskpMarker, vjwdMarker, polygon]);
```

**步骤 6** - 如果将样式设置为功能组，它将应用于该组中的每个元素（图层）。您可以使用 `setStyle()` 方法来执行此操作，并且对于此方法，您需要将值传递给颜色和不透明度等选项。

将样式设置为在上述步骤中创建的特征组。

```javascript
// Setting style to the feature group
featureGroup.setStyle({color:'blue',opacity:.5});
```

**步骤 7** - 使用 `bindPopup()` 方法绑定弹出窗口，如下所示。

```javascript
// Binding popup to the feature group
featureGroup.bindPopup("Feature Group");
```

**步骤 8** - 使用 `addTo()` 方法添加在上一步中创建的功能组。

```javascript
// Adding layer group to map
featureGroup.addTo(map);
```

### 例子

以下代码创建一个包含 3 个标记和一个多边形的要素组，并将其添加到地图中。

```html
<!DOCTYPE html>
<html>
   <head>
      <title>Leaflet Feature Group</title>
      <link rel = "stylesheet" href = "http://cdn.leafletjs.com/leaflet-0.7.3/leaflet.css"/>
      <script src = "http://cdn.leafletjs.com/leaflet-0.7.3/leaflet.js"></script>
   </head>

   <body>
      <div id = "map" style = "width:900px; height:580px"></div>
      <script>
         // Creating map options
         var mapOptions = {
            center: [17.385044, 78.486671],
            zoom: 7
         }
         var map = new L.map('map', mapOptions); // Creating a map object

         // Creating a Layer object
         var layer = new L.TileLayer('http://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png');
         map.addLayer(layer);      // Adding layer to the map

         // Creating markers
         var hydMarker = new L.Marker([17.385044, 78.486671]);
         var vskpMarker = new L.Marker([17.686816, 83.218482]);
         var vjwdMarker = new L.Marker([16.506174, 80.648015]);

         // Creating latlng object
         var latlngs = [
            [17.385044, 78.486671],
            [16.506174, 80.648015],
            [17.686816, 83.218482]
         ];
         var polygon = L.polygon(latlngs, {color: 'red'}); // Creating a polygon

         // Creating feature group
         var featureGroup = L.featureGroup([hydMarker, vskpMarker, vjwdMarker, polygon]);
         featureGroup.setStyle({color:'blue',opacity:.5});
         featureGroup.bindPopup("Feature Group");
         featureGroup.addTo(map);      // Adding layer group to map
      </script>
   </body>

</html>
```

它生成以下输出 -

![添加图层组地图](img/bf9f9571b3cc771367dc2df4ed0a402f.png)