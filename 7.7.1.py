#学生成绩管理系统
class Manage:
    def __init__(self):
        # 使用字典存储学生信息，键为学号，值为包含姓名和各科成绩的字典
        self.students = {}

    def add_student(self):
        """成绩录入功能"""
        stu_id = input("请输入学号: ")
        if stu_id in self.students:
            print("该学号已存在，请重新输入！")
            return

        name = input("请输入姓名: ")
        try:
            score = float(input("请输入成绩: "))
            self.students[stu_id] = {"name": name, "score": score}
            print(f"学生 {name} 的成绩录入成功！")
        except ValueError:
            print("成绩必须是数字，录入失败！")

    def query_student(self):
        """查询功能"""
        stu_id = input("请输入要查询的学号: ")
        if stu_id in self.students:
            info = self.students[stu_id]
            print(f"学号: {stu_id} | 姓名: {info['name']} | 成绩: {info['score']}")
        else:
            print("未找到该学号对应的学生信息。")

    def statistics(self):
        """统计功能（平均分、最高分、最低分）"""
        if not self.students:
            print("当前没有学生数据，无法统计！")
            return

        scores = [stu["score"] for stu in self.students.values()]
        avg_score = sum(scores) / len(scores)
        max_score = max(scores)
        min_score = min(scores)

        print(f"统计结果 -> 平均分: {avg_score:.2f} | 最高分: {max_score} | 最低分: {min_score}")

    def show_menu(self):
        """菜单式操作界面"""
        while True:
            print("\n===== 学生成绩管理系统 =====")
            print("1. 录入成绩")
            print("2. 查询学生")
            print("3. 成绩统计")
            print("4. 退出系统")
            choice = input("请选择操作 (1-4): ").strip()

            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.query_student()
            elif choice == "3":
                self.statistics()
            elif choice == "4":
                print("感谢使用，再见")
                break
            else:
                print("️无效输入，请重新选择")


# 运行学生管理系统
if __name__ == "__main__":
    manager = Manage()
    manager.show_menu()