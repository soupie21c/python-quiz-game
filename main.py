import unicodedata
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

quizzes = [  
    Quiz("디자인 4원칙이 아닌 것?", ["대비", "반복", "정렬", "채도"], 4),
    Quiz("빨강의 보색은?", ["파랑", "초록", "노랑", "보라"], 2),
    Quiz("웹에서 기본 글자 크기로 많이 쓰는 값은?", ["10px", "12px", "16px", "24px"], 3),
    Quiz("RGB에서 G는 무슨 색?", ["회색", "초록", "금색", "남색"], 2),
    Quiz("여백을 뜻하는 디자인 용어는?", ["패딩", "그리드", "커닝", "레이어"], 1),
]

best_score = 0

while True:
    print("========================")
    print("   🎯 파이썬 퀴즈 게임")
    print("========================")
    print("1. 퀴즈 풀기")
    print("2. 퀴즈 추가")
    print("3. 퀴즈 목록")
    print("4. 점수 확인")
    print("5. 종료")
    try:
        choice = unicodedata.normalize("NFKC", input("원하는 메뉴 번호를 입력하세요 (1~5): ")).strip()
    except (KeyboardInterrupt, EOFError):
        print("\n게임을 종료합니다")
        break
    if choice == "":
        print("번호를 입력하지 않았어요. 1~5 중 하나를 입력해주세요")
    elif choice == "5":
        print("게임을 종료합니다")
        break   
    elif choice == "1":
        correct = 0
        for quiz in quizzes:
            quiz.display_question()
            while True:
                user_input = unicodedata.normalize("NFKC", input("정답 번호를 입력하세요 (1~4): ")).strip()
                if user_input in ["1", "2", "3", "4"]:
                    break
                print("1~4 사이 숫자를 입력해주세요")
            if quiz.check_answer(int(user_input)):
                print("정답입니다! ⭕")
                correct += 1
            else:
                print(f"틀렸어요. 정답은 {quiz.answer}번이에요 ❌")
        print(f"\n🎯 결과: {len(quizzes)}문제 중 {correct}개 정답!")
        if correct > best_score:
            best_score = correct
            print("🏆 최고 점수 갱신!")
    elif choice == "2":
        question = input("문제를 입력하세요: ").strip()
        choices = []
        for i in range(1, 5):
            choice_text = input(f"보기 {i}번: ").strip()
            choices.append(choice_text)
        while True:
            answer = unicodedata.normalize("NFKC", input("정답 번호 (1~4): ")).strip()
            if answer in ["1", "2", "3", "4"]:
                break
            print("1~4 사이 숫자를 입력해주세요")
        quizzes.append(Quiz(question, choices, int(answer)))
        print("퀴즈가 추가되었어요! ✅")
    elif choice == "3":
        if len(quizzes) == 0:
            print("등록된 퀴즈가 없어요")
        else:
            print(f"📋 등록된 퀴즈 ({len(quizzes)}개)")
            for i, quiz in enumerate(quizzes, 1):
                print(f"{i}. {quiz.question}")    
    elif choice == "4":
        if best_score == 0:
            print("아직 기록이 없어요. 1번에서 퀴즈를 풀어보세요!")
        else:
            print(f"🏆 최고 점수: {best_score}개 정답")        
    else:
        print("1~5 사이 번호를 입력해주세요")