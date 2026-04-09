# canvas

更新时间：2024/10/11 11:55:18

 画布组件，通过使用 JavaScript 中的脚本，可以在 canvas 上绘制图形，文字等。


### 子组件

 不支持


### 属性

 支持[通用属性](/component/common/common-attributes/)


### 样式

 支持[通用样式](/component/common/common-styles/)


### 方法


#### canvas.getContext()

 创建 canvas 绘图上下文


##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| contextType | `<string>` | 目前支持传入'2d' |


##### 返回值


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| '2d' | `CanvasRenderingContext2D` | 返回一个 CanvasRenderingContext2D 对象，用于 2D 绘制，请参考 CanvasRenderingContext2D对象 |


##### 示例


```
const canvas = this.$element('canvasid')
const ctx = canvas.getContext('2d')
```

复制代码
---


# CanvasRenderingContext2D

更新时间：2024/10/11 11:55:18

 通过 CanvasRenderingContext2D 可以在 canvas 上绘制矩形、文本和其他对象。可以在 canvas 上调用 getContext('2d') 来获取 CanvasRenderingContext2D 的对象。


### 方法和属性


#### **填充和描边样式**


#### CanvasRenderingContext2D.fillStyle

 设置填充色


##### 语法


```
ctx.fillStyle = color
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| color | `<string>` | CSS color |
| gradient | `CanvasGradient` | 参考 CanvasGradient 对象，可通过 CanvasRenderingContext2D.createLinearGradient() 方法创建 |


#### CanvasRenderingContext2D.strokeStyle

 设置边框颜色


##### 语法


```
ctx.strokeStyle = color
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| color | `<string>` | CSS color |
| gradient | `CanvasGradient` | 参考 CanvasGradient 对象，可通过 CanvasRenderingContext2D.createLinearGradient() 方法创建 |


#### **渐变和图案**


#### CanvasRenderingContext2D.createLinearGradient()

 创建一个线性的渐变颜色


##### 语法


```
ctx.createLinearGradient(x0, y0, x1, y1)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x0 | `<number>` | 起点的 x 坐标 |
| y0 | `<number>` | 起点的 y 坐标 |
| x1 | `<number>` | 终点的 x 坐标 |
| y1 | `<number>` | 终点的 y 坐标 |


#### **路径**


#### CanvasRenderingContext2D.beginPath()

 开始创建一个新路径


##### 语法


```
ctx.beginPath()
```

复制代码
#### CanvasRenderingContext2D.closePath()

 封闭一个路径


##### 语法


```
ctx.closePath()
```

复制代码
#### CanvasRenderingContext2D.moveTo()

 把路径移动到画布中的指定点


##### 语法


```
ctx.moveTo(x, y)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | `<number>` | 目标位置的 x 坐标 |
| y | `<number>` | 目标位置的 y 坐标 |


#### CanvasRenderingContext2D.lineTo()

 使用直线连接子路径的终点到 x，y 坐标


##### 语法


```
ctx.lineTo(x, y)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | `<number>` | 目标位置的 x 坐标 |
| y | `<number>` | 目标位置的 y 坐标 |


#### CanvasRenderingContext2D.arc()

 画一条弧线


##### 语法


```
ctx.arc(x, y, radius, startAngle, endAngle, anticlockwise)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | `<number>` | 圆心的 x 坐标 |
| y | `<number>` | 圆心的 y 坐标 |
| radius | `<number>` | 圆的半径 |
| startAngle | `<number>` | 起始弧度， x 轴方向开始计算，单位以弧度表示。 |
| endAngle | `<number>` | 终止弧度 |
| anticlockwise | Boolean | 可选。如果为 true，逆时针绘制圆，反之，顺时针绘制 |


#### CanvasRenderingContext2D.arcTo()

 根据控制点和半径绘制圆弧路径


##### 语法


```
ctx.arcTo(x1, y1, x2, y2, radius)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x1 | `<number>` | 第一个控制点的 x 轴坐标 |
| y1 | `<number>` | 第一个控制点的 y 轴坐标 |
| x2 | `<number>` | 第二个控制点的 x 轴坐标 |
| y2 | `<number>` | 第二个控制点的 y 轴坐标 |
| radius | `<number>` | 圆弧的半径 |


#### CanvasRenderingContext2D.bezierCurveTo()

 绘制三次贝塞尔曲线路径


##### 语法


```
ctx.bezierCurveTo(cp1x, cp1y, cp2x, cp2y, x, y)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| cp1x | `<number>` | 第一个贝塞尔控制点的 x 坐标 |
| cp1y | `<number>` | 第一个贝塞尔控制点的 y 坐标 |
| cp2x | `<number>` | 第二个贝塞尔控制点的 x 坐标 |
| cp2y | `<number>` | 第二个贝塞尔控制点的 y 坐标 |
| x | `<number>` | 结束点的 x 坐标 |
| y | `<number>` | 结束点的 y 坐标 |


