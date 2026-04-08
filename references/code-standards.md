# Google 代码规范

## 概述

设计生成器输出的代码遵循 Google 代码风格，确保代码具有工业级质量和艺术美感。

## HTML 规范

### 文档结构
```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="description" content="页面描述">
  <title>页面标题</title>
  <link rel="stylesheet" href="tokens.css">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <!-- 页面内容 -->
  <script src="main.js" defer></script>
</body>
</html>
```

### 命名规范
```html
<!-- 使用 BEM 命名法 -->
<div class="card">
  <div class="card__header">
    <h2 class="card__title">标题</h2>
  </div>
  <div class="card__body">
    <p class="card__text">内容</p>
  </div>
  <div class="card__footer">
    <button class="card__button card__button--primary">操作</button>
  </div>
</div>

<!-- 使用语义化标签 -->
<header class="header">...</header>
<nav class="nav">...</nav>
<main class="main">...</main>
<article class="article">...</article>
<aside class="aside">...</aside>
<footer class="footer">...</footer>
```

### 无障碍规范
```html
<!-- 图片必须有 alt -->
<img src="logo.png" alt="公司标志">

<!-- 按钮必须有可访问名称 -->
<button aria-label="关闭对话框">
  <svg aria-hidden="true">...</svg>
</button>

<!-- 表单必须有 label -->
<label for="email">邮箱地址</label>
<input type="email" id="email" name="email" required>

<!-- 状态必须通知屏幕阅读器 -->
<button aria-pressed="true">已收藏</button>
<div role="alert">操作成功</div>
```

### 缩进与格式
```html
<!-- 2 空格缩进 -->
<div class="container">
  <div class="row">
    <div class="col">
      内容
    </div>
  </div>
</div>

<!-- 长属性换行 -->
<button
  class="button button--primary button--large"
  type="submit"
  aria-label="提交表单"
>
  提交
</button>
```

## CSS 规范

### 设计令牌使用
```css
/* 正确：使用 CSS 变量 */
.button {
  background: var(--color-primary);
  border-radius: var(--radius-md);
  padding: var(--spacing-2) var(--spacing-4);
}

/* 错误：硬编码值 */
.button {
  background: #6750A4;
  border-radius: 8px;
  padding: 8px 16px;
}
```

### 选择器命名
```css
/* 使用 BEM 命名法 */
.card { }                    /* 块 */
.card__header { }            /* 元素 */
.card--featured { }          /* 修饰符 */
.card__title--large { }      /* 元素 + 修饰符 */

/* 避免深层嵌套 */
/* 错误 */
.container .row .col .card .header .title { }

/* 正确 */
.card__title { }
```

### 属性顺序
```css
.component {
  /* 1. 布局相关 */
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: var(--spacing-2);
  
  /* 2. 尺寸相关 */
  width: 100%;
  height: auto;
  min-height: 200px;
  max-width: 1200px;
  
  /* 3. 盒模型 */
  margin: var(--spacing-4);
  padding: var(--spacing-4);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  
  /* 4. 视觉效果 */
  background: var(--color-surface);
  box-shadow: var(--shadow-md);
  opacity: 1;
  
  /* 5. 排版 */
  font-family: var(--font-sans);
  font-size: var(--font-size-base);
  font-weight: var(--font-weight-medium);
  line-height: var(--line-height-normal);
  color: var(--color-text-primary);
  text-align: center;
  
  /* 6. 动画 */
  transition: all var(--duration-fast) var(--ease-out);
  transform: none;
  
  /* 7. 其他 */
  cursor: pointer;
  overflow: hidden;
}
```

### 状态选择器
```css
/* 状态选择器顺序 */
.button {
  /* 默认状态 */
}

.button:hover { }
.button:focus { }
.button:focus-visible { }
.button:active { }
.button:disabled { }

/* 使用 CSS 变量实现状态切换 */
.button:hover {
  background: var(--color-primary-hover);
  box-shadow: var(--shadow-md);
}

.button:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: 2px;
}

.button:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
```

