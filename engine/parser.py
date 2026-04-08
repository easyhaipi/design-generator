"""
配置解析器
职责：解析 JSON 配置文件，支持继承和覆盖

Google 代码规范：
- 使用类型注解
- 文档字符串遵循 Google 风格
- 变量命名使用 snake_case
"""

import json
from pathlib import Path
from typing import Dict, Any, Optional, List
from dataclasses import dataclass, field


@dataclass
class ParsedConfig:
    """解析后的配置对象。
    
    Attributes:
        layer: 配置层级 (L1/L2/L3)
        name: 配置名称
         配置数据字典
        extends: 继承的父配置路径
        file_path: 原始文件路径
    """
    layer: str
    name: str
    data: Dict[str, Any]
    extends: Optional[str] = None
    file_path: Optional[str] = None


class ConfigParser:
    """配置解析器类。
    
    负责解析 JSON 配置文件，支持配置继承和深度合并。
    
    Example:
        parser = ConfigParser(Path("configs"))
        config = parser.parse("scenarios/tech-future/cyberpunk.json")
    """
    
    def __init__(self, config_dir: Path):
        """初始化解析器。
        
        Args:
            config_dir: 配置文件根目录
        """
        self.config_dir = Path(config_dir)
        self._cache: Dict[str, ParsedConfig] = {}
    
    def parse(self, config_path: str) -> ParsedConfig:
        """解析配置文件，支持继承链。
        
        Args:
            config_path: 相对于 config_dir 的配置文件路径
            
        Returns:
            解析后的配置对象
            
        Raises:
            FileNotFoundError: 配置文件不存在
            json.JSONDecodeError: JSON 格式错误
        """
        # 检查缓存
        if config_path in self._cache:
            return self._cache[config_path]
        
        # 读取 JSON 文件
        full_path = self.config_dir / config_path
        if not full_path.exists():
            raise FileNotFoundError(f"配置文件不存在: {full_path}")
        
        with open(full_path, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
        
        # 处理继承
        if 'extends' in raw_data and raw_data['extends']:
            parent_path = raw_data['extends']
            parent = self.parse(parent_path)
            merged_data = self._deep_merge(parent.data, raw_data)
        else:
            merged_data = raw_data
        
        # 创建配置对象
        config = ParsedConfig(
            layer=raw_data.get('layer', 'unknown'),
            name=raw_data.get('name', config_path),
            data=merged_data,
            extends=raw_data.get('extends'),
            file_path=str(full_path)
        )
        
        # 缓存结果
        self._cache[config_path] = config
        return config
    
    def parse_layer(
        self, 
        layer: str, 
        name: str
    ) -> ParsedConfig:
        """按层级和名称解析配置。
        
        Args:
            layer: 配置层级 (foundations/components/scenarios)
            name: 配置名称
            
        Returns:
            解析后的配置对象
        """
        # 确定配置路径
        layer_map = {
            'L1': 'foundations',
            'L2': 'components', 
            'L3': 'scenarios'
        }
        
        dir_name = layer_map.get(layer, layer)
        
        # 尝试不同的路径格式
        possible_paths = [
            f"{dir_name}/{name}.json",
            f"{dir_name}/{name}",
        ]
        
        for path in possible_paths:
            try:
                return self.parse(path)
            except FileNotFoundError:
                continue
        
        raise FileNotFoundError(f"找不到配置: layer={layer}, name={name}")
    
    def parse_all_scenarios(self) -> Dict[str, ParsedConfig]:
        """解析所有场景配置。
        
        Returns:
            场景名称到配置对象的映射
        """
        scenarios = {}
        scenarios_dir = self.config_dir / "scenarios"
        
        if not scenarios_dir.exists():
            return scenarios
        
        for category_dir in scenarios_dir.iterdir():
            if category_dir.is_dir():
                for config_file in category_dir.glob("*.json"):
                    try:
                        config = self.parse(f"scenarios/{category_dir.name}/{config_file.name}")
                        scenario_name = config_file.stem
                        scenarios[scenario_name] = config
                    except Exception as e:
                        print(f"警告: 解析场景配置失败 {config_file}: {e}")
        
        return scenarios
    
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
        result = base.copy()
        
        for key, value in override.items():
            if (key in result and 
                isinstance(result[key], dict) and 
                isinstance(value, dict)):
                result[key] = self._deep_merge(result[key], value)
            else:
                result[key] = value
        
        return result
    
    def clear_cache(self) -> None:
        """清除配置缓存。"""
        self._cache.clear()
    
    def get_cached_configs(self) -> Dict[str, ParsedConfig]:
        """获取所有缓存的配置。
        
        Returns:
            配置路径到配置对象的映射
        """
        return self._cache.copy()