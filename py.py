#课堂作业
import random
import os


# ================= 1. 堆栈类设计 =================
class Stack:
    """实现一个带有容量限制的堆栈"""
    def __init__(self, capacity=10):
        self.items = []
        self.capacity = capacity

    def push(self, item):
        """压入元素，栈满返回False"""
        if self.is_full():
            return False
        self.items.append(item)
        return True

    def pop(self):
        """弹出栈顶元素，栈空返回None"""
        if self.is_empty():
            return None
        return self.items.pop()

    def peek(self):
        """查看栈顶元素"""
        if self.is_empty():
            return None
        return self.items[-1]

    def swap(self):
        """交换栈顶两个元素，若元素不足返回False"""
        if len(self.items) < 2:
            return False
        self.items[-1], self.items[-2] = self.items[-2], self.items[-1]
        return True

    def is_empty(self):
        if len(self.items) == 0:
            return True

    def is_full(self):
        if len(self.items) >= self.capacity :
            return True

    def __str__(self):
        """自定义打印格式"""
        return str(self.items)


# ================= 2. 游戏类设计 =================
class StackGame:
    """堆栈小游戏主逻辑"""
    HIGHSCORE_FILE = "highscore.txt"

    def __init__(self):
        self.stack = Stack()
        self.score = 0
        self.history = []  # 记录操作历史，用于undo
        self.double_score = False  # 双倍得分标记
        self.total_rounds = 10

    def run(self):
        """启动游戏主循环"""
        valid_rounds = 0
        while valid_rounds < self.total_rounds:
            print(f"\n第 {valid_rounds + 1}/{self.total_rounds} 轮 | 当前得分: {self.score}")
            print(f"当前堆栈: {self.stack}")
            cmd = input("请输入命令: ").strip()

            is_valid_command = self._process_command(cmd)

            is_valid = self._process_command(cmd)
            if is_valid_command:
                valid_rounds += 1
            else:
                print("无效操作，不消耗回合，重新输入")

        self._end_game()

    def _process_command(self, cmd):
        """解析并处理用户命令"""
        parts = cmd.lower().split()
        if not parts:
            return False

        action = parts[0]
        points = 2 if self.double_score else 1  # 计算本轮得分倍数

        # 重置双倍得分状态（仅触发一次）
        if self.double_score:
            self.double_score = False

        if action == "push":
            if len(parts) < 2:
                print("格式错误：push 后面需要跟一个元素，如 'push Apple'")
                return
            item = " ".join(parts[1:])  # 支持带空格的元素名
            if self.stack.push(item):
                self.score += points
                self.history.append(("push", item))
                print(f"压栈成功 '{item}' (+{points}分)")
            else:
                self.score -= 1
                print(f"压栈失败：堆栈已满！(-1分)")
            return  True

        elif action == "pop":
            item = self.stack.pop()
            if item is not None:
                self.score += points
                self.history.append(("pop", item))
                print(f"弹栈成功 '{item}' (+{points}分)")
            else:
                self.score -= 1
                print(f"弹栈失败：堆栈为空！(-1分)")
            return True

        elif action == "peek":
            item = self.stack.peek()
            if item is not None:
                print(f"栈顶元素是: '{item}'")
            else:
                print("堆栈为空，没有栈顶元素")

        elif action == "swap":
            if self.stack.swap():
                self.score += points
                self.history.append(("swap", None))
                print(f"交换成功 (+{points}分)")
            else:
                self.score -= 1
                print(f"交换失败：堆栈元素少于2个 (-1分)")
            return True

        elif action == "undo":
            if self.history:
                last_op, last_item = self.history.pop()
                if last_op == "push":
                    self.stack.pop()
                elif last_op == "pop":
                    self.stack.push(last_item)
                elif last_op == "swap":
                    self.stack.swap()
                print(f"撤销了上一次操作: {last_op} {last_item or ''}")
            else:
                print("没有可以撤销的历史记录")


        # 触发随机事件 (10% 概率)
        self._trigger_random_event()

    def _trigger_random_event(self):
        """10% 概率触发幸运事件"""
        if random.random() < 0.1:
            event = random.choice(["double_score", "expand_capacity"])
            if event == "double_score":
                self.double_score = True
                print("[幸运事件] 触发双倍得分！下一次操作得分 x2！")
            elif event == "expand_capacity":
                self.stack.capacity += 3
                print(f"[幸运事件] 容量扩容！堆栈上限增加至 {self.stack.capacity}")

    def _end_game(self):
        """游戏结束，结算并保存最高分"""
        print("\n" + "=" * 40)
        print(f"游戏结束！你的最终得分是: {self.score}")

        # 读取并更新最高分
        high_score = self._load_highscore()
        if self.score > high_score:
            print(f"恭喜！你打破了历史最高分记录 ({high_score} -> {self.score})！")
            self._save_highscore(self.score)
        else:
            print(f"历史最高分是: {high_score}，继续努力哦！")
        print("=" * 40)

    def _load_highscore(self):
        """从文件读取最高分"""
        if os.path.exists(self.HIGHSCORE_FILE):
            try:
                with open(self.HIGHSCORE_FILE, "r") as f:
                    return int(f.read().strip())
            except ValueError:
                return 0
        return 0

    def _save_highscore(self, score):
        """将最高分写入文件"""
        with open(self.HIGHSCORE_FILE, "w") as f:
            f.write(str(score))


# ================= 3. 程序入口 =================
if __name__ == "__main__":
    game = StackGame()
    game.run()
