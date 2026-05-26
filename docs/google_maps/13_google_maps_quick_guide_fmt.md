# Google Maps - Quick Guide

## Google Maps - Getting Started

### What are Google Maps?

Google Maps is a free web mapping service by Google that provides various types of geographical information. Using Google Maps, one can.

*   Search for places or get directions from one place to another.
*   View and navigate through horizontal and vertical panoramic street level images of various cities around the world.
*   Get specific information like traffic at a particular point.

Google Maps provides an API using which you can customize the maps and the information displayed on them. This chapter explains how to load a simple Google Map on your web page using HTML and JavaScript.

### Steps to Load the Map on a Webpage

Follow the steps given below to load a map on your webpage −

#### Step 1 : Create an HTML Page

Create a basic HTML page with head and body tags as shown below −

```html
<!DOCTYPE html>
<html>
   <head>
   </head>
   <body>
   ..............
   </body>
</html>
```

#### Step 2 : Load the API

Load or include the Google Maps API using the script tag as shown below −

```html
<!DOCTYPE html>
<html>
   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>
   </head>
   <body>
   ..............
   </body>
</html>
```

#### Step 3 : Create the Container

To hold the map, we have to create a container element, generally the `<div>` tag (a generic container) is used for this purpose. Create a container element and define its dimensions as shown below −

```html
<div id = "sample" style = "width:900px; height:580px;"></div>
```

#### Step 4 : Map Options

Before initializing the map, we have to create a `mapOptions` object (it is created just like a literal) and set values for map initialization variables. A map has three main options, namely, `centre`, `zoom`, and `maptypeid`.

*   `centre` − Under this property, we have to specify the location where we want to centre the map. To pass the location, we have to create a `LatLng` object by passing the latitude and longitudes of the required location to the constructor.
*   `zoom` − Under this property, we have to specify the zoom level of the map.
*   `maptypeid`− Under this property, we have to specify the type of the map we want. Following are the types of maps provided by Google −
    *   `ROADMAP` (normal, default 2D map)
    *   `SATELLITE` (photographic map)
    *   `HYBRID` (combination of two or more other types)
    *   `TERRAIN` (map with mountains, rivers, etc.)

Within a function, say, `loadMap()`, create the `mapOptions` object and set the required values for center, zoom, and mapTypeId as shown below.

```javascript
function loadMap() {
   var mapOptions = {
      center:new google.maps.LatLng(17.240498, 82.287598), 
      zoom:9, 
      mapTypeId:google.maps.MapTypeId.ROADMAP
   };
}
```

#### Step 5 : Create a Map Object

You can create a map by instantiating the JavaScript class called `Map`. While instantiating this class, you have to pass an HTML container to hold the map and the map options for the required map. Create a map object as shown below.

```javascript
var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
```

#### Step 6 : load the map

Finally load the map by calling the `loadMap()` method or by adding DOM listener.

```javascript
google.maps.event.addDomListener(window, 'load', loadMap);
```
or
```html
<body onload = "loadMap()">
```

### Example

The following example shows how to load the roadmap of the city named Vishakhapatnam with a zoom value of 12.

