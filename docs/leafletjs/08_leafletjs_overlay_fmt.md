# LeafletJS - 覆盖

除了地图叠加之外，您还可以在 Leaflet 应用程序中使用图像、视频叠加。在本章中，我们将了解如何使用此类覆盖。

## 图像叠加

请按照以下步骤使用图像叠加。

### 步骤 1
通过传递元素（字符串或对象）和地图选项（可选）来创建地图对象。

### 步骤 2
通过传递所需图块的 URL 创建一个 `Layer` 对象。

### 步骤 3
使用 `Map` 类的 `addLayer()` 方法将图层对象添加到地图。

### 步骤 4
使用 `L.imageOverlay()` 创建图像叠加。传递图像的 URL 和表示图像边界的对象，如下所示。

```javascript
// Creating Image overlay
var imageUrl = 'tpPoster.jpg';
var imageBounds = [[17.342761, 78.552432], [16.396553, 80.727725]];
var overlay = L.imageOverlay(imageUrl, imageBounds);
```

### 步骤 5
使用 `imageOverlay` 类的 `addTo()` 方法将叠加层添加到地图，如下所示。

```javascript
// Adding overlay to the map
overlay.addTo(map);
```

### 例子

下面的代码演示了图像叠加的用法。

```html
<!DOCTYPE html>
<html>
   <head>
      <title>Image Overlay Example</title>
      <link rel = "stylesheet" href = "http://cdn.leafletjs.com/leaflet-0.7.3/leaflet.css"/>
      <script src = "http://cdn.leafletjs.com/leaflet-0.7.3/leaflet.js"></script>
   </head>

<body>
      <div id = "map" style = "width:900px; height:580px"></div>
      <script>
         // Creating map options
         var mapOptions = {
            center: [17.342761, 78.552432],
            zoom: 8
         }
         var map = new L.map('map', mapOptions); // Creating a map object

         // Creating a Layer object
         var layer = new L.TileLayer('http://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png');
         map.addLayer(layer);  // Adding layer to the map

         // Creating Image overlay
         var imageUrl = 'tpPoster.jpg';
         var imageBounds = [[17.342761, 78.552432], [16.396553, 80.727725]];
         var overlay = L.imageOverlay(imageUrl, imageBounds);
         overlay.addTo(map);
      </script>
   </body>

</html>
```

它生成以下输出 -

![覆盖](img/3070136170dbdeddeef22d91207d4618.png)

## 视频叠加

请按照以下步骤使用视频叠加。

### 步骤 1
通过传递元素（字符串或对象）和地图选项（可选）来创建地图对象。

### 步骤 2
通过传递所需图块的 URL 创建一个 `Layer` 对象。

### 步骤 3
使用 `Map` 类的 `addLayer()` 方法将图层对象添加到地图。

### 步骤 4
使用 `L.videoOverlay()` 创建视频叠加。传递视频的 URL 和表示视频边界的对象，如下所示。

```javascript
// Creating Video overlay
var videoUrl = 'https://www.mapbox.com/bites/00188/patricia_NASA.mp4';
var videoBounds = [[17.342761, 78.552432], [16.396553, 80.727725]];
var overlay = L.videoOverlay(videoUrl, videoBounds);
```

### 步骤 5
使用 `videoOverlay` 类的 `addTo()` 方法将叠加层添加到地图，如下所示。

```javascript
// Adding overlay to the map
overlay.addTo(map);
```

### 例子

下面的代码演示了视频叠加的用法。

```html
<!DOCTYPE html>
<html>
   <head>
      <title>Video Overlay Example</title>
      <link rel = "stylesheet" href = "http://cdn.leafletjs.com/leaflet-0.7.3/leaflet.css"/>
      <script src = "http://cdn.leafletjs.com/leaflet-0.7.3/leaflet.js"></script>
   </head>

<body>
      <div id = "map" style = "width:900px; height:580px"></div>
      <script>
         // Creating map options
         var mapOptions = {
            center: [17.342761, 78.552432],
            zoom: 8
         }
         var map = new L.map('map', mapOptions); // Creating a map object

         // Creating a Layer object
         var layer = new L.TileLayer('http://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png');
         map.addLayer(layer);  // Adding layer to the map

         // Creating Video overlay
         var videoUrl = 'https://www.mapbox.com/bites/00188/patricia_NASA.mp4';
         var videoBounds = [[17.342761, 78.552432], [16.396553, 80.727725]];
         var overlay = L.videoOverlay(videoUrl, videoBounds);
         overlay.addTo(map);
      </script>
   </body>

</html>
```

它生成以下输出 -

![覆盖](img/3070136170dbdeddeef22d91207d4618.png)