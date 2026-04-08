# 无障碍设计指南

## 概述

设计生成器输出的代码遵循 WCAG 2.1 AA 标准，确保所有用户都能无障碍使用。

## WCAG 2.1 AA 核心要求

### 1. 可感知 (Perceivable)

#### 颜色对比度
```css
/* 正文文本：对比度 ≥ 4.5:1 */
.text {
  color: var(--color-text-primary);
  background: var(--color-background);
  /* 对比度检查通过 */
}

/* 大文本（18px+ 或 14px+ 加粗）：对比度 ≥ 3:1 */
.heading {
  font-size: 24px;
  font-weight: var(--font-weight-bold);
  color: var(--color-text-primary);
  background: var(--color-background);
  /* 对比度检查通过 */
}
```

#### 颜色对比度验证
```python
def check_contrast(foreground: str, background: str) -> float:
    """计算颜色对比度"""
    fg_lum = relative_luminance(foreground)
    bg_lum = relative_luminance(background)
    lighter = max(fg_lum, bg_lum)
    darker = min(fg_lum, bg_lum)
    return (lighter + 0.05) / (darker + 0.05)

def relative_luminance(hex_color: str) -> float:
    """计算相对亮度"""
    r, g, b = hex_to_rgb(hex_color)
    r = r / 255
    g = g / 255
    b = b / 255
    r = r / 12.92 if r <= 0.03928 else ((r + 0.055) / 1.055) ** 2.4
    g = g / 12.92 if g <= 0.03928 else ((g + 0.055) / 1.055) ** 2.4
    b = b / 12.92 if b <= 0.03928 else ((b + 0.055) / 1.055) ** 2.4
    return 0.2126 * r + 0.7152 * g + 0.0722 * b
```

#### 非文本对比度
```css
/* UI 组件：对比度 ≥ 3:1 */
.button {
  border: 2px solid var(--color-primary);
  /* 边框与背景对比度 ≥ 3:1 */
}

.input {
  border: 1px solid var(--color-border);
  /* 边框与背景对比度 ≥ 3:1 */
}
```

### 2. 可操作 (Operable)

#### 键盘可访问
```html
<!-- 所有交互元素可通过键盘访问 -->
<button tabindex="0">可聚焦按钮</button>

<!-- 自定义组件需要键盘支持 -->
<div
  role="button"
  tabindex="0"
  @click="handleClick"
  @keydown.enter="handleClick"
  @keydown.space="handleClick"
>
  自定义按钮
</div>
```

#### 焦点可见
```css
/* 焦点状态必须可见 */
:focus {
  outline: none; /* 移除默认轮廓 */
}

:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: 2px;
}

/* 或使用 box-shadow */
:focus-visible {
  box-shadow: 0 0 0 3px var(--color-primary-alpha);
}
```

#### 点击区域大小
```css
/* 最小点击区域 44x44px */
.button {
  min-width: 44px;
  min-height: 44px;
}

/* 或使用伪元素扩大点击区域 */
.link {
  position: relative;
}

.link::before {
  content: '';
  position: absolute;
  top: -8px;
  left: -8px;
  right: -8px;
  bottom: -8px;
}
```

### 3. 可理解 (Understandable)

#### 表单标签
```html
<!-- 每个表单控件必须有标签 -->
<label for="username">用户名</label>
<input type="text" id="username" name="username">

<!-- 隐式标签 -->
<label>
  邮箱
  <input type="email" name="email">
</label>

<!-- 使用 aria-label（无可见标签时） -->
<input type="search" aria-label="搜索">
```

#### 错误提示
```html
<!-- 关联错误信息 -->
<label for="email">邮箱</label>
<input
  type="email"
  id="email"
  aria-describedby="email-error"
  aria-invalid="true"
>
<span id="email-error" role="alert">
  请输入有效的邮箱地址
</span>
```

#### 必填标识
```html
<!-- 使用 aria-required -->
<input type="text" aria-required="true">

<!-- 或 HTML5 required -->
<input type="text" required>

<!-- 视觉标识 -->
<label>
  用户名 <span aria-hidden="true">*</span>
  <input type="text" required>
</label>
```

### 4. 健壮 (Robust)

#### 语义化 HTML
```html
<!-- 使用正确的语义标签 -->
<header>...</header>
<nav>...</nav>
<main>...</main>
<article>...</article>
<section>...</section>
<aside>...</aside>
<footer>...</footer>

<!-- 使用正确的角色 -->
<button>按钮</button>  <!-- 而非 <div onclick="..."> -->
<a href="...">链接</a>  <!-- 而非 <span onclick="..."> -->
```

#### ARIA 属性
```html
<!-- 状态属性 -->
<button aria-pressed="true">已收藏</button>
<button aria-expanded="false">展开菜单</button>

<!-- 角色属性 -->
<div role="dialog" aria-modal="true" aria-labelledby="dialog-title">
  <h2 id="dialog-title">对话框标题</h2>
</div>

<!-- 实时区域 -->
<div role="status" aria-live="polite">操作成功</div>
<div role="alert" aria-live="assertive">错误警告</div>
```

