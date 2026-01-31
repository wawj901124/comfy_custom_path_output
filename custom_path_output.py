# 仅使用Python内置库，无额外依赖，ComfyUI原生支持
import os

# 全中文节点类 - 彻底修复参数名语法错误
class 自定义路径输出器:
    # 节点显示名称（ComfyUI搜索精准匹配）
    DISPLAY_NAME = "自定义路径输出器（动态种子拼接）"
    # 节点分类（左侧菜单：路径工具）
    CATEGORY = "路径工具"

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                # 基础路径：已默认填写你的实际固定路径，无需修改
                "基础路径": (
                    "STRING",
                    {
                        "default": "C:\\zdy\\ruanjian\\ComfyUI-aki-v3\\ComfyUI\\output\\sequence_frames\\16宫格\\男\\石昊\\种子",
                        "placeholder": "填写固定前缀路径，如C:/xxx/石昊/种子",
                        "multiline": False
                    }
                ),
            },
            "optional": {
                # 关键修复：参数名去掉英文括号，改为合法的“动态后缀值_种子或序号”
                "动态后缀值_种子或序号": (
                    "INT",
                    {
                        "default": 1,
                        "min": 0,
                        "max": 999999,
                        "step": 1,
                        "placeholder": "连接种子值或序号整数节点"
                    }
                ),
                "自动创建目录": ("BOOLEAN", {"default": True}),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("完整路径字符串",)
    FUNCTION = "生成动态拼接路径"
    CACHEABLE = False  # 禁止缓存，确保路径实时更新

    # 关键修复：函数参数名同步改为“动态后缀值_种子或序号”，与INPUT_TYPES一致
    def 生成动态拼接路径(self, 基础路径, 动态后缀值_种子或序号=1, 自动创建目录=True):
        # 拼接基础路径+动态种子值（如“种子”+1 → “种子1”）
        完整路径 = f"{基础路径}{动态后缀值_种子或序号}"
        
        # 自动创建目录（避免路径不存在导致保存失败）
        if 自动创建目录 and 完整路径.strip():
            os.makedirs(完整路径, exist_ok=True)
            print(f"【路径输出器】已创建目录：{完整路径}")
        
        return (完整路径,)

# ComfyUI固定节点映射（不可修改）
NODE_CLASS_MAPPINGS = {
    "自定义路径输出器": 自定义路径输出器
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "自定义路径输出器": "自定义路径输出器（动态种子拼接）"
}