#### CanvasRenderingContext2D.quadraticCurveTo()

 创建二次贝塞尔曲线路径


##### 语法


```
ctx.quadraticCurveTo(cpx, cpy, x, y)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| cpx | `<number>` | 贝塞尔控制点的 x 坐标 |
| cpy | `<number>` | 贝塞尔控制点的 y 坐标 |
| x | `<number>` | 结束点的 x 坐标 |
| y | `<number>` | 结束点的 y 坐标 |


#### CanvasRenderingContext2D.rect()

 创建一个矩形


##### 语法


```
ctx.rect(x, y, width, height)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | `<number>` | 矩形路径左上角的 x 坐标 |
| y | `<number>` | 矩形路径左上角的 y 坐标 |
| width | `<number>` | 矩形路径的宽度 |
| height | `<number>` | 矩形路径的高度 |


#### **线型**


#### CanvasRenderingContext2D.lineWidth

 设置线条的宽度


##### 语法


```
ctx.lineWidth = lineWidth
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| lineWidth | `<number>` | 线条的宽度 |


#### CanvasRenderingContext2D.lineCap

 设置线条的端点样式


##### 语法


```
ctx.lineCap = lineCap
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| lineCap | `<string>` | 'butt'(默认)、'round'、'square' |


#### **绘制路径**


#### CanvasRenderingContext2D.fill()

 对当前路径中的内容进行填充


##### 语法


```
ctx.fill()
```

复制代码
#### CanvasRenderingContext2D.stroke()

 画出当前路径的边框


##### 语法


```
ctx.stroke()
```

复制代码
#### **绘制矩形**


#### CanvasRenderingContext2D.clearRect()

 清除画布上在该矩形区域内的内容(矩形区域大于等于 canvas 组件时，清除之前绘制内容；小于 canvas 组件时，清除区域默认为黑色，可通过设置 canvas 背景色更改)


##### 语法


```
ctx.clearRect(x, y, width, height)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | `<number>` | 矩形区域左上角的 x 坐标 |
| y | `<number>` | 矩形区域左上角的 y 坐标 |
| width | `<number>` | 矩形区域的宽度 |
| height | `<number>` | 矩形区域的高度 |


#### CanvasRenderingContext2D.fillRect()

 填充一个矩形


##### 语法


```
ctx.fillRect(x, y, width, height)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | `<number>` | 矩形路径左上角的 x 坐标 |
| y | `<number>` | 矩形路径左上角的 y 坐标 |
| width | `<number>` | 矩形路径的宽度 |
| height | `<number>` | 矩形路径的高度 |


#### CanvasRenderingContext2D.strokeRect()

 画一个非填充矩形


##### 语法


```
ctx.strokeRect(x, y, width, height)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | `<number>` | 矩形路径左上角的 x 坐标 |
| y | `<number>` | 矩形路径左上角的 y 坐标 |
| width | `<number>` | 矩形路径的宽度 |
| height | `<number>` | 矩形路径的高度 |


#### **文本样式**


#### CanvasRenderingContext2D.font

 设置当前字体样式的属性


##### 语法


```
ctx.font = value
```

复制代码
##### 参数


| 参数 | 描述 | 类型 |
| --- | --- | --- |
| value | 支持字重与字体大小，可以独立设置字重和字体，如果同时设置字重和字体需要空格分割，字重在前面。默认值为 "normal 30px" | `<string>` |


###### Value 值


| 可选值 | 是否必填 | 说明 |
| --- | --- | --- |
| font-weight | 否 | 规定字体的粗细。可能的值：<br>normal<br>bold<br>bolder<br>lighter<br>100<br>200<br>300<br>400<br>500<br>600<br>700<br>800<br>900<br>默认为 normal |
| font-size | 否 | 规定字号，以像素计。默认 30 px |


#### CanvasRenderingContext2D.textAlign

 设置文字的对齐方式


##### 语法


```
ctx.textAlign = align
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| align | `<string>` | 'start'(默认),'end','left','center','right' |


#### CanvasRenderingContext2D.textBaseline

 设置文字的水平对齐


##### 语法


```
ctx.textBaseline = textBaseline
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| textBaseline | `<string>` | 'alphabetic'(默认),'middle','top','hanging','bottom','ideographic' |


#### **绘制文本**


#### CanvasRenderingContext2D.fillText()

 填充文本


##### 语法


```
ctx.fillText(text, x, y)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| text | `<string>` | 在画布上输出的文本 |
| x | `<number>` | 绘制文本的左上角 x 坐标位置 |
| y | `<number>` | 绘制文本的左上角 y 坐标位置 |


