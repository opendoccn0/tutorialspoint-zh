# Three.js - 相机

* * *

## 相机类型

Three.js 中有两种类型的相机。

| 先生编号 | 相机及描述 |
| 1 | **[透视相机](/threejs/threejs_perspectivecamera.htm)**Three.js 中有不同的相机。最常见的相机也是我们一直使用的相机是 PerspectiveCamera。 |
| 2 | **[正交相机](/threejs/threejs_orthographiccamera.htm)**第二个最常见的相机是正交相机。它指定一个具有左、右、上、下、近和远设置的框。它以二维方式表示三维物体。 |

## 让相机跟随物体

在动画函数中，我们使用camera.lookAt函数将相机指向对象的位置函数。我们在渲染的每一帧中都执行此操作。看起来相机完全跟随物体的位置。

```
function animate() {
   const object = scene.getObjectByName('sphere')
   renderer.render(scene, camera)
   camera.lookAt(object.position)
   requestAnimationFrame(render)
}

```