# 전화번호부(Phonebook)를(을) while 문을 사용후 구현하세요

# 구현내용
# 조건1 : 전화번호부 확인
# 조건2 : 전화번호부 멤버 추가
# 조건3 : 전화번호부 멤버 삭제
# 조건4 : 프로그램 종료

# 추가 예정
# 조건5 : 전화번호 전체 데이터는 아래와 같이 json 형식으로 가정
# 조건6 : (가능한경우) 파일 쓰기, 읽기 기능 추가
import json
from pprint import pprint
# 기본 제공 데이터
phonebook = {
                0: {'Name': 'Kim', 'Phone': '45648733'},
                1: {'Name': 'Lee', 'Phone': '89376333'},
                2: {'Name': 'Park', 'Phone': '36457818'},
                3: {'Name': 'Jeong', 'Phone': '76891234'},
                4: {'Name': 'Choi', 'Phone': '67451237'}
            }

def Check(pb):
    for i, j in phonebook.items():
        for user, phone in j.items():
            print(f'{user}: {phone}')

    print("=" * 20)
    print("Check complete")


def add(pb):
    """ Add a new member to the phone book."""

    print("\nEnter the information of the member")
    
    name = input('Name: ')
    phone = input('Phone: ')
    pcheck = False

    f = open('../Miniproject/phonebook.json','r')
    d = json.load(f)
    f.close()

    for pid in pb:
        if phone == pb[pid].get('Phone'):
            pcheck = True

    if pcheck is True:
        print('Already in the phone book')
    else:
        with open('../Miniproject/phonebook.json','w') as f:
            pb[len(pb)] = {'Name': name, 'Phone': phone}
            json_obj = json.dumps(pb, indent= 4)
            f.write(json_obj)
            
            print("=" * 20)
            print('Add Complete')

    return pb


def delete(pb):
    print("Enter the person you want to erase")
    X = input()

    f = open('../Miniproject/phonebook.json','r')
    d = json.load(f)
    f.close()

    for d in pb:
        if pb[d].get("Name") == X:
            with open('../Miniproject/phonebook.json','w') as f:
                del pb[d]
                json_obj = json.dumps(d, indent= 4)
                f.write(json_obj)

                print("=" * 20)
                print("Delete Complete")
                return pb
    print("The member is not in the phone book")


def main():
    with open("phonebook.json",'w') as f:
        json.dump(phonebook, f, indent = 2)
    
    while True:
        print("=" * 20)
        print("1. Check phonebook")
        print("2. Add members")
        print("3. Delete members")
        print("4. exit program")

        menu = int(input())

        if menu == 1:
           Check(phonebook)
        elif menu == 2:
            add(phonebook)
        elif menu == 3:
            delete(phonebook)
        elif menu == 4:
            print("=" * 20)
            print("Exit program")
            print("=" * 20)
            break

main()