#### CanvasRenderingContext2D.fillArcText()

 填充弧形文本


##### 语法


```
ctx.fillArcText(text, x, y, radius, startAngle)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| text | `<string>` | 要绘制的文本 |
| x | `<number>` | 文本起始点的 x 轴坐标 |
| y | `<number>` | 文本起始点的 y 轴坐标 |
| radius | `<number>` | 圆的半径 |
| startAngle | `<number>` | 起始弧度， y 轴方向开始计算，单位以弧度表示。 |


#### **变换**


#### CanvasRenderingContext2D.rotate()

 顺时针旋转当前坐标轴


##### 语法


```
ctx.rotate(angle)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| rotate | `<number>` | 顺时针旋转的弧度。如果你想通过角度值计算，可以使用公式： degree * Math.PI / 180 。旋转中心点一直是 canvas 的起始点。 如果想改变中心点，可以通过 translate() 方法移动 canvas. |


#### CanvasRenderingContext2D.scale()

 据 x 水平方向和 y 垂直方向，为 canvas 单位添加缩放变换。


##### 语法


```
ctx.scale(x, y)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | `<number>` | 水平方向的缩放因子 |
| y | `<number>` | 垂直方向的缩放因子 |


#### CanvasRenderingContext2D.translate()

 对当前坐标系的原点(0, 0)进行变换


##### 语法


```
ctx.translate(x, y)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | `<number>` | 水平坐标平移量 |
| y | `<number>` | 竖直坐标平移量 |


#### CanvasRenderingContext2D.shear()

 据 x 水平方向和 y 垂直方向，为 canvas 单位添加错切变换。


##### 语法


```
ctx.shear(x, y)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| x | `<number>` | 水平坐标错切量 |
| y | `<number>` | 竖直坐标错切量 |


---


# CanvasGradient

更新时间：2024/10/11 11:55:18

 渐变对象，通过 CanvasRenderingContext2D.createLinearGradient() 创建


### 语法


```
const gradient = ctx.createLinearGradient(0, 0, 200, 0)
gradient.addColorStop(0, '#ff0000')
gradient.addColorStop(1, '#0000ff')
```

复制代码
### 方法


#### CanvasGradient.addColorStop()

 该方法在 CanvasGradient 对象上添加一个由偏移值和颜色值指定的断点


##### 语法


```
gradient.addColorStop(offset, color)
```

复制代码
##### 参数


| 参数 | 类型 | 描述 |
| --- | --- | --- |
| offset | `<number>` | `0`到`1`之间的值，表示渐变点在起点和终点中的位置 |
| color | `<string>` | CSS Color |


# canvas组件

画布组件，通过使用 JavaScript 中的脚本，可以在 canvas 上绘制图形，制作照片，创建动画等。基础用法
```css
<script>
export default {
  onShow() {
    const ctx = this.$element('canvas').getContext('2d')
    ctx.strokeStyle = 'rgb(220,200,45)'
    ctx.lineWidth = 10
    ctx.beginPath()
    ctx.arc(300, 300, 280, 0, Math.PI * 2, true)
    ctx.moveTo(500, 300)
    ctx.arc(300, 300, 200, 0, Math.PI, false)
    ctx.moveTo(240, 250)
    ctx.arc(200, 250, 35, 0, Math.PI * 2, true)
    ctx.moveTo(430, 250)
    ctx.arc(400, 250, 35, 0, Math.PI * 2, true)
    ctx.stroke()
  }
}
</script>

<template>
  <div class="flex items-center justify-center">
    <canvas id="canvas" class="w-[600px] h-[600px]"></canvas>
  </div>
</template>

