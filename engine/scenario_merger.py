"""
场景合并器
职责：合并 L1 + L2 + L3 配置

Google 代码规范：
- 使用类型注解
- 文档字符串遵循 Google 风格
"""

from typing import Dict, Any, List, Optional
from dataclasses import dataclass, field
import copy


@dataclass
class MergedConfig:
    """合并后的配置。
    
    Attributes:
        foundation: L1 基础层配置
        components: L2 组件层配置（组件名 -> 配置）
        scenario: L3 场景层配置
        final: 最终合并后的配置
        scenario_name: 场景名称
    """
    foundation: Dict[str, Any]
    components: Dict[str, Dict[str, Any]]
    scenario: Dict[str, Any]
    final: Dict[str, Any]
    scenario_name: str = ""


class ScenarioMerger:
    """场景合并器。
    
    负责合并三层配置：L1 基础审美层 + L2 组件行为层 + L3 场景特征层。
    
    合并规则：
    1. L1 提供基础默认值
    2. L3 的 overrides 覆盖 L1 的值
    3. L3 的 componentOverrides 覆盖 L2 的值
    
    Example:
        merger = ScenarioMerger()
        merged = merger.merge(foundation_config, components_config, scenario_config)
        print(merged.final)
    """
    
    def merge(
        self,
        foundation: Dict[str, Any],
        components: Dict[str, Dict[str, Any]],
        scenario: Dict[str, Any]
    ) -> MergedConfig:
        """合并三层配置。
        
        Args:
            foundation: L1 基础层配置
            components: L2 组件层配置
            scenario: L3 场景层配置
            
        Returns:
            合并后的配置对象
        """
        # 深拷贝避免修改原始数据
        foundation_copy = copy.deepcopy(foundation)
        components_copy = copy.deepcopy(components)
        scenario_copy = copy.deepcopy(scenario)
        
        # 1. 从基础层开始
        final = foundation_copy
        
        # 2. 应用场景覆盖 (L3 覆盖 L1)
        if 'overrides' in scenario_copy:
            final = self._deep_merge(final, scenario_copy['overrides'])
        
        # 3. 处理组件覆盖
        if 'componentOverrides' in scenario_copy:
            for comp_name, comp_overrides in scenario_copy['componentOverrides'].items():
                if comp_name in components_copy:
                    components_copy[comp_name] = self._deep_merge(
                        components_copy[comp_name],
                        comp_overrides
                    )
        
        # 获取场景名称
        scenario_name = scenario_copy.get('name', scenario_copy.get('scenario', 'unknown'))
        
        return MergedConfig(
            foundation=foundation,
            components=components_copy,
            scenario=scenario_copy,
            final=final,
            scenario_name=scenario_name
        )
    
    def merge_with_effects(
        self,
        merged_config: MergedConfig
    ) -> Dict[str, Any]:
        """合并效果配置。
        
        Args:
            merged_config: 已合并的配置
            
        Returns:
            包含效果配置的最终配置
        """
        final = copy.deepcopy(merged_config.final)
        
        # 合并场景效果
        if 'effects' in merged_config.scenario:
            final['effects'] = merged_config.scenario['effects']
        
        # 合并场景动画
        if 'animations' in merged_config.scenario:
            final['animations'] = merged_config.scenario['animations']
        
        return final
    
    def _deep_merge(
        self,
        base: Dict[str, Any],
        override: Dict[str, Any]
    ) -> Dict[str, Any]:
        """深度合并两个字典。
        
        Args:
            base: 基础字典
            override: 覆盖字典
            
        Returns:
            合并后的字典
        """
        result = copy.deepcopy(base)
        
        for key, value in override.items():
            if (key in result and
                isinstance(result[key], dict) and
                isinstance(value, dict)):
                result[key] = self._deep_merge(result[key], value)
            else:
                result[key] = copy.deepcopy(value)
        
        return result
    
    def get_component_config(
        self,
        merged_config: MergedConfig,
        component_name: str
    ) -> Optional[Dict[str, Any]]:
        """获取指定组件的合并后配置。
        
        Args:
            merged_config: 已合并的配置
            component_name: 组件名称
            
        Returns:
            组件配置，如果不存在返回 None
        """
        return merged_config.components.get(component_name)
    
    def list_available_components(
        self,
        merged_config: MergedConfig
    ) -> List[str]:
        """列出所有可用的组件。
        
        Args:
            merged_config: 已合并的配置
            
        Returns:
            组件名称列表
        """
        return list(merged_config.components.keys())
    
    def validate_merge(
        self,
        merged_config: MergedConfig
    ) -> List[str]:
        """验证合并结果。
        
        Args:
            merged_config: 已合并的配置
            
        Returns:
            验证错误列表，空列表表示验证通过
        """
        errors = []
        
        # 检查必需的基础令牌
        required_tokens = ['radius', 'shadow', 'spacing', 'typography']
        for token in required_tokens:
            if token not in merged_config.final:
                errors.append(f"缺少必需的基础令牌: {token}")
        
        # 检查颜色配置
        if 'colors' not in merged_config.final:
            errors.append("缺少颜色配置")
        else:
            colors = merged_config.final['colors']
            if 'primary' not in colors:
                errors.append("缺少主色调配置")
        
        return errors