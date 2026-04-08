# Design Generator

**工业级设计系统生成器** - 让 AI 具备工业级审美能力。

通过三层指令架构（L1 基础审美 → L2 组件行为 → L3 场景特征）实现业务解耦，一键切换 20+ 核心视觉场景，输出 Google 规范代码。

## 特性

- **业务解耦**：三层架构分离，场景配置独立于组件逻辑
- **一键切换**：20+ 预置场景，秒级切换视觉风格
- **规范输出**：Google 代码风格 + WCAG AA 无障碍标准
- **双格式输出**：HTML 快速原型 / Vue 组件库

## 快速开始

### 页面生成

```
生成一个赛博朋克风格的登录页面
创建一个仪表盘页面，用金融科技风格
做一个极光渐变风格的落地页
```

### 组件生成

```
生成一个按钮组件
创建一个表单组件，Vue格式
做一个卡片组件，用极光渐变风格
```

### 风格切换

```
切换到赛博朋克风格
换成金融科技主题
用极光渐变风格重新生成
```

## 预置场景

### Modern Standard (标准现代风格)
| 场景标识 | 场景名称 | 适用场景 |
|----------|----------|----------|
| `material-light` | Material Design 3 浅色 | 通用应用、内容平台 |
| `material-dark` | Material Design 3 深色 | 夜间模式、媒体应用 |
| `apple-minimal` | Apple HIG 极简 | iOS风格应用 |
| `glassmorphism` | 毛玻璃拟态 | 创意展示、品牌页面 |
| `neumorphism` | 新拟态 | 概念设计、艺术项目 |

### Tech Future (科技未来风格)
| 场景标识 | 场景名称 | 适用场景 |
|----------|----------|----------|
| `cyberpunk` | 赛博朋克 | 游戏、科技产品 |
| `neon-dark` | 霓虹深色 | 夜间应用、娱乐平台 |
| `holographic` | 全息投影 | AR/VR、未来科技 |
| `matrix` | 黑客帝国 | 开发者工具、技术社区 |
| `aurora` | 极光渐变 | 创意产品、品牌展示 |

### Professional (专业商务风格)
| 场景标识 | 场景名称 | 适用场景 |
|----------|----------|----------|
| `fintech-minimal` | 金融科技极简 | 金融应用、数据仪表盘 |
| `enterprise-dark` | 企业级深色 | 企业后台、管理系统 |
| `dashboard-pro` | 专业仪表盘 | 数据分析、监控平台 |
| `corporate-clean` | 企业简洁 | 企业官网、商务应用 |
| `saas-modern` | 现代 SaaS | SaaS产品、订阅服务 |

### Playful (趣味创意风格)
| 场景标识 | 场景名称 | 适用场景 |
|----------|----------|----------|
| `colorful-gradient` | 多彩渐变 | 创意产品、年轻用户 |
| `playful-round` | 活泼圆润 | 儿童应用、社交产品 |
| `gamified` | 游戏化 | 游戏平台、激励系统 |
| `cartoon-soft` | 卡通柔和 | 家庭应用、教育产品 |
| `retro-pop` | 复古波普 | 创意展示、艺术项目 |

## 架构

```
L3 场景特征层 (cyberpunk.json, fintech-minimal.json, ...)
        │
        │ extends + overrides
        ▼
L1 基础审美层 (base.json, material3.json, ...)
        │
        │ 定义默认值
        ▼
    最终输出
```

## 目录结构

```
design-generator/
├── SKILL.md                    # Skill 入口文件
├── engine/                     # Python 核心引擎
│   ├── parser.py               # 配置解析器
│   ├── token_generator.py      # 令牌生成器
│   ├── component_generator.py  # 组件生成器
│   ├── scenario_merger.py      # 场景合并器
│   └── validator.py            # 输出验证器
├── configs/                    # JSON 配置层
│   ├── foundations/            # L1 基础层 (5个)
│   ├── components/             # L2 组件层 (6个)
│   └── scenarios/              # L3 场景层 (20个)
├── templates/                  # 代码模板
│   ├── html/
│   └── vue/
├── references/                 # 参考文档
├── examples/                   # 示例输出
│   ├── fintech-dashboard/
│   └── cyberpunk-landing/
└── showcases/                  # 范例库
```

## 输出示例

### 设计令牌 (tokens.css)

```css
:root {
  /* COLORS */
  --color-primary: #00FFFF;
  --color-primary-hover: #33FFFF;
  --color-background: #0A0A0F;
  --color-surface: #1A1A2E;
  
  /* RADIUS */
  --radius-sm: 0;
  --radius-md: 2px;
  
  /* SHADOW */
  --shadow-glow-primary: 0 0 20px rgba(0, 255, 255, 0.5);
}
```

## 规范

- **代码风格**：Google HTML/CSS 规范
- **无障碍**：WCAG 2.1 AA 标准
- **命名**：BEM 命名法
- **响应式**：移动优先设计

## License

MIT