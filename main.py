import json  # ← 새로
import unicodedata

STATE_FILE = "state.json"  # ← 새로


class Quiz:
    def __init__(self, question, choices, answer):
        self.question = question
        self.choices = choices
        self.answer = answer

    def display_question(self):
        print(self.question)
        for i, choice in enumerate(self.choices, 1):
            print(f"  {i}. {choice}")

    def check_answer(self, user_answer):
        return user_answer == self.answer


class QuizGame:
    def __init__(self):
        self.quizzes = [
            Quiz("디자인 4원칙이 아닌 것?", ["대비", "반복", "정렬", "채도"], 4),
            Quiz("빨강의 보색은?", ["파랑", "초록", "노랑", "보라"], 2),
            Quiz("웹에서 기본 글자 크기로 많이 쓰는 값은?", ["10px", "12px", "16px", "24px"], 3),
            Quiz("RGB에서 G는 무슨 색?", ["회색", "초록", "금색", "남색"], 2),
            Quiz("여백을 뜻하는 디자인 용어는?", ["패딩", "그리드", "커닝", "레이어"], 1),
        ]
        self.best_score = 0
        self.load_state()  # ← 새로

    def get_input(self, message):
        return unicodedata.normalize("NFKC", input(message)).strip()

    def load_state(self):  # ← 새로 (불러오기)
        try:
            with open(STATE_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            loaded = []
            for item in data["quizzes"]:
                loaded.append(Quiz(item["question"], item["choices"], item["answer"]))
            self.quizzes = loaded
            self.best_score = data["best_score"]
            print("💾 저장된 데이터를 불러왔어요")
        except FileNotFoundError:
            pass
        except (json.JSONDecodeError, KeyError, TypeError):
            print("⚠️ 저장 파일이 손상되어 기본 퀴즈로 시작해요")

    def save_state(self):  # ← 새로 (저장하기)
        data = {"quizzes": [], "best_score": self.best_score}
        for quiz in self.quizzes:
            data["quizzes"].append({
                "question": quiz.question,
                "choices": quiz.choices,
                "answer": quiz.answer,
            })
        with open(STATE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def show_menu(self):
        print("========================")
        print("   🎯 파이썬 퀴즈 게임")
        print("========================")
        print("1. 퀴즈 풀기")
        print("2. 퀴즈 추가")
        print("3. 퀴즈 목록")
        print("4. 점수 확인")
        print("5. 종료")

    def play_quiz(self):
        correct = 0
        for quiz in self.quizzes:
            quiz.display_question()
            while True:
                user_input = self.get_input("정답 번호를 입력하세요 (1~4): ")
                if user_input in ["1", "2", "3", "4"]:
                    break
                print("1~4 사이 숫자를 입력해주세요")
            if quiz.check_answer(int(user_input)):
                print("정답입니다! ⭕")
                correct += 1
            else:
                print(f"틀렸어요. 정답은 {quiz.answer}번이에요 ❌")
        print(f"\n🎯 결과: {len(self.quizzes)}문제 중 {correct}개 정답!")
        if correct > self.best_score:
            self.best_score = correct
            print("🏆 최고 점수 갱신!")
            self.save_state()  # ← 새로

    def add_quiz(self):
        while True:
            question = self.get_input("문제를 입력하세요: ")
            if question != "":
                break
            print("문제를 입력해주세요")
        choices = []
        for i in range(1, 5):
            while True:
                choice_text = self.get_input(f"보기 {i}번: ")
                if choice_text != "":
                    break
                print("보기를 입력해주세요")
            choices.append(choice_text)
        while True:
            answer = self.get_input("정답 번호 (1~4): ")
            if answer in ["1", "2", "3", "4"]:
                break
            print("1~4 사이 숫자를 입력해주세요")
        self.quizzes.append(Quiz(question, choices, int(answer)))
        print("퀴즈가 추가되었어요! ✅")
        self.save_state()  # ← 새로

    def show_list(self):
        if len(self.quizzes) == 0:
            print("등록된 퀴즈가 없어요")
        else:
            print(f"📋 등록된 퀴즈 ({len(self.quizzes)}개)")
            for i, quiz in enumerate(self.quizzes, 1):
                print(f"{i}. {quiz.question}")

    def show_score(self):
        if self.best_score == 0:
            print("아직 기록이 없어요. 1번에서 퀴즈를 풀어보세요!")
        else:
            print(f"🏆 최고 점수: {self.best_score}개 정답")

    def run(self):
        while True:
            self.show_menu()
            choice = self.get_input("원하는 메뉴 번호를 입력하세요 (1~5): ")
            if choice == "":
                print("번호를 입력하지 않았어요. 1~5 중 하나를 입력해주세요")
            elif choice == "1":
                self.play_quiz()
            elif choice == "2":
                self.add_quiz()
            elif choice == "3":
                self.show_list()
            elif choice == "4":
                self.show_score()
            elif choice == "5":
                print("게임을 종료합니다")
                break
            else:
                print("1~5 사이 번호를 입력해주세요")


game = QuizGame()
try:
    game.run()
except (KeyboardInterrupt, EOFError):
    print("\n게임을 종료합니다")