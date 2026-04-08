# 三层架构详解

## 概述

设计生成器采用三层指令系统，实现业务解耦和场景快速切换。

```
┌─────────────────────────────────────────────────────────────┐
│                    L3 场景特征层                             │
│    cyberpunk.json, fintech-minimal.json, ...               │
│    覆盖 L1 默认值，定义场景独特风格                          │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ extends + overrides
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    L2 组件行为层                             │
│    button.json, form.json, card.json, ...                  │
│    定义组件状态、交互逻辑、无障碍规则                        │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ uses
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    L1 基础审美层                             │
│    base.json, material3.json, apple-hig.json, ...          │
│    定义圆角、阴影、网格、排版的物理规则                      │
└─────────────────────────────────────────────────────────────┘
```

## L1 基础审美层

### 职责
定义设计系统的物理规则，包括：
- 圆角规则 (radius)
- 阴影规则 (shadow)
- 间距规则 (spacing)
- 排版规则 (typography)
- 动画规则 (animation)
- 网格规则 (grid)
- 颜色规则 (colors)

### 配置文件
| 文件 | 描述 |
|------|------|
| `base.json` | 基础物理规则，所有场景的默认值 |
| `material3.json` | Material Design 3 覆盖规则 |
| `apple-hig.json` | Apple HIG 覆盖规则 |
| `ant-design.json` | Ant Design 覆盖规则 |
| `fluent.json` | Fluent Design 覆盖规则 |

### 配置示例

```json
{
  "layer": "L1",
  "name": "base",
  "description": "基础物理规则",
  "rules": {
    "radius": {
      "none": "0",
      "sm": "4px",
      "md": "8px",
      "lg": "16px",
      "xl": "24px",
      "full": "9999px"
    },
    "shadow": {
      "none": "none",
      "sm": "0 1px 2px rgba(0,0,0,0.05)",
      "md": "0 4px 6px rgba(0,0,0,0.1)",
      "lg": "0 10px 15px rgba(0,0,0,0.1)",
      "xl": "0 20px 25px rgba(0,0,0,0.15)"
    },
    "spacing": {
      "0": "0",
      "1": "4px",
      "2": "8px",
      "3": "12px",
      "4": "16px",
      "5": "20px",
      "6": "24px",
      "8": "32px",
      "10": "40px",
      "12": "48px"
    }
  }
}
```

## L2 组件行为层

### 职责
定义组件的交互行为，包括：
- 尺寸变体 (sizes)
- 状态变体 (variants)
- 交互状态 (states)
- 无障碍规则 (accessibility)
- 动画效果 (animations)

### 配置文件
| 文件 | 描述 |
|------|------|
| `button.json` | 按钮组件 |
| `card.json` | 卡片组件 |
| `form.json` | 表单组件 |
| `navigation.json` | 导航组件 |
| `data-display.json` | 数据展示组件 |
| `feedback.json` | 反馈组件 |

### 配置示例

```json
{
  "layer": "L2",
  "component": "Button",
  "description": "按钮组件规范",
  "base": {
    "display": "inline-flex",
    "alignItems": "center",
    "justifyContent": "center",
    "borderRadius": "var(--radius-md)",
    "fontWeight": "var(--font-weight-medium)",
    "transition": "all var(--duration-fast) var(--ease-out)"
  },
  "sizes": {
    "sm": {
      "height": "32px",
      "paddingX": "var(--spacing-3)",
      "fontSize": "var(--font-size-sm)"
    },
    "md": {
      "height": "40px",
      "paddingX": "var(--spacing-4)",
      "fontSize": "var(--font-size-base)"
    },
    "lg": {
      "height": "48px",
      "paddingX": "var(--spacing-6)",
      "fontSize": "var(--font-size-lg)"
    }
  },
  "variants": {
    "primary": {
      "default": {
        "background": "var(--color-primary)",
        "color": "var(--color-on-primary)"
      },
      "hover": {
        "background": "var(--color-primary-hover)",
        "boxShadow": "var(--shadow-md)"
      },
      "active": {
        "background": "var(--color-primary-active)"
      },
      "focus": {
        "outline": "2px solid var(--color-primary)",
        "outlineOffset": "2px"
      },
      "disabled": {
        "opacity": "0.5",
        "cursor": "not-allowed"
      }
    }
  },
  "accessibility": {
    "minClickArea": "44x44px",
    "focusVisible": true,
    "ariaLabel": "required when icon-only"
  }
}
```

## L3 场景特征层

### 职责
定义场景的独特风格，通过覆盖 L1 默认值实现：
- 颜色覆盖
- 圆角覆盖
- 阴影覆盖
- 字体覆盖
- 动画覆盖