<style>
@tailwind utilities;
</style>
```

 复制代码![图标](data:image/png;base64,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)![图标](data:image/png;base64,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)![图标](data:image/png;base64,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)![图标](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAALEAAACwCAYAAABAdY9gAAAACXBIWXMAACxLAAAsSwGlPZapAAAAAXNSR0IArs4c6QAAAARnQU1BAACxjwv8YQUAAAUBSURBVHgB7d3BcRs3GMXx5/iUU5wO0EHUQZAKpA7EVGCnAjEVSB1QriBOBbQrsFLBsgPrmJyURUCOEpkClrJi7gP+v5lvRjPigVw8YrFLACsBAAAAAAAAAAAAAAAAAAAAAAAAAAAAwDG8EGpejXU+1tlYYVvHdDPWZqx3Y33Y/g3sFcZajXU381rp+F8szFDqeT9p/gHe1TDWiYCtC/mE92GdC91L416XwO6rdPagR+5YUD4tuwT2sRqUL0a78VLYuRwryl8K8F9jvVcnuMWWBeUerBW3Y32vTnwjJFFtSb1xVCcIcXaq9pypE4Q4C2pPUCcIcdbi1fx36gQhzoJgixDDHiGGPUIMe4QY9ggx7BFi2CPEsEeIYY8QtztRJqijSUC9imOt5TXh/Sm1Fqs9mhPUR3gf1kr8vN6EKK9VzM9dgwiytQt5Be7/rHM1pJflSRdjLfU0G83XKz19GulirLeChRTgQ3qp9VivlS+GHOYZ75Yipff8UR33yK06ZB+JK7UxXgxjXWvaZ2afipkLmnYRt1a7y5MG1T9/ek1X+1Q4mXJqvVLbUjivVT8Ol8LsLFRvuKX6sVT9eERhVmqn0aX6c636sAozsRCNtU8aWtS+3FGYhVpDBfUrii/47EUxjKi5VvkYcafiyFaiF66JKh+jN8JRlW6rrYSdNGwoBTkdqyB8dek0WGqYbjbYmyD1trVbbqlDYGjxlUUx1psq/dR8N6GWMtDS8qTSHIDbbSHbTHzdjzLQUohLPe2N8G/pC72Z8LogAy2FOAhdYrUz7BFi2CPEsEeIYY8Qwx4hhj1CDHuEGPYIMewRYtgjxLBHiGGPEMMeIYY9Qgx7hBj2CDHsEWLYI8SwR4hhjxDDHiFGicVeHYQYJRaPCCPEeMxGeRvY2SPE2CftmPSTGE7A2O+a95NU/4MQwx4hhj1CDHuEGPYIMewRYtgjxLBHiLHPDzJ6UA8hxj7pcWm/yQQhxmPiWOcyQIhRspABQoySIAOEGPYIMewRYtgjxLBHiGGPEMMeIYY9QowSForC3o0MtBTiTeF/NjOyZuZXGWgpxKVTHyH+XKj8/xcZLdtvRZo+eFcognwvqnyszoSjSCEtNcxC2Hmjx4/TJ5lpbTixKfz/VNgpHYsPwlFdqdzDMKTIY+HSGctiInzLosoNtBRWKh+jIBzdR5V746B+nagc4HfCLJQuWlKt1ac0lBpUPjZRmIUpjXWp/qTVy3y5jSxUbrBUF+rHSvXjEYTZST1LreFa75HTWanWA6e6EmYpKF/I1RpwUJu9UFR9WLX7/Nx6nLGoeiPuaqU2whw17SzE3RojtbsV+y5wXiuHwaGHSu8xKo/xp4Z3V03MkXihPiz1ZRdyG81T0NP9LJNHfOHeoT1yq5WGEMxSM5Z+sRrkFbrnrEGMgZsQlE+jLsF7rkq30bgL0ZioPnrltfg5uXm1FSGuNYjwdsUlmIf2wF1gyT7sEWLYI8SwR4hhjxDDHiGGPUIMe4QY9ghxthFsEWLYI8RZi/uP/aFOEOLMYkf0A7GbT2fSPNspK6OdZrB146WQ/DnWt2pn6mJaitXNcAL3WumNB6FrUV6BfVjsI4F/uK6KTgE+EbCVliwN8glweq8EGJ8Jmv+q6NT7LtX5KuZedgD6EkF5rHy6/fuYPd7ttt4r39t+K5NH1wIAAAAAAAAAAAAAAAAAAAAAAAAAAABAe/4GxaxSlSilyUkAAAAASUVORK5CYII=)![图标](https://developers-watch.vivo.com.cn/static/watch-square-plate-d89f6442fe3adca119bc9b5e6a3f136c.png)![图标](https://developers-watch.vivo.com.cn/static/pages.component.canvas.canvas.main-ef3e022cbc1593092d0e6a9c07ee1313.png)![图标](https://developers-watch.vivo.com.cn/static/watch-disc-fde8052172537108db7407026bd957d7.png)![图标](https://developers-watch.vivo.com.cn/static/pages.component.canvas.canvas.main-ef3e022cbc1593092d0e6a9c07ee1313.png)上一篇[qrcode](/component/basic/qrcode/)下一篇[表单组件](/component/table/input/)[子组件](/component/others/canvas/#子组件)[属性](/component/others/canvas/#属性)[样式](/component/others/canvas/#样式)[方法](/component/others/canvas/#方法)[方法和属性](/component/others/canvas/#方法和属性)[语法](/component/others/canvas/#语法-28)[方法](/component/others/canvas/#方法-1)![vivo官方邮箱](https://zhanstatic.vivo.com.cn/wukong/img/f8d9770e-80da-43bc-9a6b-a47ac2d1f321.png) 官方邮箱发送邮箱![vivo微信公众号](https://zhanstatic.vivo.com.cn/wukong/img/f3d7a31c-8880-4918-9e80-0bbb6e571081.png)微信公众号扫一扫
