在 BlueOS（蓝河操作系统）应用开发中，`$watch` 是一种用来监控数据变化的方法。当你需要在数据发生变化时执行某些操作，就可以使用 `$watch` 来实现。


## `$watch` 使用示例

 下面是如何在 BlueOS 的应用中使用 `$watch` 的基础步骤：

  1. 在你的 `.ux` 文件的 `<script>` 标签内，确定你想监控的数据属性。
 2. 调用 `this.$watch` 方法来创建一个监控器。
 3. `this.$watch` 方法接受两个参数：第一个参数是要监控的数据属性名，第二个参数是一个回调函数（或回调函数名称）。
 4. 当指定的数据属性发生变化时，回调函数将被执行。回调函数可以接受两个参数：`newValue` 和 `oldValue`，分别代表变化后的新值和变化前的旧值。

 这里是一个简单的 `$watch` 使用示例：


```
<template>
  <div>
    <text>{{ count }}</text>
    <input type="button" value="递增" @click="onBtnClick" />
  </div>
</template>

<script>
  export default {
    data() {
      return {
        count: 0,
      }
    },

    onInit() {
      this.$watch('count', (newValue, oldValue) => {
        console.log(`count 值从 ${oldValue} 变为了 ${newValue}`)
      })
    },

    onBtnClick() {
      this.count += 1
    },
  }
</script>
```

 在这个示例中，创建了一个名为 `count` 的数据属性，并在 `onInit` 生命周期钩子中设置了一个 `$watch` 监控器。每当 `count` 的值发生变化时，就会打印出一条包含新旧值的信息。


## `$watch` 方法说明


### **参数**

  - `key`（`String` 格式）：需要侦听对象的属性名称，除了一个根级属性，键名也可以是一个简单的由点分隔的路径，例如 `a.b.c`。不支持数组索引。
 - `handler`：（`String` 或 `Function` 格式） 事件句柄函数（函数名），函数的第一个参数为新的属性值，第二个参数为旧的属性值； 第二个参数 `handler` 可以接收字符串或匿名函数，因此上述示例可以改成如下写法：


```
<template>
  <div>
    <text>{{ count }}</text>
    <input type="button" value="递增" @click="onBtnClick" />
  </div>
</template>

<script>
  export default {
    data() {
      return {
        count: 0,
      }
    },

    onInit() {
      this.$watch('count', 'watchCountChange')
    },

    watchCountChange(newValue, oldValue) {
      console.log(`count 值从 ${oldValue} 变为了 ${newValue}`)
    },

    onBtnClick() {
      this.count += 1
    },
  }
</script>
```


### 描述

 用于声明在数据更改时调用的侦听回调，当属性值发生变化时事件才被触发用法；类似于 Vue 框架中的侦听器（`watch`）；不同的是，BlueOS 中的 `$watch` 尚不支持深层侦听、一次性侦听、同步侦听器、停止侦听器。


## `$watch` 注意事项

  - 需要侦听的属性，须在 `data` 或 `props` 中定义；
 - `$watch` 不支持深层侦听整个数组或对象；