[Live Demo](http://tpcg.io/1UUNea)

```html
<!DOCTYPE html>
<html>
   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>
      <script>
         function loadMap() {
            var mapOptions = {
               center:new google.maps.LatLng(17.609993, 83.221436), 
               zoom:12, 
               mapTypeId:google.maps.MapTypeId.ROADMAP
            };
            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
         }
         google.maps.event.addDomListener(window, 'load', loadMap);
      </script>
   </head>
   <body>
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>
</html>
```

It produces the following output −

[/google_maps/src/sample.htm](/google_maps/src/sample.htm)

## Google Maps - Types

In the previous chapter, we discussed how to load a basic map. Here, we will see how to select a required map type.

### Types of Maps

Google Maps provides four types of maps. They are −

*   `ROADMAP` − This is the default type. If you haven't chosen any of the types, this will be displayed. It shows the street view of the selected region.
*   `SATELLITE` − This is the map type that shows the satellite images of the selected region.
*   `HYBRID` − This map type shows the major streets on satellite images.
*   `TERRAIN` − This is the map type that shows the terrain and vegetation

#### Syntax

To select one of these map types, you have to mention the respective map type id in the map options as shown below −

```javascript
var mapOptions = {
   mapTypeId:google.maps.MapTypeId.Id of the required map type
};
```

### Roadmap

The following example shows how to select a map of type `ROADMAP` −

[Live Demo](http://tpcg.io/UeU9yc)

```html
<!DOCTYPE html>
<html>
   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>
      <script>
         function loadMap() {
            var mapOptions = {
               center:new google.maps.LatLng(17.609993, 83.221436),
               zoom:9,
               mapTypeId:google.maps.MapTypeId.ROADMAP
            };
            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
         }
         google.maps.event.addDomListener(window, 'load', loadMap);
      </script>
   </head>
   <body>
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>
</html>
```

It will produce the following output −

[/google_maps/src/roadmap.htm](/google_maps/src/roadmap.htm)

### Satellite

The following example shows how to select a map of type `SATELLITE` −

[Live Demo](http://tpcg.io/eYrgUH)

```html
<!DOCTYPE html>
<html>
   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>
      <script>
         function loadMap() {
            var mapOptions = {
                  center:new google.maps.LatLng(17.609993, 83.221436),
                  zoom:9,
                  mapTypeId:google.maps.MapTypeId.SATELLITE
            };
            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
         }
         google.maps.event.addDomListener(window, 'load', loadMap);
      </script>
   </head>
   <body>
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>
</html>
```

It will produce the following output −

[/google_maps/src/satellite.htm](/google_maps/src/satellite.htm)

### Hybrid

The following example shows how to select a map of type `HYBRID` −

[Live Demo](http://tpcg.io/32UwFL)

```html
<!DOCTYPE html>
<html>
   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>
      <script>
         function loadMap() {
            var mapOptions = {
               center:new google.maps.LatLng(17.609993, 83.221436),
               zoom:9,
               mapTypeId:google.maps.MapTypeId.HYBRID
            };
            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
         }
         google.maps.event.addDomListener(window, 'load', loadMap);
      </script>
   </head>
   <body>
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>
</html>
```

It will produce the following output −

[/google_maps/src/hybrid.htm](/google_maps/src/hybrid.htm)

## Terrain

以下示例展示了如何选择类型为 `TERRAIN` 的地图：

[在线演示](http://tpcg.io/DQS7U0)

```html
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap() {

            var mapOptions = {
               center:new google.maps.LatLng(17.609993, 83.221436),
               zoom:9,
               mapTypeId:google.maps.MapTypeId.TERRAIN
            };

            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
         }

         google.maps.event.addDomListener(window, 'load', loadMap);
      </script>

   </head>

   <body>
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

它将产生以下输出：

[/google_maps/src/terrain.htm](/google_maps/src/terrain.htm)

## 增加/减少缩放值

您可以通过修改地图选项中 `zoom` 属性的值来增加或减少地图的缩放值。

### 语法

我们可以使用 `zoom` 选项来增加或减少地图的缩放值。以下是更改当前地图缩放值的语法。

```
var mapOptions = {
   zoom: required zoom value
};
```

## 示例：缩放级别 6

以下代码将显示维沙卡帕特南市的路线图，缩放值为 6。

[在线演示](http://tpcg.io/es8Hsp)

```html
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap() {

            var mapOptions = {
               center:new google.maps.LatLng(17.609993, 83.221436),
               zoom:6,
               mapTypeId:google.maps.MapTypeId.ROADMAP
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

它将产生以下输出：

[/google_maps/src/zoom_6.htm](/google_maps/src/zoom_6.htm)

## 示例：缩放级别 10

以下代码将显示维沙卡帕特南市的路线图，缩放值为 10。

[在线演示](http://tpcg.io/fW9W1A)

```html
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap() {

            var mapOptions = {
               center:new google.maps.LatLng(17.609993, 83.221436),
               zoom:10,
               mapTypeId:google.maps.MapTypeId.ROADMAP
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

它将产生以下输出：

[/google_maps/src/zoom_10.htm](/google_maps/src/zoom_10.htm)

默认情况下，地图上显示的城市名称和选项名称将是英文的。如果需要，我们也可以用其他语言显示此类信息。此过程称为 **本地化**。在本章中，我们将学习如何本地化地图。

## 本地化地图

您可以通过在 URL 中指定 `language` 选项来自定义（本地化）地图的语言，如下所示。

```
<script src = "https://maps.googleapis.com/maps/api/js?language=zh-Hans"></script>
```

### 示例

以下是一个展示如何本地化 Google 地图的示例。这里您可以看到一个本地化为中文的中国路线图。

[在线演示](http://tpcg.io/4G9fo8)

```html
<!DOCTYPE html>
<html>
   <head>
      <script src = "https://maps.googleapis.com/maps/api/js?language=zh-Hans"></script>

      <script>
         function loadMap() {

            var mapOptions = {
               center:new google.maps.LatLng(32.870360, 101.645508),
               zoom:9, 
               mapTypeId:google.maps.MapTypeId.ROADMAP
            };

            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

### 输出

它将产生以下输出：

[/google_maps/src/google_maps_localizing.htm](/google_maps/src/google_maps_localizing.htm)

Google 地图提供了一个包含各种控件的用户界面，让用户可以与地图交互。我们可以添加、自定义和禁用这些控件。

## 默认控件

以下是 Google 地图提供的默认控件列表：

*   **缩放** - 默认情况下，会有一个带有 `+` 和 `−` 按钮的滑块用于增加和减少地图的缩放级别。此滑块将位于地图左侧的角落。
*   **平移** - 在缩放滑块上方，会有一个用于平移地图的平移控件。
*   **地图类型** - 您可以在地图的右上角找到此控件。它提供卫星、路线图和地形等地图类型选项。用户可以选择其中任何一种地图。
*   **街景** - 在平移图标和缩放滑块之间，有一个小人图标。用户可以拖动此图标并将其放置在特定位置以获取其街景视图。

### 示例

以下是一个您可以观察 Google 地图提供的默认 UI 控件的示例：

[/google_maps/src/map_with_default_controls.htm](/google_maps/src/map_with_default_controls.htm)

## 禁用 UI 默认控件

我们可以通过将地图选项中的 `disableDefaultUI` 值设置为 `true` 来简单地禁用 Google 地图提供的默认 UI 控件。

### 示例

以下示例展示了如何禁用 Google 地图提供的默认 UI 控件。

[在线演示](http://tpcg.io/4SVZOp)

```html
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap() {

            var mapOptions = {
               center:new google.maps.LatLng(17.609993, 83.221436),
               zoom:5,
               mapTypeId:google.maps.MapTypeId.ROADMAP,
               disableDefaultUI: true
            };

            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

它将产生以下输出：

[/google_maps/src/disabling_default_controls.htm](/google_maps/src/disabling_default_controls.htm)

## Enabling/Disabling All the Controls

In addition to these default controls, Google Maps also provides three more controls as listed below.

*   `Scale` − The `Scale` control displays a map scale element. This control is not enabled by default.
*   `Rotate` − The `Rotate` control contains a small circular icon which allows you to rotate maps containing oblique imagery. This control appears by default at the top left corner of the map. (See 45° Imagery for more information.)
*   `Overview` − To increase and decease the zoom level of the map, we have a slider with + and − buttons, by default. This slider is located at the left corner of the map.

In the map options, we can enable and disable any of the controls provided by Google Maps as shown below −
```
{
   panControl: boolean,
   zoomControl: boolean,
   mapTypeControl: boolean,
   scaleControl: boolean,
   streetViewControl: boolean,
   overviewMapControl: boolean
}
```

### Example

The following code shows how to enable all the controls −
[Live Demo](http://tpcg.io/J4FPJU)
```
<!DOCTYPE html>
<html>
   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>
      <script>
         function loadMap() {
            var mapOptions = {
               center:new google.maps.LatLng(19.373341, 78.662109),
               zoom:5,
               panControl: true,
               zoomControl: true,
               scaleControl: true,
               mapTypeControl:true,
               streetViewControl:true,
               overviewMapControl:true,
               rotateControl:true
            }
            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
         }
      </script>
   </head>
   <body onload = "loadMap()">
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>
</html>
```
It will produce the following output −
`/google_maps/src/enabling_all_controls.htm`

## Control Options

We can change the appearance of Google Maps controls using its control options. For example, the zoom control can be either reduced or enlarged in size. The `MapType` control appearance can be varied to a horizontal bar or a drop-down menu. Given below is a list of Control options for Zoom and MapType controls.

| Sr.No. | Control Name | Control Options |
| --- | --- | --- |
| 1 | Zoom control | `google.maps.ZoomControlStyle.SMALL`, `google.maps.ZoomControlStyle.LARGE`, `google.maps.ZoomControlStyle.DEFAULT` |
| 2 | MapType control | `google.maps.MapTypeControlStyle.HORIZONTAL_BAR`, `google.maps.MapTypeControlStyle.DROPDOWN_MENU`, `google.maps.MapTypeControlStyle.DEFAULT` |

### Example

The following example demonstrates how to use the control options −
[Live Demo](http://tpcg.io/kZm35G)
```
<!DOCTYPE html>
<html>
   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>
      <script>
         function loadMap() {
            var mapOptions = {
               center:new google.maps.LatLng(19.373341, 78.662109),
               zoom:5,
               mapTypeControl: true,
               mapTypeControlOptions: {
                  style: google.maps.MapTypeControlStyle.DROPDOWN_MENU, mapTypeIds: [
                     google.maps.MapTypeId.ROADMAP,
                     google.maps.MapTypeId.TERRAIN
                  ]
               },
               zoomControl: true,
               zoomControlOptions: {
                  style: google.maps.ZoomControlStyle.SMALL
               }
            }
            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
         }
      </script>
   </head>
   <body onload = "loadMap()">
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>
</html>
```
It produces the following output −
`/google_maps/src/control_options.htm`

## Control Positioning

You can change the position of the controls by adding the following line in the control options.
```
position:google.maps.ControlPosition.Desired_Position,
```
Here is the list of available positions where a control can be placed on a map −
*   `TOP_CENTER`
*   `TOP_LEFT`
*   `TOP_RIGHT`
*   `LEFT_TOP`
*   `RIGHT_TOP`
*   `LEFT_CENTER`
*   `RIGHT_CENTER`
*   `LEFT_BOTTOM`
*   `RIGHT_BOTTOM`
*   `BOTTOM_CENTER`
*   `BOTTOM_LEFT`
*   `BOTTOM_RIGHT`

### Example

The following example shows how to place the `MapTypeid` control at the top centre of the map and how to place the zoom control at the bottom centre of the map.
[Live Demo](http://tpcg.io/n9rMwT)
```
<!DOCTYPE html>
<html>
   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>
      <script>
         function loadMap() {
            var mapOptions = {
               center:new google.maps.LatLng(19.373341, 78.662109),
               zoom:5,
               mapTypeControl: true,
               mapTypeControlOptions: {
                  style: google.maps.MapTypeControlStyle.DROPDOWN_MENU,
                  position:google.maps.ControlPosition.TOP_CENTER,
                  mapTypeIds: [
                     google.maps.MapTypeId.ROADMAP,
                     google.maps.MapTypeId.TERRAIN
                  ]
               },
               zoomControl: true,
               zoomControlOptions: {
                  style: google.maps.ZoomControlStyle.SMALL,
                  position:google.maps.ControlPosition.BOTTOM_CENTER
               }
            }
            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
         }
      </script>
   </head>
   <body onload = "loadMap()">
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>
</html>
```
It produces the following output −
`/google_maps/src/control_position.htm`

We can draw objects on the map and bind them to a desired latitude and longitude. These are called overlays. Google Maps provides various overlays as shown below.
*   Markers
*   Polylines
*   Polygons
*   Circle and rectangle
*   Info window
*   Symbols

To mark a single location on the map, Google Maps provides `markers`. These markers use a standard symbol and these symbols can be customized. This chapter explains how to add markers, and how to customize, animate, and remove them.

## Adding a Simple Marker

You can add a simple marker to the map at a desired location by instantiating the marker class and specifying the position to be marked using `latlng`, as shown below.
```
var marker = new google.maps.Marker({
   position: new google.maps.LatLng(19.373341, 78.662109),
   map: map,
});
```

### Example

The following code sets the marker on the city Hyderabad (India).
[Live Demo](http://tpcg.io/xA1vfU)
```
<!DOCTYPE html>
<html>
   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>
      <script>
         function loadMap() {
            var mapOptions = {
               center:new google.maps.LatLng(19.373341, 78.662109),
               zoom:7
            }
            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);
            var marker = new google.maps.Marker({
               position: new google.maps.LatLng(17.088291, 78.442383),
               map: map,
            });
         }
      </script>
   </head>
   <body onload = "loadMap()">
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>
</html>
```
It produces the following output −
`/google_maps/src/adding_marker.htm`

## Animating the Marker

After adding a marker to the map, you can go further and add animations to it such as `bounce` and `drop`. The following code snippet shows how to add bounce and drop animations to a marker.

```
//To make the marker bounce
animation:google.maps.Animation.BOUNCE 

//To make the marker drop
animation:google.maps.Animation.Drop 
```

### Example

The following code sets the marker on the city Hyderabad with an added animation effect −

[Live Demo](http://tpcg.io/NM56XL)

```
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap() {

            var mapOptions = {
               center:new google.maps.LatLng(17.377631, 78.478603),
               zoom:5
            }

            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);

            var marker = new google.maps.Marker({
               position: new google.maps.LatLng(17.377631, 78.478603),
               map: map,
               animation:google.maps.Animation.Drop
            });
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

It produces the following output −

[/google_maps/src/animating_marker.htm](/google_maps/src/animating_marker.htm)

## Customizing the Marker

You can use your own icons instead of the default icon provided by Google Maps. Just set the icon as `icon:'ICON PATH'`. And you can make this icon draggable by setting `draggable:true`.

### Example

The following example shows how to customize the marker to a desired icon −

[Live Demo](http://tpcg.io/HSYYe6)

```
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap() {

            var mapOptions = {
               center:new google.maps.LatLng(17.377631, 78.478603),
               zoom:5
            }

            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);

            var marker = new google.maps.Marker({
               position: new google.maps.LatLng(17.377631, 78.478603),
               map: map,
               draggable:true,
               icon:'/scripts/img/logo-footer.png'
            });

            marker.setMap(map);
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

It produces the following output −

[/google_maps/src/icon_as_marker.htm](/google_maps/src/icon_as_marker.htm)

## Removing the Marker

You can remove an existing marker by setting up the marker to null using the `marker.setMap()` method.

### Example

The following example shows how to remove the marker from a map −

[Live Demo](http://tpcg.io/3tuMbk)

```
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap() {

            var mapOptions = {
               center:new google.maps.LatLng(17.377631, 78.478603),
               zoom:5
            }

            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);

            var marker = new google.maps.Marker({
               position: new google.maps.LatLng(17.377631, 78.478603),
               map: map,
               animation:google.maps.Animation.Drop
            });

            marker.setMap(null);
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

It produces the following output −

[/google_maps/src/removing_marker.htm](/google_maps/src/removing_marker.htm)

In the previous chapter, we learned how to use markers in Google Maps. Along with markers, we can also add various shapes such as circles, polygons, rectangles, polylines, etc. This chapter explains how to use the shapes provided by Google Maps.

## Polylines

Polylines, provided by Google Maps, are useful to track different paths. You can add polylines to a map by instantiating the class `google.maps.Polyline`. While instantiating this class, we have to specify the required values of the properties of a polyline such as `StrokeColor`, `StokeOpacity`, and `strokeWeight`.

We can add a polyline to a map by passing its object to the method `setMap(MapObject)`. We can delete the polyline by passing a null value to the `SetMap()` method.

### Example

The following example shows a polyline highlighting the path between the cities Delhi, London, New York, and Beijing.

[Live Demo](http://tpcg.io/mNAVPc)

```
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap(){

            var mapProp = {
               center:new google.maps.LatLng(51.508742,-0.120850),
               zoom:3,
               mapTypeId:google.maps.MapTypeId.ROADMAP
            };

            var map = new google.maps.Map(document.getElementById("googleMap"),mapProp);

            var tourplan = new google.maps.Polyline({
               path:[
                  new google.maps.LatLng(28.613939, 77.209021),
                  new google.maps.LatLng(51.507351, -0.127758),
                  new google.maps.LatLng(40.712784, -74.005941),
                  new google.maps.LatLng(28.213545, 94.868713) 
               ],

               strokeColor:"#0000FF",
               strokeOpacity:0.6,
               strokeWeight:2
            });

            tourplan.setMap(map);
            //to remove plylines
            //tourplan.setmap(null);
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "googleMap" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

It will produce the following output −

[/google_maps/src/polylines.htm](/google_maps/src/polylines.htm)

## Polygons

Polygons are used to highlight a particular geographical area of a state or a country. You can create a desired polygon by instantiating the class `google.maps.Polygon`. While instantiating, we have to specify the desired values to the properties of `Polygon` such as `path`, `strokeColor`, `strokeOapacity`, `fillColor`, `fillOapacity`, etc.

### Example

The following example shows how to draw a polygon to highlight the cities Hyderabad, Nagpur, and Aurangabad.

[Live Demo](http://tpcg.io/wghWNw)

```
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap(){

            var mapProp = {
               center:new google.maps.LatLng(17.433053, 78.412172),
               zoom:4,
               mapTypeId: google.maps.MapTypeId.ROADMAP
            };

            var map = new google.maps.Map(document.getElementById("googleMap"),mapProp);

            var myTrip = [
               new google.maps.LatLng(17.385044, 78.486671),
               new google.maps.LatLng(19.696888, 75.322451), 
               new google.maps.LatLng(21.056296, 79.057803), 
               new google.maps.LatLng(17.385044, 78.486671)
            ];

            var flightPath = new google.maps.Polygon({
               path:myTrip,
               strokeColor:"#0000FF",
               strokeOpacity:0.8,
               strokeWeight:2,
               fillColor:"#0000FF",
               fillOpacity:0.4
            });

            flightPath.setMap(map);
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "googleMap" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

It will produce the following output −

[/google_maps/src/polygons.htm](/google_maps/src/polygons.htm)

# Rectangles

我们可以使用矩形来高亮显示特定区域或州的地理范围。通过实例化`google.maps.Rectangle`类，可以在地图上创建一个矩形。在实例化时，我们需要为矩形的属性指定所需的值，例如`path`、`strokeColor`、`strokeOpacity`、`fillColor`、`fillOpacity`、`strokeWeight`、`bounds`等。

## Example

以下示例展示了如何使用矩形在地图上高亮显示特定区域：

[*Live Demo*](http://tpcg.io/RxkSqo)

```html
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap(){

            var mapProp = {
               center:new google.maps.LatLng(17.433053, 78.412172),
               zoom:6,
               mapTypeId:google.maps.MapTypeId.ROADMAP
            };

            var map = new google.maps.Map(document.getElementById("googleMap"),mapProp);

            var myrectangle = new google.maps.Rectangle({
               strokeColor:"#0000FF",
               strokeOpacity:0.6,
               strokeWeight:2,

               fillColor:"#0000FF",
               fillOpacity:0.4,
               map:map,

               bounds:new google.maps.LatLngBounds(
                  new google.maps.LatLng(17.342761, 78.552432),
                  new google.maps.LatLng(16.396553, 80.727725)
               )

            });
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "googleMap" style = "width:580px; height:400px;"></div>
   </body>
</html>
```

这将产生以下输出：

[/google_maps/src/rectangles.htm](/google_maps/src/rectangles.htm)

# Circles

与矩形类似，我们可以使用圆形来高亮显示特定区域或州的地理范围。通过实例化`google.maps.Circle`类，可以在地图上创建一个圆形。在实例化时，我们需要为圆形的属性指定所需的值，例如`path`、`strokeColor`、`strokeOpacity`、`fillColor`、`fillOpacity`、`strokeWeight`、`radius`等。

## Example

以下示例展示了如何使用圆形高亮显示新德里周边的区域：

[*Live Demo*](http://tpcg.io/sgoyRL)

```html
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap(){

            var mapProp = {
               center:new google.maps.LatLng(28.613939,77.209021),
               zoom:5,
               mapTypeId:google.maps.MapTypeId.ROADMAP
            };

            var map = new google.maps.Map(document.getElementById("googleMap"),mapProp);

            var myCity = new google.maps.Circle({
               center:new google.maps.LatLng(28.613939,77.209021),
               radius:150600,

               strokeColor:"#B40404",
               strokeOpacity:0.6,
               strokeWeight:2,

               fillColor:"#B40404",
               fillOpacity:0.6
            });

            myCity.setMap(map);
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "googleMap" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

这将产生以下输出：

[/google_maps/src/circles.htm](/google_maps/src/circles.htm)

除了标记、多边形、折线和其他几何形状外，我们还可以在地图上绘制信息窗口。本章将解释如何使用信息窗口。

# Adding a Window

信息窗口用于向地图添加任何类型的信息。例如，如果你想提供地图上某个位置的信息，可以使用信息窗口。通常，信息窗口会附加到一个标记上。你可以通过实例化`google.maps.InfoWindow`类来附加一个信息窗口。它具有以下属性：

*   `Content` - 你可以通过此选项以字符串格式传递你的内容。
*   `position` - 你可以通过此选项选择信息窗口的位置。
*   `maxWidth` - 默认情况下，信息窗口的宽度会拉伸直到文本换行。通过指定`maxWidth`，我们可以水平限制信息窗口的大小。

## Example

以下示例展示了如何设置标记并在其上方指定一个信息窗口：

[*Live Demo*](http://tpcg.io/b38qB1)

```html
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap() {

            var mapOptions = {
               center:new google.maps.LatLng(17.433053, 78.412172),
               zoom:5
            }

            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);

            var marker = new google.maps.Marker({
               position: new google.maps.LatLng(17.433053, 78.412172),
               map: map,
               draggable:true,
               icon:'/scripts/img/logo-footer.png'
            });

            marker.setMap(map);

            var infowindow = new google.maps.InfoWindow({
               content:"388-A , Road no 22, Jubilee Hills, Hyderabad Telangana, INDIA-500033"
            });

            infowindow.open(map,marker);
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

这将产生以下输出：

[/google_maps/src/adding_window_in_google_maps.htm](/google_maps/src/adding_window_in_google_maps.htm)

除了标记、多边形、折线和其他几何形状外，我们还可以在地图上添加预定义的矢量图像（符号）。本章将解释如何使用Google Maps提供的符号。

# Adding a Symbol

Google提供了各种基于矢量的图像（符号），可用于标记或折线。与其他叠加层一样，要在地图上绘制这些预定义的符号，我们需要实例化它们各自的类。以下是Google提供的预定义符号及其类名列表：

*   `Circle` - `google.maps.SymbolPath.CIRCLE`
*   `Backward Pointing arrow (closed)` - `google.maps.SymbolPath.BACKWARD_CLOSED_ARROW`
*   `Forward Pointing arrow (closed)` - `google.maps.SymbolPath.FORWARD_CLOSED_ARROW`
*   `Forward Pointing arrow (open)` - `google.maps.SymbolPath.CIRCLE`
*   `Backward Pointing arrow (open)` - `google.maps.SymbolPath.CIRCLE`

这些符号具有以下属性：`path`、`fillColor`、`fillOpacity`、`scale`、`strokeColor`、`strokeOpacity`和`strokeWeight`。

## Example

以下示例演示了如何在Google地图上绘制预定义的符号。

[*Live Demo*](http://tpcg.io/hGXLys)

```html
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap() {

            var mapOptions = {
               center:new google.maps.LatLng(17.433053, 78.412172),
               zoom:5
            }

            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);

            var marker = new google.maps.Marker({
               position: map.getCenter(),

               icon: {
                  path: google.maps.SymbolPath.BACKWARD_CLOSED_ARROW,
                  scale: 5,
                  strokeWeight:2,
                  strokeColor:"#B40404"
               },

               draggable:true,
               map: map,
            });
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

这将产生以下输出：

[/google_maps/src/adding_symbol_in_google_maps.htm](/google_maps/src/adding_symbol_in_google_maps.htm)

## Animating the Symbol

Just like markers, you can add animations such as bounce and drop to the symbols as well.

### Example

The following example shows how to use a symbol as a marker on a map and add animation to it −

[*Live Demo*](http://tpcg.io/okaMQA)

```html
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         function loadMap() {

            var mapOptions = {
               center:new google.maps.LatLng(17.433053, 78.412172),
               zoom:5
            }

            var map = new google.maps.Map(document.getElementById("sample"),mapOptions);

            var marker = new google.maps.Marker({
               position: map.getCenter(),

               icon: {
                  path: google.maps.SymbolPath.BACKWARD_CLOSED_ARROW,
                  scale: 5,
                  strokeWeight:2,
                  strokeColor:"#B40404"
               },

               animation:google.maps.Animation.DROP,
               draggable:true,
               map: map
            });
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "sample" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

It produces the following output −

`/google_maps/src/symbols_animated.htm`

The Google Maps JavaScript program can respond to various events generated by the user. This chapter provides examples demonstrating how to perform event handling while working with Google Maps.

## Adding an Event Listener

You can add an event listener using the method `addListener()`. It accepts parameters such as object name on which we want to add the listener, name of the event, and the handler event.

### Example

The following example shows how to add an event listener to a marker object. The program raises the zoom value of the map by 5 each time we double-click on the marker.

[*Live Demo*](http://tpcg.io/VjvYXY)

```html
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         var myCenter = new google.maps.LatLng(17.433053, 78.412172);
         function loadMap(){

            var mapProp = {
               center: myCenter,
               zoom:5,
               mapTypeId: google.maps.MapTypeId.ROADMAP
            };

            var map = new google.maps.Map(document.getElementById("googleMap"),mapProp);

            var marker = new google.maps.Marker({
               position: myCenter,
               title:'Click to zoom'
            });

            marker.setMap(map);

            //Zoom to 7 when clicked on marker
            google.maps.event.addListener(marker,'click',function() {
               map.setZoom(9);
               map.setCenter(marker.getPosition());
            });
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "googleMap" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

It produces the following output −

`/google_maps/src/events_in_google_maps.htm`

## Opening an Info Window on Click

The following code opens an info window on clicking the marker −

[*Live Demo*](http://tpcg.io/SB2O89)

```html
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         var myCenter = new google.maps.LatLng(17.433053, 78.412172);
         function loadMap(){

            var mapProp = {
               center:myCenter,
               zoom:4,
               mapTypeId:google.maps.MapTypeId.ROADMAP
            };

            var map = new google.maps.Map(document.getElementById("googleMap"),mapProp);

            var marker = new google.maps.Marker({
               position:myCenter,
            });

            marker.setMap(map);

            var infowindow = new google.maps.InfoWindow({
               content:"Hi"
            });

            google.maps.event.addListener(marker, 'click', function() {
               infowindow.open(map,marker);
            });
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "googleMap" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

It produces the following output −

`/google_maps/src/event_google_maps_info_window.htm`

## Removing the Listener

You can remove an existing listener using the method `removeListener()`. This method accepts the listener object, therefore we have to assign the listener to a variable and pass it to this method.

### Example

The following code shows how to remove a listener −

[*Live Demo*](http://tpcg.io/HOrAX8)

```html
<!DOCTYPE html>
<html>

   <head>
      <script src = "https://maps.googleapis.com/maps/api/js"></script>

      <script>
         var myCenter = new google.maps.LatLng(17.433053, 78.412172);
         function loadMap(){

            var mapProp = {
               center:myCenter,
               zoom:4,
               mapTypeId:google.maps.MapTypeId.ROADMAP
            };

            var map = new google.maps.Map(document.getElementById("googleMap"),mapProp);

            var marker = new google.maps.Marker({
               position:myCenter,
            });

            marker.setMap(map);

            var infowindow = new google.maps.InfoWindow({
               content:"Hi"
            });

            var myListener = google.maps.event.addListener(marker, 'click', function() {
               infowindow.open(map,marker);
            });

            google.maps.event.removeListener(myListener);
         }
      </script>

   </head>

   <body onload = "loadMap()">
      <div id = "googleMap" style = "width:580px; height:400px;"></div>
   </body>

</html>
```

It produces the following output −

`/google_maps/src/remove_listener.htm`