### 场景分类

#### Modern Standard (标准现代风格)
| 场景 | 圆角 | 阴影 | 主色 |
|------|------|------|------|
| material-light | 中等 | 柔和 | 紫色 |
| material-dark | 中等 | 柔和 | 霓虹紫 |
| apple-minimal | 大圆角 | 极轻 | 系统蓝 |
| glassmorphism | 中等 | 模糊 | 半透明 |
| neumorphism | 中等 | 凸起 | 灰色 |

#### Tech Future (科技未来风格)
| 场景 | 圆角 | 阴影 | 主色 |
|------|------|------|------|
| cyberpunk | 无/锐利 | 发光 | 青色 |
| neon-dark | 小 | 发光 | 霓虹 |
| holographic | 小 | 发光 | 全息 |
| matrix | 无 | 发光 | 绿色 |
| aurora | 大 | 渐变 | 紫青粉 |

#### Professional (专业商务风格)
| 场景 | 圆角 | 阴影 | 主色 |
|------|------|------|------|
| fintech-minimal | 小 | 清晰 | 蓝色 |
| enterprise-dark | 小 | 清晰 | 灰蓝 |
| dashboard-pro | 小 | 清晰 | 蓝色 |
| corporate-clean | 中等 | 清晰 | 深蓝 |
| saas-modern | 中等 | 柔和 | 紫色 |

#### Playful (趣味创意风格)
| 场景 | 圆角 | 阴影 | 主色 |
|------|------|------|------|
| colorful-gradient | 大 | 柔和 | 渐变 |
| playful-round | 超大 | 柔和 | 多彩 |
| gamified | 中等 | 发光 | 金色 |
| cartoon-soft | 大 | 柔和 | 粉色 |
| retro-pop | 无 | 硬边 | 多彩 |

### 配置示例

```json
{
  "layer": "L3",
  "name": "cyberpunk",
  "description": "赛博朋克风格",
  "extends": "base",
  "overrides": {
    "colors": {
      "primary": "#00FFFF",
      "primary-hover": "#33FFFF",
      "secondary": "#FF00FF",
      "background": "#0A0A0F",
      "surface": "#1A1A2E",
      "text-primary": "#E0E0E0"
    },
    "radius": {
      "sm": "0",
      "md": "2px",
      "lg": "2px"
    },
    "shadow": {
      "glow-primary": "0 0 20px rgba(0, 255, 255, 0.5)",
      "glow-secondary": "0 0 20px rgba(255, 0, 255, 0.5)",
      "md": "0 0 20px rgba(0, 255, 255, 0.4)"
    },
    "typography": {
      "font-sans": "'Orbitron', 'Rajdhani', sans-serif"
    }
  }
}
```

## 配置合并规则

### 合并顺序
```
1. 加载 L1 base.json (基础默认值)
2. 加载 L1 design-system.json (设计系统覆盖，如 material3.json)
3. 加载 L2 component.json (组件行为)
4. 加载 L3 scenario.json (场景特征覆盖)
```

### 深度合并策略
```python
def deep_merge(base: dict, override: dict) -> dict:
    """递归合并两个字典，override 覆盖 base"""
    result = base.copy()
    for key, value in override.items():
        if key in result and isinstance(result[key], dict) and isinstance(value, dict):
            result[key] = deep_merge(result[key], value)
        else:
            result[key] = value
    return result
```

### 合并示例

```json
// L1 base.json
{
  "radius": { "md": "8px" },
  "colors": { "primary": "#6750A4" }
}

// L3 cyberpunk.json
{
  "overrides": {
    "radius": { "md": "2px" },
    "colors": { "primary": "#00FFFF" }
  }
}

// 最终合并结果
{
  "radius": { "md": "2px" },  // 被覆盖
  "colors": { "primary": "#00FFFF" }  // 被覆盖
}
```

## 扩展指南

### 添加新场景
1. 在 `configs/scenarios/` 下创建新 JSON 文件
2. 继承 `base` 或其他设计系统
3. 定义 `overrides` 覆盖默认值
4. 在 SKILL.md 中添加场景描述

### 添加新组件
1. 在 `configs/components/` 下创建新 JSON 文件
2. 定义 `base`、`sizes`、`variants`、`states`
3. 添加 `accessibility` 规则
4. 在 `engine/component_generator.py` 中添加模板

### 添加新设计系统
1. 在 `configs/foundations/` 下创建新 JSON 文件
2. 定义该设计系统的独特规则
3. 在场景配置中通过 `extends` 引用