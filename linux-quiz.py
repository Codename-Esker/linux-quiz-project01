import random

# 문제 예시 준비를 위한 테스트

# 문제와 정답
quiz = [
    ["현재 작업 중인 디렉터리의 위치를 확인하는 명령어는?", "pwd"],
    ["현재 디렉터리에 있는 파일과 폴더 목록을 출력하는 명령어는?", "ls"],
    ["report.txt라는 빈 파일을 생성하는 명령어는?", "touch report.txt"],
    ["project라는 디렉터리를 생성하는 명령어는?", "mkdir project"],
    ["memo.txt 파일의 내용을 화면에 출력하는 명령어는?", "cat memo.txt"]
]

print("====================================")
print("      리눅스 명령어 퀴즈 프로그램")
print("   (종료하려면 q를 입력하세요.)")
print("====================================")

while True:

    score = 0

    # 5문제 중 랜덤으로 3문제 선택
    questions = random.sample(quiz, 3)

    for i in range(3):

        print(f"\n[문제 {i+1}]")
        print(questions[i][0])

        answer = input("답 : ").strip()

        # q 입력 시 종료
        if answer.lower() == "q":
            print("\n프로그램을 종료합니다.")
            exit()

        # 대소문자 구분 없이 비교
        if answer.lower() == questions[i][1].lower():
            print("정답입니다!")
            score += 1
        else:
            print("틀렸습니다.")
            print("정답 :", questions[i][1])

    # 결과 출력
    print("\n==============================")
    print("맞은 개수 :", score, "/3")

    if score == 3:
        grade = "A"
    elif score == 2:
        grade = "B"
    elif score == 1:
        grade = "C"
    else:
        grade = "F"

    print("등급 :", grade)
    print("==============================")

    # 다시하기
    again = input("\n다시 하시겠습니까? (y/n) : ").strip().lower()

    if again == "q":
        print("프로그램을 종료합니다.")
        break

    if again != "y":
        print("게임을 종료합니다.")
        break