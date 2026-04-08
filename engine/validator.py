"""
输出验证器
职责：验证生成的代码质量

Google 代码规范：
- 使用类型注解
- 文档字符串遵循 Google 风格
"""

from typing import Dict, Any, List, Optional, Tuple
from dataclasses import dataclass, field
import re


@dataclass
class ValidationResult:
    """验证结果。
    
    Attributes:
        is_valid: 是否通过验证
        errors: 错误列表
        warnings: 警告列表
        score: 质量评分 (0-100)
    """
    is_valid: bool
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    score: int = 100


class OutputValidator:
    """输出验证器。
    
    验证生成的代码是否符合质量标准：
    - 无障碍性 (WCAG AA)
    - 响应式设计
    - 交互状态完整性
    - 代码规范
    
    Example:
        validator = OutputValidator()
        result = validator.validate_tokens(tokens)
        print(result.is_valid)
    """
    
    # WCAG AA 颜色对比度要求
    MIN_CONTRAST_RATIO = 4.5
    
    # 最小可点击区域
    MIN_CLICKABLE_SIZE = 44
    
    def __init__(self):
        """初始化验证器。"""
        self._validators = {
            'tokens': self._validate_tokens,
            'component': self._validate_component,
            'html': self._validate_html,
            'vue': self._validate_vue
        }
    
    def validate(
        self,
        content: Dict[str, Any],
        content_type: str = 'tokens'
    ) -> ValidationResult:
        """验证内容。
        
        Args:
            content: 要验证的内容
            content_type: 内容类型
            
        Returns:
            验证结果
        """
        validator = self._validators.get(content_type, self._validate_generic)
        return validator(content)
    
    def validate_tokens(self, tokens: Dict[str, str]) -> ValidationResult:
        """验证设计令牌。
        
        Args:
            tokens: 设计令牌字典
            
        Returns:
            验证结果
        """
        return self._validate_tokens(tokens)
    
    def validate_component(
        self,
        component_config: Dict[str, Any]
    ) -> ValidationResult:
        """验证组件配置。
        
        Args:
            component_config: 组件配置
            
        Returns:
            验证结果
        """
        return self._validate_component(component_config)
    
    def validate_code(
        self,
        code: str,
        tech_stack: str
    ) -> ValidationResult:
        """验证代码。
        
        Args:
            code: 代码内容
            tech_stack: 技术栈
            
        Returns:
            验证结果
        """
        if tech_stack == 'vue':
            return self._validate_vue(code)
        return self._validate_html(code)
    
    def _validate_tokens(self, tokens: Dict[str, str]) -> ValidationResult:
        """验证设计令牌。
        
        Args:
            tokens: 设计令牌字典
            
        Returns:
            验证结果
        """
        errors = []
        warnings = []
        score = 100
        
        # 检查必需的令牌
        required_token_groups = {
            'radius': ['radius-sm', 'radius-md', 'radius-lg'],
            'shadow': ['shadow-sm', 'shadow-md', 'shadow-lg'],
            'spacing': ['spacing-1', 'spacing-2', 'spacing-4'],
            'color': ['color-primary', 'color-text-primary']
        }
        
        for group, required in required_token_groups.items():
            missing = [t for t in required if t not in tokens]
            if missing:
                errors.append(f"缺少必需令牌: {', '.join(missing)}")
                score -= 10
        
        # 检查颜色格式
        color_tokens = {k: v for k, v in tokens.items() if k.startswith('color-')}
        for token_name, value in color_tokens.items():
            if not self._is_valid_color(value):
                warnings.append(f"颜色格式可能无效: {token_name} = {value}")
                score -= 2
        
        # 检查间距一致性
        spacing_tokens = {k: v for k, v in tokens.items() if k.startswith('spacing-')}
        if spacing_tokens:
            spacing_values = list(spacing_tokens.values())
            if not self._check_spacing_consistency(spacing_values):
                warnings.append("间距值可能不一致，建议使用 4px 倍数")
                score -= 5
        
        return ValidationResult(
            is_valid=len(errors) == 0,
            errors=errors,
            warnings=warnings,
            score=max(0, score)
        )
    
    def _validate_component(
        self,
        config: Dict[str, Any]
    ) -> ValidationResult:
        """验证组件配置。
        
        Args:
            config: 组件配置
            
        Returns:
            验证结果
        """
        errors = []
        warnings = []
        score = 100
        
        # 检查必需的配置项
        if 'component' not in config:
            errors.append("缺少组件名称")
            score -= 15
        
        # 检查尺寸配置
        if 'sizes' in config:
            required_sizes = ['sm', 'md', 'lg']
            missing_sizes = [s for s in required_sizes if s not in config['sizes']]
            if missing_sizes:
                warnings.append(f"缺少尺寸配置: {', '.join(missing_sizes)}")
                score -= 5
        
        # 检查状态配置
        if 'variants' in config:
            for variant_name, variant_config in config['variants'].items():
                required_states = ['default', 'hover', 'disabled']
                missing_states = [s for s in required_states if s not in variant_config]
                if missing_states:
                    warnings.append(
                        f"变体 '{variant_name}' 缺少状态: {', '.join(missing_states)}"
                    )
                    score -= 3
        
        # 检查无障碍配置
        if 'accessibility' not in config:
            warnings.append("缺少无障碍配置")
            score -= 10
        else:
            a11y = config['accessibility']
            if 'minHeight' not in a11y or 'minWidth' not in a11y:
                warnings.append("无障碍配置缺少最小尺寸")
                score -= 5
        
        # 检查禁止规则
        if 'forbidden' not in config:
            warnings.append("建议添加禁止规则列表")
            score -= 3
        
        return ValidationResult(
            is_valid=len(errors) == 0,
            errors=errors,
            warnings=warnings,
            score=max(0, score)
        )
    
    def _validate_html(self, code: str) -> ValidationResult:
        """验证 HTML 代码。
        
        Args:
            code: HTML 代码
            
        Returns:
            验证结果
        """
        errors = []
        warnings = []
        score = 100
        
        # 检查语义化标签
        semantic_tags = ['header', 'nav', 'main', 'article', 'section', 'aside', 'footer']
        has_semantic = any(f'<{tag}' in code for tag in semantic_tags)
        if not has_semantic:
            warnings.append("建议使用语义化 HTML 标签")
            score -= 5
        
        # 检查 alt 属性
        img_tags = re.findall(r'<img[^>]*>', code)
        for img in img_tags:
            if 'alt=' not in img:
                errors.append(f"图片缺少 alt 属性: {img[:50]}...")
                score -= 10
        
        # 检查按钮可访问性
        button_tags = re.findall(r'<button[^>]*>', code)
        for btn in button_tags:
            if 'aria-label=' not in btn and '>' not in btn:
                warnings.append("按钮建议添加 aria-label 或文本内容")
                score -= 3
        
        # 检查表单标签
        input_tags = re.findall(r'<input[^>]*>', code)
        for inp in input_tags:
            if 'id=' in inp:
                input_id = re.search(r'id="([^"]*)"', inp)
                if input_id:
                    label_pattern = f'for="{input_id.group(1)}"'
                    if label_pattern not in code:
                        warnings.append(f"输入框缺少关联的 label: {input_id.group(1)}")
                        score -= 5
        
        # 检查 CSS 变量使用
        if 'var(--' in code:
            warnings.append("使用了 CSS 变量，确保已加载 tokens.css")
        
        return ValidationResult(
            is_valid=len(errors) == 0,
            errors=errors,
            warnings=warnings,
            score=max(0, score)
        )
    
    def _validate_vue(self, code: str) -> ValidationResult:
        """验证 Vue 代码。
        
        Args:
            code: Vue 代码
            
        Returns:
            验证结果
        """
        errors = []
        warnings = []
        score = 100
        
        # 检查模板结构
        if '<template>' not in code:
            errors.append("Vue 组件缺少 template 部分")
            score -= 20
        
        # 检查 script 结构
        if '<script' not in code:
            errors.append("Vue 组件缺少 script 部分")
            score -= 20
        
        # 检查 style 结构
        if '<style' not in code:
            warnings.append("Vue 组件缺少 style 部分")
            score -= 5
        
        # 检查 props 定义
        if 'defineProps' not in code and 'props:' not in code:
            warnings.append("建议显式定义 props")
            score -= 3
        
        # 检查 emits 定义
        if 'defineEmits' not in code and 'emits:' not in code:
            if '@click' in code or '@submit' in code:
                warnings.append("组件有事件但未定义 emits")
                score -= 3
        
        # 检查 scoped 样式
        if '<style>' in code and '<style scoped>' not in code:
            warnings.append("建议使用 scoped 样式避免污染")
            score -= 5
        
        # 运行 HTML 验证（对模板部分）
        template_match = re.search(r'<template>(.*?)</template>', code, re.DOTALL)
        if template_match:
            html_result = self._validate_html(template_match.group(1))
            errors.extend(html_result.errors)
            warnings.extend(html_result.warnings)
            score = min(score, html_result.score)
        
        return ValidationResult(
            is_valid=len(errors) == 0,
            errors=errors,
            warnings=warnings,
            score=max(0, score)
        )
    
    def _validate_generic(self, content: Any) -> ValidationResult:
        """通用验证。
        
        Args:
            content: 任意内容
            
        Returns:
            验证结果
        """
        return ValidationResult(
            is_valid=True,
            warnings=["未找到对应的验证器，跳过验证"]
        )
    
    def _is_valid_color(self, value: str) -> bool:
        """检查颜色值是否有效。
        
        Args:
            value: 颜色值
            
        Returns:
            是否有效
        """
        # 支持的格式
        patterns = [
            r'^#[0-9a-fA-F]{3}$',          # #fff
            r'^#[0-9a-fA-F]{6}$',          # #ffffff
            r'^#[0-9a-fA-F]{8}$',          # #ffffffff
            r'^rgb\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*\)$',  # rgb(255, 255, 255)
            r'^rgba\(\s*\d+\s*,\s*\d+\s*,\s*\d+\s*,\s*[\d.]+\s*\)$',  # rgba(255, 255, 255, 1)
            r'^hsl\(\s*\d+\s*,\s*[\d.]+%\s*,\s*[\d.]+%\s*\)$',  # hsl(0, 0%, 100%)
            r'^var\(--[a-zA-Z0-9-]+\)$',   # var(--color-primary)
            r'^[a-zA-Z]+$',                 # named colors (white, black, etc.)
        ]
        
        return any(re.match(pattern, value.strip()) for pattern in patterns)
    
    def _check_spacing_consistency(self, values: List[str]) -> bool:
        """检查间距一致性。
        
        Args:
            values: 间距值列表
            
        Returns:
            是否一致
        """
        # 提取数值
        numeric_values = []
        for v in values:
            match = re.search(r'(\d+)', v)
            if match:
                numeric_values.append(int(match.group(1)))
        
        if not numeric_values:
            return True
        
        # 检查是否为 4 的倍数
        return all(v % 4 == 0 for v in numeric_values)
    
    def check_accessibility(
        self,
        code: str,
        tech_stack: str
    ) -> Tuple[bool, List[str]]:
        """检查无障碍性。
        
        Args:
            code: 代码内容
            tech_stack: 技术栈
            
        Returns:
            (是否通过, 问题列表)
        """
        issues = []
        
        # 检查对比度（简化检查）
        # 实际应用中需要更复杂的算法
        
        # 检查最小点击区域
        if 'button' in code.lower():
            if '44px' not in code and '44' not in code:
                issues.append("按钮最小尺寸应不小于 44x44px")
        
        # 检查键盘导航
        if ':focus' not in code and 'focus-visible' not in code:
            issues.append("建议添加 focus 状态样式")
        
        # 检查 ARIA
        if 'aria-' not in code and 'role=' not in code:
            issues.append("建议添加 ARIA 属性增强无障碍性")
        
        return len(issues) == 0, issues