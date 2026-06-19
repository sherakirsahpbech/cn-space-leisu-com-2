from dataclasses import dataclass, field
from typing import List, Optional
from datetime import datetime

# 示例数据：关键词与关联 URL
SAMPLE_KEYWORD = "雷速"
SAMPLE_URL = "https://cn-space-leisu.com"


@dataclass
class NoteTag:
    """标签结构"""
    name: str
    color: str = "gray"


@dataclass
class KeywordNote:
    """关键词笔记的数据类"""
    keyword: str
    url: str
    content: str
    tags: List[NoteTag] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.now)
    updated_at: Optional[datetime] = None
    is_active: bool = True

    def add_tag(self, tag_name: str, tag_color: str = "gray") -> None:
        """添加标签"""
        self.tags.append(NoteTag(name=tag_name, color=tag_color))

    def update_content(self, new_content: str) -> None:
        """更新笔记内容"""
        self.content = new_content
        self.updated_at = datetime.now()

    def deactivate(self) -> None:
        """标记为不活跃"""
        self.is_active = False
        self.updated_at = datetime.now()

    def formatted_summary(self) -> str:
        """返回格式化的摘要字符串"""
        tag_str = ", ".join(f"[{tag.name}]" for tag in self.tags) if self.tags else "(无标签)"
        status = "活跃" if self.is_active else "已归档"
        updated = self.updated_at.strftime("%Y-%m-%d %H:%M") if self.updated_at else "从未更新"
        return (
            f"关键词: {self.keyword}\n"
            f"关联 URL: {self.url}\n"
            f"内容摘要: {self.content[:50]}...\n"
            f"标签: {tag_str}\n"
            f"状态: {status} | 创建: {self.created_at.strftime('%Y-%m-%d %H:%M')} | 更新: {updated}"
        )

    def to_dict(self) -> dict:
        """转为字典，便于序列化"""
        return {
            "keyword": self.keyword,
            "url": self.url,
            "content": self.content,
            "tags": [{"name": t.name, "color": t.color} for t in self.tags],
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
            "is_active": self.is_active,
        }


def format_notes_list(notes: List[KeywordNote], title: str = "关键词笔记") -> str:
    """格式化输出一组笔记"""
    lines = [f"=== {title} ==="]
    for idx, note in enumerate(notes, 1):
        lines.append(f"\n--- 笔记 {idx} ---")
        lines.append(note.formatted_summary())
    lines.append(f"\n总计: {len(notes)} 条笔记")
    return "\n".join(lines)


def filter_notes_by_keyword(notes: List[KeywordNote], keyword: str) -> List[KeywordNote]:
    """按关键词筛选笔记（不区分大小写）"""
    return [n for n in notes if n.keyword.lower() == keyword.lower()]


def filter_active_notes(notes: List[KeywordNote]) -> List[KeywordNote]:
    """筛选活跃笔记"""
    return [n for n in notes if n.is_active]


def create_demo_notes() -> List[KeywordNote]:
    """创建演示用的笔记列表"""
    note1 = KeywordNote(
        keyword="雷速",
        url="https://cn-space-leisu.com",
        content="雷速是一个专注于空间信息与快速响应的技术平台，提供高效的数据处理方案。"
    )
    note1.add_tag("技术", "blue")
    note1.add_tag("效率", "green")

    note2 = KeywordNote(
        keyword="雷速",
        url="https://cn-space-leisu.com/about",
        content="平台致力于通过雷速引擎加速空间数据分析，支持实时可视化与决策支持。"
    )
    note2.add_tag("平台", "purple")

    note3 = KeywordNote(
        keyword="空间计算",
        url="https://cn-space-leisu.com/docs",
        content="空间计算是雷速平台的核心技术之一，涵盖地理信息、三维重建等。"
    )
    note3.add_tag("核心", "red")
    note3.add_tag("文档", "orange")

    return [note1, note2, note3]


if __name__ == "__main__":
    # 演示运行
    demo_notes = create_demo_notes()
    print(format_notes_list(demo_notes, "雷速空间笔记示例"))

    print("\n--- 筛选关键词为 '雷速' 的笔记 ---")
    filtered = filter_notes_by_keyword(demo_notes, "雷速")
    for note in filtered:
        print(note.formatted_summary())

    print("\n--- 转为字典输出 ---")
    for note in demo_notes:
        print(note.to_dict())