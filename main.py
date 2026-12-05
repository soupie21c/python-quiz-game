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
        choice = input("원하는 메뉴 번호를 입력하세요 (1~5): ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\n게임을 종료합니다")
        break
    if choice == "":
        print("번호를 입력하지 않았어요. 1~5 중 하나를 입력해주세요")
    elif choice == "5":
        print("게임을 종료합니다")
        break
    elif choice == "1":
        print("퀴즈 풀기는 준비 중입니다")
    elif choice == "2":
        print("퀴즈 추가 중입니다")
    elif choice == "3":
        print("퀴즈 목록 중입니다")
    elif choice == "4":
        print("점수 확인 중입니다")
    else:
        print("1~5 사이 번호를 입력해주세요")
       
