全局的 [setTimeout()](https://developer.mozilla.org/en-US/docs/Web/API/setTimeout) 方法设置一个定时器，一旦定时器到期，就会执行一个函数或指定的代码片段。


## 语法说明


```
setTimeout(functionRef)
setTimeout(functionRef, delay)
```


### 参数

  - **functionRef**：计时器到期后要执行的函数。
 - **delay**：计时器在执行指定函数或代码之前应等待的时间（以毫秒为单位）。如果省略此参数，则使用 0 值，表示“立即”执行，或更准确地说，下一个事件周期执行。请注意，无论哪种情况，实际延迟都可能比预期的要长。


### 返回值

 返回的 `timeoutID` 是一个正整数值，它标识了调用 创建的计时器 `setTimeout()`。可以将此值传递给 [clearTimeout()](https://developer.mozilla.org/en-US/docs/Web/API/clearTimeout) 以取消先前建立的超时 `setTimeout()`。


## 回调使用

 BlueOS 应用开发强烈推荐，每次使用 `setTimeout` / `setInterval`，须要在页面消毁时，清除与其相匹配的调用（通过 `clearTimeout` / `clearInterval` ），以防止可能会导致的持续内存泄露。下面是官方文档给出的示例：


```
let timerId

export default {
  onInit() {
    timerId = setTimeout(() => {
      // todo something
    }, 1000)
  },

  onDestroy() {
    // 解除内存占用
    clearTimeout(timerId)
  },
}
```


## 异步调用

 温馨提示

使用 `setTimeout` 的回调形式不被现代 ESM（ECMAScript Modules）规范所推荐。在追求更优雅的异步编程实践中，开发者通常会将其封装在一个基于 Promise 的 sleep 函数中（参见以下示例代码），并通过 async / await 语法进行调用，从而实现更加清晰和直观的延时操作。这种做法不仅符合现代 JavaScript 开发的趋势，还能提高代码的可读性和维护性。

 helper/util.js
```
export const sleep = (ms) => new Promise((r) => setTimeout(r, ms))
```

 但这种封装，没有将 setTimeout 调用及时清除，在 BlueOS 应用开发中，不被推荐（底层引擎也会报 Error 级别错误，来予以提醒）；这就需要对 `sleep` 加以修改，返回 timerId，从而在页面销毁时（ `onDestroy` 回调），调用 `clearTimeout` 函数来清理。

 helper/utils.js
```
export const sleep = (ms) => {
  let timerId
  return new Promise((resolve) => {
    timerId = setTimeout(() => {
      resolve(timerId)
    }, ms)
  }).finally(() => {
    clearTimeout(timerId)
  })
}
```


```
/* Index.ux */
<script>
  import { sleep } from './../../helper/utils.js'

  let timerId

  export default {
    async onInit() {
      timerId = await sleep(3000)
      console.log(`Current timerId: ${timerId}`)
    },

    onDestroy() {
      clearTimeout(timerId)
    },
  }
</script>
```
