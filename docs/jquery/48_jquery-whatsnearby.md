# jQuery - Whatsnearby.js

* * *

Whatsnearby.js 是一个 jQuery 插件，用于快速查找最近的地点。

一个简单的 Whatsnearby.js 示例，如下所示 -

```
<!DOCTYPE html>
<html>
   <head>
      <meta charset = "utf-8"/>
      <link rel = "stylesheet" 
         href = "https://netdna.bootstrapcdn.com/bootstrap/3.0.0/css/bootstrap.min.css">

      <script src = "example/js/es5-shim.min.js" 
         type = "text/javascript">
      </script>
      <script src = "example/js/es5-sham.min.js" type = "text/javascript"></script>
      <script 
         src = "https://ajax.googleapis.com/ajax/libs/jquery/1.10.2/jquery.min.js"
         type = "text/javascript">
      </script>
      <script 
         src = "https://maps.googleapis.com/maps/api/js?v=3.exp&sensor=false&libraries=places">
      </script>
      <script src = "source/WhatsNearby.js" 
         type = "text/javascript">
      </script>

      <script type = "text/javascript">
         $(document).ready(function(){
            $("#wn2").whatsnearby({ 
               zoom:15,
               width:"100%",
               address: "jublihills",
               placesRadius: 500,
               placesTypes: [ 'restaurant', 'cafe', 'gym' ]
            });
         });
      </script>
   </head>

   <body>
      <div class = "container">
        <div class = "well">

            <div id = "wn2">
               <div class = "infowindow-markup">
                  <strong>{{name}}</strong><br/>
                  {{vicinity}}
               </div>

            </div>

         </div>

      </div>

   </body>
</html>

```

这应该产生以下结果 -

[点击这里](/jquery/src/whatsnearby/index.htm)