### 响应式设计
```css
/* 移动优先 */
.container {
  padding: var(--spacing-4);
}

/* 断点命名 */
@media (min-width: 640px) {  /* sm */
  .container {
    padding: var(--spacing-6);
  }
}

@media (min-width: 768px) {  /* md */
  .container {
    padding: var(--spacing-8);
  }
}

@media (min-width: 1024px) {  /* lg */
  .container {
    padding: var(--spacing-10);
  }
}

@media (min-width: 1280px) {  /* xl */
  .container {
    padding: var(--spacing-12);
  }
}
```

## Vue 规范

### 组件结构
```vue
<template>
  <!-- 模板内容 -->
</template>

<script setup>
// 脚本内容
</script>

<style scoped>
/* 样式内容 */
</style>
```

### Props 定义
```vue
<script setup>
// 使用 TypeScript 风格的 props 定义
const props = defineProps({
  variant: {
    type: String,
    default: 'primary',
    validator: (value) => ['primary', 'secondary', 'ghost'].includes(value)
  },
  size: {
    type: String,
    default: 'md',
    validator: (value) => ['sm', 'md', 'lg'].includes(value)
  },
  disabled: {
    type: Boolean,
    default: false
  }
})
</script>
```

### 事件命名
```vue
<script setup>
// 使用 kebab-case 命名事件
const emit = defineEmits(['click', 'focus', 'blur'])

const handleClick = (event) => {
  if (!props.disabled) {
    emit('click', event)
  }
}
</script>
```

### 完整组件示例
```vue
<template>
  <button
    :class="buttonClasses"
    :disabled="disabled"
    :aria-disabled="disabled"
    @click="handleClick"
  >
    <span v-if="$slots.icon" class="button__icon">
      <slot name="icon" />
    </span>
    <span class="button__text">
      <slot />
    </span>
  </button>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  variant: {
    type: String,
    default: 'primary',
    validator: (v) => ['primary', 'secondary', 'ghost'].includes(v)
  },
  size: {
    type: String,
    default: 'md',
    validator: (v) => ['sm', 'md', 'lg'].includes(v)
  },
  disabled: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['click'])

const buttonClasses = computed(() => [
  'button',
  `button--${props.variant}`,
  `button--${props.size}`,
  {
    'button--disabled': props.disabled
  }
])

const handleClick = (event) => {
  if (!props.disabled) {
    emit('click', event)
  }
}
</script>

<style scoped>
.button {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: var(--spacing-2);
  border: none;
  cursor: pointer;
  font-family: var(--font-sans);
  font-weight: var(--font-weight-medium);
  border-radius: var(--radius-md);
  transition: all var(--duration-fast) var(--ease-out);
}

/* 尺寸变体 */
.button--sm {
  height: 32px;
  padding: 0 var(--spacing-3);
  font-size: var(--font-size-sm);
}

.button--md {
  height: 40px;
  padding: 0 var(--spacing-4);
  font-size: var(--font-size-base);
}

.button--lg {
  height: 48px;
  padding: 0 var(--spacing-6);
  font-size: var(--font-size-lg);
}

/* 样式变体 */
.button--primary {
  background: var(--color-primary);
  color: var(--color-on-primary);
}

.button--primary:hover:not(.button--disabled) {
  background: var(--color-primary-hover);
  box-shadow: var(--shadow-md);
}

.button--disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
```

## 注释规范

### 文件头注释
```css
/**
 * @file tokens.css
 * @description 设计令牌 - 赛博朋克风格
 * @generated-by design-generator
 * @scenario cyberpunk
 * @version 1.0.0
 */
```

### 区块注释
```css
/* ========================================
   COLORS
   ======================================== */

:root {
  /* Primary Colors */
  --color-primary: #00FFFF;
  --color-primary-hover: #33FFFF;
}
```

### 行内注释
```css
.button {
  padding: 0 var(--spacing-4); /* 水平内边距 */
  height: 40px; /* 固定高度确保垂直对齐 */
}
```

## 代码审查清单

- [ ] 所有颜色使用 CSS 变量
- [ ] 所有间距使用 spacing tokens
- [ ] 所有圆角使用 radius tokens
- [ ] 组件包含完整的交互状态
- [ ] 无障碍属性完整
- [ ] 响应式断点正确
- [ ] 代码格式规范
- [ ] 注释清晰完整