## 组件无障碍规范

### 按钮 (Button)
```html
<!-- 基础按钮 -->
<button type="button">按钮文字</button>

<!-- 图标按钮 -->
<button aria-label="关闭对话框">
  <svg aria-hidden="true">...</svg>
</button>

<!-- 禁用状态 -->
<button disabled aria-disabled="true">禁用按钮</button>

<!-- 加载状态 -->
<button disabled aria-busy="true">
  <span class="sr-only">加载中</span>
  <svg aria-hidden="true">...</svg>
</button>
```

### 表单 (Form)
```html
<form aria-labelledby="form-title">
  <h2 id="form-title">登录表单</h2>
  
  <div class="form-group">
    <label for="username">用户名</label>
    <input
      type="text"
      id="username"
      name="username"
      required
      aria-required="true"
      autocomplete="username"
    >
  </div>
  
  <div class="form-group">
    <label for="password">密码</label>
    <input
      type="password"
      id="password"
      name="password"
      required
      aria-required="true"
      autocomplete="current-password"
      aria-describedby="password-hint"
    >
    <span id="password-hint">至少 8 个字符</span>
  </div>
  
  <button type="submit">登录</button>
</form>
```

### 卡片 (Card)
```html
<article class="card" aria-labelledby="card-title">
  <img src="..." alt="卡片图片描述">
  <div class="card__body">
    <h3 id="card-title">卡片标题</h3>
    <p>卡片内容描述</p>
  </div>
  <div class="card__actions">
    <button>操作</button>
  </div>
</article>
```

### 导航 (Navigation)
```html
<nav aria-label="主导航">
  <ul role="menubar">
    <li role="none">
      <a role="menuitem" href="/">首页</a>
    </li>
    <li role="none">
      <a role="menuitem" href="/products" aria-current="page">产品</a>
    </li>
    <li role="none">
      <button
        role="menuitem"
        aria-haspopup="true"
        aria-expanded="false"
      >
        更多
      </button>
      <ul role="menu" aria-label="更多菜单">
        <li role="none">
          <a role="menuitem" href="/about">关于</a>
        </li>
      </ul>
    </li>
  </ul>
</nav>
```

### 对话框 (Dialog)
```html
<div
  role="dialog"
  aria-modal="true"
  aria-labelledby="dialog-title"
  aria-describedby="dialog-desc"
>
  <h2 id="dialog-title">确认删除</h2>
  <p id="dialog-desc">此操作不可撤销，确定要删除吗？</p>
  <div class="dialog__actions">
    <button>取消</button>
    <button>确认删除</button>
  </div>
</div>
```

### 标签页 (Tabs)
```html
<div class="tabs">
  <div role="tablist" aria-label="设置标签页">
    <button
      role="tab"
      id="tab-1"
      aria-selected="true"
      aria-controls="panel-1"
    >
      常规
    </button>
    <button
      role="tab"
      id="tab-2"
      aria-selected="false"
      aria-controls="panel-2"
      tabindex="-1"
    >
      高级
    </button>
  </div>
  <div
    role="tabpanel"
    id="panel-1"
    aria-labelledby="tab-1"
  >
    常规设置内容
  </div>
  <div
    role="tabpanel"
    id="panel-2"
    aria-labelledby="tab-2"
    hidden
  >
    高级设置内容
  </div>
</div>
```

## 屏幕阅读器支持

### 隐藏装饰性元素
```html
<!-- 图标仅作装饰 -->
<svg aria-hidden="true">...</svg>

<!-- 装饰性图片 -->
<img src="decoration.png" alt="" role="presentation">
```

### 仅对屏幕阅读器可见
```css
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}
```

### 跳过链接
```html
<a href="#main-content" class="skip-link">
  跳到主要内容
</a>

<main id="main-content">
  ...
</main>
```

```css
.skip-link {
  position: absolute;
  top: -40px;
  left: 0;
  padding: 8px;
  z-index: 100;
}

.skip-link:focus {
  top: 0;
}
```

## 验证清单

### 自动化检查
- [ ] 颜色对比度 ≥ 4.5:1 (正文)
- [ ] 颜色对比度 ≥ 3:1 (大文本、UI 组件)
- [ ] 所有图片有 alt 属性
- [ ] 所有表单控件有 label
- [ ] 所有交互元素可键盘访问
- [ ] 焦点状态可见

### 手动检查
- [ ] 键盘导航顺序合理
- [ ] 屏幕阅读器测试通过
- [ ] 放大 200% 后可用
- [ ] 颜色不作为唯一信息传达方式
- [ ] 动画可暂停/关闭

## 工具推荐

### 自动化工具
- axe DevTools
- WAVE
- Lighthouse
- Pa11y

### 屏幕阅读器
- NVDA (Windows, 免费)
- JAWS (Windows)
- VoiceOver (macOS/iOS)
- TalkBack (Android)

### 对比度检查
- WebAIM Contrast Checker
- Colour Contrast Analyser