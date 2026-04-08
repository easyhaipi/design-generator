# 技术栈选择指南

## 概述

设计生成器支持动态技术栈选择，根据项目需求输出不同格式的代码。

## 支持的技术栈

| 技术栈 | 输出格式 | 适用场景 |
|--------|----------|----------|
| HTML | .html + .css | 快速原型、静态页面 |
| Vue | .vue (SFC) | Vue 项目、组件库 |
| React | .jsx + .css | React 项目（规划中） |

## 技术栈选择逻辑

### 自动选择规则
```
1. 用户明确指定 → 使用指定技术栈
2. 项目中已有 Vue 文件 → 输出 Vue
3. 项目中已有 React 文件 → 输出 React
4. 默认 → 输出 HTML
```

### 选择器实现
```python
class TechStackSelector:
    """技术栈选择器"""
    
    def detect(self, project_path: str) -> str:
        """自动检测项目技术栈"""
        if self._has_vue_files(project_path):
            return 'vue'
        if self._has_react_files(project_path):
            return 'react'
        return 'html'
    
    def _has_vue_files(self, path: str) -> bool:
        """检查是否存在 Vue 文件"""
        return bool(glob.glob(f"{path}/**/*.vue", recursive=True))
    
    def _has_react_files(self, path: str) -> bool:
        """检查是否存在 React 文件"""
        return bool(glob.glob(f"{path}/**/*.{jsx,tsx}", recursive=True))
```

## HTML 输出格式

### 文件结构
```
output/
├── index.html          # 主页面
├── tokens.css          # 设计令牌
├── styles.css          # 组件样式
└── main.js             # 交互脚本（可选）
```

### HTML 模板
```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>${title}</title>
  <link rel="stylesheet" href="tokens.css">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  ${content}
</body>
</html>
```

### CSS 模板
```css
/* tokens.css - 设计令牌 */
:root {
  ${tokens}
}

/* styles.css - 组件样式 */
${styles}
```

## Vue 输出格式

### 文件结构
```
output/
├── components/
│   ├── Button.vue
│   ├── Card.vue
│   └── Form.vue
├── styles/
│   └── tokens.css
└── pages/
    └── LoginPage.vue
```

### Vue 组件模板
```vue
<template>
  ${template}
</template>

<script setup>
${script}
</script>

<style scoped>
${styles}
</style>
```

### Vue 组件示例
```vue
<template>
  <button
    :class="buttonClasses"
    :disabled="disabled"
    @click="handleClick"
  >
    <slot />
  </button>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  variant: {
    type: String,
    default: 'primary'
  },
  size: {
    type: String,
    default: 'md'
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
  `button--${props.size}`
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
  border: none;
  cursor: pointer;
  font-family: var(--font-sans);
  border-radius: var(--radius-md);
  transition: all var(--duration-fast) var(--ease-out);
}

.button--primary {
  background: var(--color-primary);
  color: var(--color-on-primary);
}

.button--md {
  height: 40px;
  padding: 0 var(--spacing-4);
}
</style>
```

## 技术栈特性对比

| 特性 | HTML | Vue |
|------|------|-----|
| 学习曲线 | 低 | 中 |
| 组件化 | 无 | 有 |
| 状态管理 | 手动 | Composition API |
| 类型安全 | 无 | 可选 TypeScript |
| 构建工具 | 无需 | Vite/Webpack |
| 适用场景 | 原型/静态 | 应用/组件库 |

## 输出适配器

### HTML 适配器
```python
class HTMLAdapter:
    """HTML 输出适配器"""
    
    def generate_component(self, config: dict) -> str:
        """生成 HTML 组件"""
        template = self._load_template(config['component'])
        return template.render(
            classes=self._build_classes(config),
            attrs=self._build_attrs(config),
            styles=self._build_styles(config)
        )
    
    def generate_page(self, components: list) -> str:
        """生成完整页面"""
        return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link rel="stylesheet" href="tokens.css">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  {''.join(components)}
</body>
</html>"""
```

### Vue 适配器
```python
class VueAdapter:
    """Vue 输出适配器"""
    
    def generate_component(self, config: dict) -> str:
        """生成 Vue SFC"""
        return f"""<template>
  {self._generate_template(config)}
</template>

<script setup>
{self._generate_script(config)}
</script>

<style scoped>
{self._generate_styles(config)}
</style>"""
    
    def _generate_script(self, config: dict) -> str:
        """生成 script 部分"""
        props = self._generate_props(config)
        emits = self._generate_emits(config)
        return f"""import {{ computed }} from 'vue'

const props = defineProps({{
  {props}
}})

const emit = defineEmits({emits})

const componentClasses = computed(() => [
  '{config['component'].lower()}',
  `{config['component'].lower()}--${{props.variant}}`,
  `{config['component'].lower()}--${{props.size}}`
])"""
```

## 使用示例

### 指定技术栈
```
用户: 生成一个登录页面，使用 Vue

AI:
检测到技术栈: Vue
加载场景: material-light
生成文件:
  - components/Input.vue
  - components/Button.vue
  - pages/LoginPage.vue
  - styles/tokens.css
```

### 自动检测
```
用户: 生成一个按钮组件

AI:
检测到项目中存在 .vue 文件
自动选择技术栈: Vue
生成文件: components/Button.vue
```

### 默认输出
```
用户: 生成一个卡片组件

AI:
未检测到特定技术栈
使用默认技术栈: HTML
生成文件:
  - card.html
  - tokens.css
  - styles.css
```

## 扩展指南

### 添加新技术栈
1. 在 `engine/` 下创建适配器文件
2. 实现 `generate_component()` 和 `generate_page()` 方法
3. 在 `TechStackSelector` 中添加检测逻辑
4. 更新 SKILL.md 文档

### React 适配器示例（规划中）
```python
class ReactAdapter:
    """React 输出适配器"""
    
    def generate_component(self, config: dict) -> str:
        """生成 React 组件"""
        return f"""import {{ FC, ButtonHTMLAttributes }} from 'react'
import './{config['component']}.css'

interface {config['component']}Props extends ButtonHTMLAttributes<HTMLButtonElement> {{
  variant?: 'primary' | 'secondary' | 'ghost'
  size?: 'sm' | 'md' | 'lg'
}}

export const {config['component']}: FC<{config['component']}Props> = ({{
  variant = 'primary',
  size = 'md',
  children,
  ...props
}}) => {{
  return (
    <button
      className={{`button button--${{variant}} button--${{size}}`}}
      {{...props}}
    >
      {{children}}
    </button>
  )
}}"""
```