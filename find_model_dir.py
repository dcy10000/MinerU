#!/usr/bin/env python3
"""
查找 MinerU 大模型下载后的目录位置
"""
import os
import json
from pathlib import Path

def get_huggingface_cache_dir():
    """获取 HuggingFace 默认缓存目录"""
    # HuggingFace Hub 默认缓存目录
    hf_home = os.getenv('HF_HOME')
    if hf_home:
        return os.path.join(hf_home, 'hub')
    
    # 默认位置
    cache_home = os.getenv('XDG_CACHE_HOME', os.path.expanduser('~/.cache'))
    return os.path.join(cache_home, 'huggingface', 'hub')

def get_modelscope_cache_dir():
    """获取 ModelScope 默认缓存目录"""
    # ModelScope 默认缓存目录
    ms_home = os.getenv('MODELSCOPE_CACHE')
    if ms_home:
        return ms_home
    
    # 默认位置
    cache_home = os.getenv('XDG_CACHE_HOME', os.path.expanduser('~/.cache'))
    return os.path.join(cache_home, 'modelscope', 'hub')

def get_config_file():
    """获取配置文件路径"""
    config_file_name = os.getenv('MINERU_TOOLS_CONFIG_JSON', 'mineru.json')
    if os.path.isabs(config_file_name):
        return config_file_name
    else:
        home_dir = os.path.expanduser('~')
        return os.path.join(home_dir, config_file_name)

def find_model_directories():
    """查找模型目录"""
    print("=" * 60)
    print("MinerU 大模型下载目录查找工具")
    print("=" * 60)
    print()
    
    # 1. 检查配置文件
    config_file = get_config_file()
    print(f"1. 配置文件位置: {config_file}")
    
    if os.path.exists(config_file):
        print("   ✓ 配置文件存在")
        try:
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
            
            models_dir = config.get('models-dir', {})
            if models_dir:
                print("\n   配置文件中指定的模型目录:")
                if isinstance(models_dir, dict):
                    for model_type, path in models_dir.items():
                        if path:
                            exists = "✓ 存在" if os.path.exists(path) else "✗ 不存在"
                            print(f"   - {model_type}: {path} {exists}")
                        else:
                            print(f"   - {model_type}: (未配置)")
                else:
                    print(f"   {models_dir}")
            else:
                print("   ⚠ 配置文件中未找到 'models-dir' 配置")
        except Exception as e:
            print(f"   ✗ 读取配置文件失败: {e}")
    else:
        print("   ⚠ 配置文件不存在")
        print("   (下载模型后会自动创建此配置文件)")
    
    print()
    
    # 2. 检查 HuggingFace 缓存目录
    hf_cache = get_huggingface_cache_dir()
    print(f"2. HuggingFace 默认缓存目录:")
    print(f"   {hf_cache}")
    
    if os.path.exists(hf_cache):
        print("   ✓ 目录存在")
        # 查找 MinerU 相关模型
        pipeline_repo = "opendatalab--pdf-extract-kit-1.0"
        vlm_repo = "opendatalab--mineru2.5-2509-1.2b"
        
        pipeline_path = os.path.join(hf_cache, f"models--{pipeline_repo}")
        vlm_path = os.path.join(hf_cache, f"models--{vlm_repo}")
        
        if os.path.exists(pipeline_path):
            print(f"   ✓ Pipeline 模型目录存在: {pipeline_path}")
            # 查找 snapshots 目录
            snapshots_dir = os.path.join(pipeline_path, "snapshots")
            if os.path.exists(snapshots_dir):
                snapshots = [d for d in os.listdir(snapshots_dir) if os.path.isdir(os.path.join(snapshots_dir, d))]
                if snapshots:
                    latest = os.path.join(snapshots_dir, snapshots[0])
                    print(f"     实际模型路径: {latest}")
        
        if os.path.exists(vlm_path):
            print(f"   ✓ VLM 模型目录存在: {vlm_path}")
            snapshots_dir = os.path.join(vlm_path, "snapshots")
            if os.path.exists(snapshots_dir):
                snapshots = [d for d in os.listdir(snapshots_dir) if os.path.isdir(os.path.join(snapshots_dir, d))]
                if snapshots:
                    latest = os.path.join(snapshots_dir, snapshots[0])
                    print(f"     实际模型路径: {latest}")
    else:
        print("   ⚠ 目录不存在")
    
    print()
    
    # 3. 检查 ModelScope 缓存目录
    ms_cache = get_modelscope_cache_dir()
    print(f"3. ModelScope 默认缓存目录:")
    print(f"   {ms_cache}")
    
    if os.path.exists(ms_cache):
        print("   ✓ 目录存在")
        # 查找 MinerU 相关模型
        pipeline_repo = "OpenDataLab--pdf-extract-kit-1.0"
        vlm_repo = "OpenDataLab--mineru2.5-2509-1.2b"
        
        pipeline_path = os.path.join(ms_cache, pipeline_repo)
        vlm_path = os.path.join(ms_cache, vlm_repo)
        
        if os.path.exists(pipeline_path):
            print(f"   ✓ Pipeline 模型目录存在: {pipeline_path}")
            # ModelScope 可能直接存储，也可能有版本目录
            versions = [d for d in os.listdir(pipeline_path) if os.path.isdir(os.path.join(pipeline_path, d))] if os.path.exists(pipeline_path) else []
            if versions:
                latest = os.path.join(pipeline_path, versions[0])
                print(f"     实际模型路径: {latest}")
            else:
                print(f"     实际模型路径: {pipeline_path}")
        
        if os.path.exists(vlm_path):
            print(f"   ✓ VLM 模型目录存在: {vlm_path}")
            versions = [d for d in os.listdir(vlm_path) if os.path.isdir(os.path.join(vlm_path, d))] if os.path.exists(vlm_path) else []
            if versions:
                latest = os.path.join(vlm_path, versions[0])
                print(f"     实际模型路径: {latest}")
            else:
                print(f"     实际模型路径: {vlm_path}")
    else:
        print("   ⚠ 目录不存在")
    
    print()
    print("=" * 60)
    print("总结:")
    print("=" * 60)
    print("1. 如果使用 mineru-models-download 下载，路径会自动写入配置文件")
    print(f"   配置文件位置: {config_file}")
    print()
    print("2. 默认下载位置:")
    print(f"   - HuggingFace: {hf_cache}")
    print(f"   - ModelScope:  {ms_cache}")
    print()
    print("3. 可以通过环境变量自定义缓存目录:")
    print("   - HuggingFace: export HF_HOME=/your/path")
    print("   - ModelScope:  export MODELSCOPE_CACHE=/your/path")
    print()
    print("4. 使用本地模型时，需要在配置文件中设置 models-dir，然后:")
    print("   export MINERU_MODEL_SOURCE=local")

if __name__ == '__main__':
    find_model_directories()
