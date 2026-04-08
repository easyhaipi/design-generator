"""
设计令牌生成器
职责：将配置转换为 CSS 变量

Google 代码规范：
- 使用类型注解
- 文档字符串遵循 Google 风格
"""

from typing import Dict, Any, List, Optional
from pathlib import Path
from dataclasses import dataclass
from datetime import datetime


@dataclass
class TokenOutput:
    """令牌输出结果。
    
    Attributes:
        css_content: CSS 变量内容
        json_content: JSON 格式的令牌定义
        scenario_name: 场景名称
        generated_at: 生成时间
    """
    css_content: str
    json_content: str
    scenario_name: str
    generated_at: str


class TokenGenerator:
    """设计令牌生成器。
    
    将配置数据转换为 CSS 变量和 JSON 格式的设计令牌。
    
    Example:
        generator = TokenGenerator()
        output = generator.generate(config.data, "cyberpunk")
        print(output.css_content)
    """
    
    # CSS 变量命名映射
    TOKEN_PREFIXES = {
        'colors': 'color',
        'radius': 'radius',
        'shadow': 'shadow',
        'spacing': 'spacing',
        'typography': 'font',
        'animation': 'duration',
        'grid': 'grid',
        'zIndex': 'z-index'
    }
    
    def __init__(self, template_path: Optional[Path] = None):
        """初始化令牌生成器。
        
        Args:
            template_path: 模板文件路径（可选）
        """
        self.template_path = template_path
    
    def generate(
        self, 
        config: Dict[str, Any], 
        scenario_name: str = "default"
    ) -> TokenOutput:
        """生成设计令牌。
        
        Args:
            config: 配置数据字典
            scenario_name: 场景名称
            
        Returns:
            令牌输出结果
        """
        # 提取令牌
        tokens = self._extract_tokens(config)
        
        # 生成 CSS 内容
        css_content = self._format_css(tokens, scenario_name)
        
        # 生成 JSON 内容
        json_content = self._format_json(tokens, scenario_name)
        
        return TokenOutput(
            css_content=css_content,
            json_content=json_content,
            scenario_name=scenario_name,
            generated_at=datetime.now().isoformat()
        )
    
    def _extract_tokens(self, config: Dict[str, Any]) -> Dict[str, str]:
        """从配置中提取设计令牌。
        
        Args:
            config: 配置数据字典
            
        Returns:
            令牌名称到值的映射
        """
        tokens = {}
        
        # 颜色
        if 'colors' in config:
            tokens.update(self._flatten_colors(config['colors']))
        
        # 圆角
        if 'radius' in config:
            for key, value in config['radius'].items():
                tokens[f'radius-{key}'] = str(value)
        
        # 阴影
        if 'shadow' in config:
            for key, value in config['shadow'].items():
                tokens[f'shadow-{key}'] = str(value)
        
        # 间距
        if 'spacing' in config:
            for key, value in config['spacing'].items():
                tokens[f'spacing-{key}'] = str(value)
        
        # 排版
        if 'typography' in config:
            tokens.update(self._flatten_typography(config['typography']))
        
        # 动画
        if 'animation' in config:
            tokens.update(self._flatten_animation(config['animation']))
        
        # 网格
        if 'grid' in config:
            tokens.update(self._flatten_grid(config['grid']))
        
        # Z-Index
        if 'zIndex' in config:
            for key, value in config['zIndex'].items():
                tokens[f'z-index-{self._camel_to_kebab(key)}'] = str(value)
        
        return tokens
    
    def _flatten_colors(
        self, 
        colors: Dict[str, Any], 
        prefix: str = 'color'
    ) -> Dict[str, str]:
        """展平颜色配置。
        
        Args:
            colors: 颜色配置字典
            prefix: 变量名前缀
            
        Returns:
            展平后的令牌映射
        """
        result = {}
        
        for key, value in colors.items():
            token_name = f'{prefix}-{self._camel_to_kebab(key)}'
            
            if isinstance(value, dict):
                result.update(self._flatten_colors(value, token_name))
            else:
                result[token_name] = str(value)
        
        return result
    
    def _flatten_typography(
        self, 
        typography: Dict[str, Any]
    ) -> Dict[str, str]:
        """展平排版配置。
        
        Args:
            typography: 排版配置字典
            
        Returns:
            展平后的令牌映射
        """
        result = {}
        
        for category, values in typography.items():
            if isinstance(values, dict):
                for key, value in values.items():
                    token_name = f'font-{self._camel_to_kebab(category)}-{self._camel_to_kebab(key)}'
                    result[token_name] = str(value)
        
        return result
    
    def _flatten_animation(
        self, 
        animation: Dict[str, Any]
    ) -> Dict[str, str]:
        """展平动画配置。
        
        Args:
            animation: 动画配置字典
            
        Returns:
            展平后的令牌映射
        """
        result = {}
        
        if 'duration' in animation:
            for key, value in animation['duration'].items():
                result[f'duration-{key}'] = str(value)
        
        if 'easing' in animation:
            for key, value in animation['easing'].items():
                result[f'easing-{key}'] = str(value)
        
        return result
    
    def _flatten_grid(
        self, 
        grid: Dict[str, Any]
    ) -> Dict[str, str]:
        """展平网格配置。
        
        Args:
            grid: 网格配置字典
            
        Returns:
            展平后的令牌映射
        """
        result = {}
        
        for key, value in grid.items():
            if isinstance(value, dict):
                for sub_key, sub_value in value.items():
                    result[f'grid-{self._camel_to_kebab(key)}-{self._camel_to_kebab(sub_key)}'] = str(sub_value)
            else:
                result[f'grid-{self._camel_to_kebab(key)}'] = str(value)
        
        return result
    
    def _format_css(
        self, 
        tokens: Dict[str, str], 
        scenario_name: str
    ) -> str:
        """格式化为 CSS 内容。
        
        Args:
            tokens: 令牌映射
            scenario_name: 场景名称
            
        Returns:
            CSS 内容字符串
        """
        lines = [
            '/**',
            f' * Design Tokens - {scenario_name}',
            f' * Generated by design-generator',
            f' * Date: {datetime.now().isoformat()}',
            ' * ',
            ' * DO NOT EDIT MANUALLY',
            ' */',
            '',
            ':root {'
        ]
        
        # 按类别分组排序
        sorted_tokens = sorted(tokens.items(), key=lambda x: x[0])
        
        current_prefix = None
        for name, value in sorted_tokens:
            # 添加分组注释
            prefix = name.split('-')[0]
            if prefix != current_prefix:
                if current_prefix is not None:
                    lines.append('')
                lines.append(f'  /* {prefix.upper()} */')
                current_prefix = prefix
            
            lines.append(f'  --{name}: {value};')
        
        lines.append('}')
        
        return '\n'.join(lines)
    
    def _format_json(
        self, 
        tokens: Dict[str, str], 
        scenario_name: str
    ) -> str:
        """格式化为 JSON 内容。
        
        Args:
            tokens: 令牌映射
            scenario_name: 场景名称
            
        Returns:
            JSON 内容字符串
        """
        import json
        
        output = {
            'name': scenario_name,
            'generatedAt': datetime.now().isoformat(),
            'tokens': tokens
        }
        
        return json.dumps(output, indent=2, ensure_ascii=False)
    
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