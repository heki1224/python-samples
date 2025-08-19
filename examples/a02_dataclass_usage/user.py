from dataclasses import dataclass, asdict
from typing import Dict, Any

@dataclass(frozen=True)
class User:
    """ユーザー情報を表すデータクラス"""
    name: str
    age: int
    email: str

    def to_dict(self) -> Dict[str, Any]:
        """インスタンスを辞書に変換する"""
        return asdict(self)

if __name__ == '__main__':
    user = User(name="Jiro", age=25, email="jiro@example.com")
    print(user)
    print(f"Is frozen: {user.__dataclass_params__.frozen}")
    print(user.to_dict())