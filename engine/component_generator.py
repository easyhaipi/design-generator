"""
组件代码生成器
职责：根据配置生成 HTML/Vue 组件代码

Google 代码规范：
- 使用类型注解
- 文档字符串遵循 Google 风格
"""

from typing import Dict, Any, Optional, List
from pathlib import Path
from string import Template
from dataclasses import dataclass
import re


@dataclass
class ComponentOutput:
    """组件输出结果。
    
    Attributes:
        component_name: 组件名称
        file_name: 文件名
        content: 代码内容
        tech_stack: 技术栈
        dependencies: 依赖列表
    """
    component_name: str
    file_name: str
    content: str
    tech_stack: str
    dependencies: List[str]


class ComponentGenerator:
    """组件代码生成器。
    
    根据组件配置和设计令牌生成 HTML 或 Vue 组件代码。
    
    Example:
        generator = ComponentGenerator(Path("templates"))
        output = generator.generate("button", config, "vue")
        print(output.content)
    """
    
    def __init__(self, template_dir: Optional[Path] = None):
        """初始化组件生成器。
        
        Args:
            template_dir: 模板文件目录
        """
        self.template_dir = template_dir
        self._templates: Dict[str, Template] = {}
        self._built_in_templates = self._create_built_in_templates()
    
    def generate(
        self,
        component: str,
        config: Dict[str, Any],
        tech_stack: str = 'html',
        tokens: Optional[Dict[str, str]] = None
    ) -> ComponentOutput:
        """生成组件代码。
        
        Args:
            component: 组件名称
            config: 组件配置
            tech_stack: 技术栈 (html/vue)
            tokens: 设计令牌（可选）
            
        Returns:
            组件输出结果
        """
        # 准备模板变量
        template_vars = self._prepare_template_vars(config, tokens or {})
        
        # 加载模板
        template = self._load_template(component, tech_stack)
        
        # 渲染模板
        content = self._render(template, template_vars)
        
        # 确定文件名
        file_ext = 'vue' if tech_stack == 'vue' else 'html'
        file_name = f"{self._to_kebab_case(component)}.{file_ext}"
        
        # 提取依赖
        dependencies = self._extract_dependencies(config)
        
        return ComponentOutput(
            component_name=component,
            file_name=file_name,
            content=content,
            tech_stack=tech_stack,
            dependencies=dependencies
        )
    
    def generate_multiple(
        self,
        components: Dict[str, Dict[str, Any]],
        tech_stack: str = 'html',
        tokens: Optional[Dict[str, str]] = None
    ) -> List[ComponentOutput]:
        """批量生成多个组件。
        
        Args:
            components: 组件配置字典
            tech_stack: 技术栈
            tokens: 设计令牌
            
        Returns:
            组件输出列表
        """
        outputs = []
        for comp_name, comp_config in components.items():
            output = self.generate(comp_name, comp_config, tech_stack, tokens)
            outputs.append(output)
        return outputs
    
    def _prepare_template_vars(
        self,
        config: Dict[str, Any],
        tokens: Dict[str, str]
    ) -> Dict[str, Any]:
        """准备模板变量。
        
        Args:
            config: 组件配置
            tokens: 设计令牌
            
        Returns:
            模板变量字典
        """
        vars_dict = {
            'component_name': config.get('component', 'Component'),
            'description': config.get('description', ''),
        }
        
        # 添加基础样式
        if 'base' in config:
            vars_dict['base_styles'] = self._dict_to_css(config['base'])
        
        # 添加尺寸样式
        if 'sizes' in config:
            vars_dict['sizes_styles'] = self._generate_sizes_css(config['sizes'])
        
        # 添加变体样式
        if 'variants' in config:
            vars_dict['variants_styles'] = self._generate_variants_css(config['variants'])
        
        # 添加设计令牌
        vars_dict.update(tokens)
        
        return vars_dict
    
    def _load_template(self, component: str, tech_stack: str) -> Template:
        """加载模板。
        
        Args:
            component: 组件名称
            tech_stack: 技术栈
            
        Returns:
            模板对象
        """
        cache_key = f'{tech_stack}/{component}'
        
        if cache_key not in self._templates:
            # 尝试从文件加载
            if self.template_dir:
                template_path = self.template_dir / tech_stack / f'{component}.tmpl'
                if template_path.exists():
                    with open(template_path, 'r', encoding='utf-8') as f:
                        self._templates[cache_key] = Template(f.read())
                        return self._templates[cache_key]
            
            # 使用内置模板
            if component in self._built_in_templates.get(tech_stack, {}):
                self._templates[cache_key] = Template(
                    self._built_in_templates[tech_stack][component]
                )
            else:
                # 使用通用模板
                self._templates[cache_key] = Template(
                    self._built_in_templates.get(tech_stack, {}).get('_default', '')
                )
        
        return self._templates[cache_key]
    
    def _render(self, template: Template, variables: Dict[str, Any]) -> str:
        """渲染模板。
        
        Args:
            template: 模板对象
            variables: 变量字典
            
        Returns:
            渲染后的内容
        """
        try:
            return template.safe_substitute(variables)
        except Exception as e:
            return f"/* 模板渲染错误: {e} */"
    
    def _dict_to_css(self, styles: Dict[str, Any]) -> str:
        """将字典转换为 CSS 字符串。
        
        Args:
            styles: 样式字典
            
        Returns:
            CSS 字符串
        """
        css_parts = []
        for key, value in styles.items():
            css_key = self._camel_to_kebab(key)
            css_parts.append(f'  {css_key}: {value};')
        return '\n'.join(css_parts)
    
    def _generate_sizes_css(self, sizes: Dict[str, Any]) -> str:
        """生成尺寸 CSS。
        
        Args:
            sizes: 尺寸配置
            
        Returns:
            CSS 字符串
        """
        css_parts = []
        for size_name, styles in sizes.items():
            css_parts.append(f'.{size_name} {{')
            css_parts.append(self._dict_to_css(styles))
            css_parts.append('}')
        return '\n'.join(css_parts)
    
    def _generate_variants_css(self, variants: Dict[str, Any]) -> str:
        """生成变体 CSS。
        
        Args:
            variants: 变体配置
            
        Returns:
            CSS 字符串
        """
        css_parts = []
        for variant_name, states in variants.items():
            for state_name, styles in states.items():
                if state_name == 'default':
                    selector = f'.{variant_name}'
                else:
                    selector = f'.{variant_name}:{state_name}'
                
                css_parts.append(f'{selector} {{')
                css_parts.append(self._dict_to_css(styles))
                css_parts.append('}')
        return '\n'.join(css_parts)
    
    def _extract_dependencies(self, config: Dict[str, Any]) -> List[str]:
        """提取组件依赖。
        
        Args:
            config: 组件配置
            
        Returns:
            依赖列表
        """
        dependencies = []
        if 'dependencies' in config:
            dependencies.extend(config['dependencies'])
        return dependencies
    
    def _camel_to_kebab(self, name: str) -> str:
        """将驼峰命名转换为短横线命名。
        
        Args:
            name: 驼峰命名的字符串
            
        Returns:
            短横线命名的字符串
        """
        result = []
        for i, char in enumerate(name):
            if char.isupper() and i > 0:
                result.append('-')
            result.append(char.lower())
        return ''.join(result)
    
    def _to_kebab_case(self, name: str) -> str:
        """转换为 kebab-case。
        
        Args:
            name: 输入字符串
            
        Returns:
            kebab-case 字符串
        """
        # 处理驼峰
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1-\2', name)
        return re.sub('([a-z0-9])([A-Z])', r'\1-\2', s1).lower()
    
    def _create_built_in_templates(self) -> Dict[str, Dict[str, str]]:
        """创建内置模板。
        
        Returns:
            内置模板字典
        """
        return {
            'html': {
                '_default': '''<!-- ${component_name} Component -->
<!-- Auto-generated by design-generator -->

<div class="${component_name}">
  <!-- Component content -->
</div>

<style>
.${component_name} {
${base_styles}
}
</style>
''',
                'button': '''<!-- Button Component -->
<!-- Auto-generated by design-generator -->

<button class="btn ${variant} ${size}" ${disabled}>
  <slot>Button</slot>
</button>

<style>
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border: 1px solid transparent;
  cursor: pointer;
  user-select: none;
  transition: all var(--duration-normal) var(--easing-ease-out);
  font-family: var(--font-sans);
  font-weight: var(--font-medium);
}

/* Sizes */
.btn-sm {
  padding: var(--spacing-1.5) var(--spacing-3);
  font-size: var(--font-size-sm);
  height: 32px;
  border-radius: var(--radius-sm);
}

.btn-md {
  padding: var(--spacing-2) var(--spacing-4);
  font-size: var(--font-size-base);
  height: 40px;
  border-radius: var(--radius-md);
}

.btn-lg {
  padding: var(--spacing-3) var(--spacing-6);
  font-size: var(--font-size-lg);
  height: 48px;
  border-radius: var(--radius-md);
}

/* Variants */
.btn-primary {
  background: var(--color-primary);
  color: var(--color-on-primary);
  border-color: var(--color-primary);
}

.btn-primary:hover:not(:disabled) {
  background: var(--color-primary-hover);
  box-shadow: var(--shadow-md);
}

.btn-secondary {
  background: var(--color-secondary);
  color: var(--color-on-secondary);
}

.btn-outline {
  background: transparent;
  color: var(--color-primary);
  border-color: var(--color-primary);
}

.btn-ghost {
  background: transparent;
  color: var(--color-primary);
}

/* States */
.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.btn:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: 2px;
}
</style>
''',
                'card': '''<!-- Card Component -->
<!-- Auto-generated by design-generator -->

<div class="card">
  <div class="card-header">
    <h3 class="card-title">${title}</h3>
  </div>
  <div class="card-body">
    <slot>Card content</slot>
  </div>
  <div class="card-footer">
    <slot name="footer"></slot>
  </div>
</div>

<style>
.card {
  background: var(--color-surface);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.card-header {
  padding: var(--spacing-4);
  border-bottom: 1px solid var(--color-border);
}

.card-title {
  margin: 0;
  font-size: var(--font-size-lg);
  font-weight: var(--font-semibold);
  color: var(--color-text-primary);
}

.card-body {
  padding: var(--spacing-4);
}

.card-footer {
  padding: var(--spacing-4);
  border-top: 1px solid var(--color-border);
  background: var(--color-background-secondary);
}
</style>
''',
                'form': '''<!-- Form Component -->
<!-- Auto-generated by design-generator -->

<form class="form" @submit.prevent="handleSubmit">
  <div class="form-group">
    <label class="form-label" for="input">${label}</label>
    <input 
      class="form-input" 
      id="input"
      type="${type}"
      placeholder="${placeholder}"
    />
    <span class="form-error">${error}</span>
  </div>
</form>

<style>
.form {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-4);
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: var(--spacing-1);
}

.form-label {
  font-size: var(--font-size-sm);
  font-weight: var(--font-medium);
  color: var(--color-text-primary);
}

.form-input {
  padding: var(--spacing-2) var(--spacing-3);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  font-size: var(--font-size-base);
  transition: border-color var(--duration-fast) var(--easing-ease-out);
}

.form-input:focus {
  outline: none;
  border-color: var(--color-primary);
  box-shadow: 0 0 0 3px var(--color-primary-bg);
}

.form-error {
  font-size: var(--font-size-sm);
  color: var(--color-error);
}
</style>
'''
            },
            'vue': {
                '_default': '''<template>
  <div class="${component_name}">
    <!-- Component content -->
    <slot></slot>
  </div>
</template>

<script setup>
// ${component_name} Component
// Auto-generated by design-generator

defineProps({
  // Props definition
})

defineEmits({
  // Events definition
})
</script>

<style scoped>
.${component_name} {
${base_styles}
}
</style>
''',
                'button': '''<template>
  <button
    :class="buttonClasses"
    :disabled="disabled || loading"
    @click="handleClick"
  >
    <span v-if="loading" class="spinner"></span>
    <slot v-else />
  </button>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  variant: {
    type: String,
    default: 'primary',
    validator: (v) => ['primary', 'secondary', 'outline', 'ghost', 'danger'].includes(v)
  },
  size: {
    type: String,
    default: 'md',
    validator: (v) => ['sm', 'md', 'lg'].includes(v)
  },
  disabled: {
    type: Boolean,
    default: false
  },
  loading: {
    type: Boolean,
    default: false
  }
})

const emit = defineEmits(['click'])

const buttonClasses = computed(() => [
  'btn',
  \`btn-\${props.variant}\`,
  \`btn-\${props.size}\`,
  {
    'btn-disabled': props.disabled,
    'btn-loading': props.loading
  }
])

const handleClick = (event) => {
  if (!props.disabled && !props.loading) {
    emit('click', event)
  }
}
</script>

<style scoped>
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border: 1px solid transparent;
  cursor: pointer;
  user-select: none;
  transition: all var(--duration-normal) var(--easing-ease-out);
  font-family: var(--font-sans);
  font-weight: var(--font-medium);
}

/* Sizes */
.btn-sm {
  padding: var(--spacing-1.5) var(--spacing-3);
  font-size: var(--font-size-sm);
  height: 32px;
  border-radius: var(--radius-sm);
}

.btn-md {
  padding: var(--spacing-2) var(--spacing-4);
  font-size: var(--font-size-base);
  height: 40px;
  border-radius: var(--radius-md);
}

.btn-lg {
  padding: var(--spacing-3) var(--spacing-6);
  font-size: var(--font-size-lg);
  height: 48px;
  border-radius: var(--radius-md);
}

/* Variants */
.btn-primary {
  background: var(--color-primary);
  color: var(--color-on-primary);
  border-color: var(--color-primary);
}

.btn-primary:hover:not(:disabled) {
  background: var(--color-primary-hover);
  box-shadow: var(--shadow-md);
}

.btn-secondary {
  background: var(--color-secondary);
  color: var(--color-on-secondary);
}

.btn-outline {
  background: transparent;
  color: var(--color-primary);
  border-color: var(--color-primary);
}

.btn-ghost {
  background: transparent;
  color: var(--color-primary);
}

/* States */
.btn-disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.btn-loading {
  position: relative;
  color: transparent;
}

.spinner {
  position: absolute;
  width: 16px;
  height: 16px;
  border: 2px solid currentColor;
  border-right-color: transparent;
  border-radius: 50%;
  animation: spin 0.6s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

.btn:focus-visible {
  outline: 2px solid var(--color-primary);
  outline-offset: 2px;
}
</style>
''',
                'card': '''<template>
  <div class="card" :class="{ 'card-hoverable': hoverable }">
    <div v-if="$slots.header || title" class="card-header">
      <slot name="header">
        <h3 class="card-title">{{ title }}</h3>
      </slot>
    </div>
    <div class="card-body">
      <slot></slot>
    </div>
    <div v-if="$slots.footer" class="card-footer">
      <slot name="footer"></slot>
    </div>
  </div>
</template>

<script setup>
defineProps({
  title: {
    type: String,
    default: ''
  },
  hoverable: {
    type: Boolean,
    default: false
  }
})
</script>

<style scoped>
.card {
  background: var(--color-surface);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
  transition: box-shadow var(--duration-normal) var(--easing-ease-out);
}

.card-hoverable:hover {
  box-shadow: var(--shadow-lg);
}

.card-header {
  padding: var(--spacing-4);
  border-bottom: 1px solid var(--color-border);
}

.card-title {
  margin: 0;
  font-size: var(--font-size-lg);
  font-weight: var(--font-semibold);
  color: var(--color-text-primary);
}

.card-body {
  padding: var(--spacing-4);
}

.card-footer {
  padding: var(--spacing-4);
  border-top: 1px solid var(--color-border);
  background: var(--color-background-secondary);
}
</style>
'''
            }
        }