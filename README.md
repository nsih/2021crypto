<!-- ALL-CONTRIBUTORS-BADGE:START - Do not remove or modify this section -->
[![All Contributors](https://img.shields.io/badge/all_contributors-3-orange.svg?style=flat-square)](#contributors-)
<!-- ALL-CONTRIBUTORS-BADGE:END -->

<div align="center">    
 
# Hexa Encrytion v1.1

<!-- [![Paper](http://img.shields.io/badge/paper-arxiv.1001.2234-B31B1B.svg)](https://www.nature.com/articles/nature14539)
[![Conference](http://img.shields.io/badge/NeurIPS-2019-4b44ce.svg)](https://papers.nips.cc/book/advances-in-neural-information-processing-systems-31-2018)
[![Conference](http://img.shields.io/badge/ICLR-2019-4b44ce.svg)](https://papers.nips.cc/book/advances-in-neural-information-processing-systems-31-2018)
[![Conference](http://img.shields.io/badge/AnyConference-year-4b44ce.svg)](https://papers.nips.cc/book/advances-in-neural-information-processing-systems-31-2018)   -->
<!-- 
ARXIV   
[![Paper](http://img.shields.io/badge/arxiv-math.co:1480.1111-B31B1B.svg)](https://www.nature.com/articles/nature14539) -->

<!-- ![CI testing](https://github.com/PyTorchLightning/deep-learning-project-template/workflows/CI%20testing/badge.svg?branch=master&event=push) -->


<!--  
Conference   
-->   
</div>
 
## Description   
스도쿠 퍼즐은 9x9의 크기의 칸을 각 행, 열 그리고 3x3의 박스에 숫자를 1부터 9까지 중복되지 않게 입력하여 완성하는 퍼즐입니다.
이 스도쿠 퍼즐을 16x16 크기로 확장한 헥사 도쿠에서 아이디어를 얻어 암호 알고리즘을 만들었습니다.


## How to run   
Python 표준 라이브러리만 사용하므로 따로 설치할 패키지가 없습니다.   
저장소 최상위 폴더에서 아래 명령으로 실행하세요.

## Encryption
```bash
python3 encryption.py
```

```bash
 ___  ___  _______      ___    ___ ________                                                     
|\  \|\  \|\  ___ \    |\  \  /  /|\   __  \                                                    
\ \  \\\  \ \   __/|   \ \  \/  / | \  \|\  \                                                   
 \ \   __  \ \  \_|/__  \ \    / / \ \   __  \                                                  
  \ \  \ \  \ \  \_|\ \  /     \/   \ \  \ \  \                                                 
   \ \__\ \__\ \_______\/  /\   \    \ \__\ \__\                                                
    \|__|\|__|\|_______/__/ /\ __\    \|__|\|__|                                                
                       |__|/ \|__|                                                              
                                                                                                
                                                                                                
 _______   ________   ________  ________      ___    ___ ________  ___  ________  ________      
|\  ___ \ |\   ___  \|\   ____\|\   __  \    |\  \  /  /|\   __  \|\  \|\   __  \|\   ___  \    
\ \   __/|\ \  \\ \  \ \  \___|\ \  \|\  \   \ \  \/  / | \  \|\  \ \  \ \  \|\  \ \  \\ \  \   
 \ \  \_|/_\ \  \\ \  \ \  \    \ \   _  _\   \ \    / / \ \   ____\ \  \ \  \\\  \ \  \\ \  \  
  \ \  \_|\ \ \  \\ \  \ \  \____\ \  \\  \|   \/  /  /   \ \  \___|\ \  \ \  \\\  \ \  \\ \  \ 
   \ \_______\ \__\\ \__\ \_______\ \__\\ _\ __/  / /      \ \__\    \ \__\ \_______\ \__\\ \__\
    \|_______|\|__| \|__|\|_______|\|__|\|__|\___/ /        \|__|     \|__|\|_______|\|__| \|__|
                                            \|___|/                                             
Hexa Encryption v1.1                                                                                        
----- 평문을 입력하세요. -----
안녕하세요!!!
----- 키를 입력하세요 -----
This is Key!
----- 암호화를 시작합니다. -----
5c8f6b36c00d567e4734858e4a37592d7da0f020293ba32fb14d71cdd933d693
----- 암호문이 완성되었습니다. -----
소요시간 : 0.8464460372924805초
```

## Decryption
```bash
python3 decryption.py
```

```bash
 ___  ___  _______      ___    ___ ________                                                    
|\  \|\  \|\  ___ \    |\  \  /  /|\   __  \                                                   
\ \  \\\  \ \   __/|   \ \  \/  / | \  \|\  \                                                  
 \ \   __  \ \  \_|/__  \ \    / / \ \   __  \                                                 
  \ \  \ \  \ \  \_|\ \  /     \/   \ \  \ \  \                                                
   \ \__\ \__\ \_______\/  /\   \    \ \__\ \__\                                               
    \|__|\|__|\|_______/__/ /\ __\    \|__|\|__|                                               
                       |__|/ \|__|                                                             
                                                                                               
                                                                                               
 ________  _______   ________  ________      ___    ___ ________  ___  ________  ________      
|\   ___ \|\  ___ \ |\   ____\|\   __  \    |\  \  /  /|\   __  \|\  \|\   __  \|\   ___  \    
\ \  \_|\ \ \   __/|\ \  \___|\ \  \|\  \   \ \  \/  / | \  \|\  \ \  \ \  \|\  \ \  \\ \  \   
 \ \  \ \\ \ \  \_|/_\ \  \    \ \   _  _\   \ \    / / \ \   ____\ \  \ \  \\\  \ \  \\ \  \  
  \ \  \_\\ \ \  \_|\ \ \  \____\ \  \\  \|   \/  /  /   \ \  \___|\ \  \ \  \\\  \ \  \\ \  \ 
   \ \_______\ \_______\ \_______\ \__\\ _\ __/  / /      \ \__\    \ \__\ \_______\ \__\\ \__\
    \|_______|\|_______|\|_______|\|__|\|__|\___/ /        \|__|     \|__|\|_______|\|__| \|__|
                                           \|___|/                                             
                                                                                               
                                                                                                                                          
Hexa Decryption v1.1                                                                                        
----- 암호문을 입력하세요. -----
5c8f6b36c00d567e4734858e4a37592d7da0f020293ba32fb14d71cdd933d693
----- 키를 입력하세요 -----
This is Key!
----- 복호화를 시작합니다. -----
안녕하세요!!!
----- 평문이 완성되었습니다. -----
소요시간 : 0.8663084506988525초
```

## 개발 환경
<table>
  <tr>
    <td align="center">스택</a></td>
    <td align="center">운영체제</td>
    <td align="center">사용 언어</td>
  </tr>
  <tr>
    <td align="center">Floodnut</a></td>
    <td align="center"><a>Ubuntu 20.04 LTS<br/>MacOS Big Sur</a></td>
   <td align="center"><a>Python 3.8.10</a></td>
  </tr>
  <tr>
    <td align="center">cobolnet</a></td>
    <td align="center"><a>Windows 10<br/>MacOS Big sur</a></td>
   <td align="center"><a>Python 3.9.</a></td>
  </tr>
  <tr>
  <td align="center">nsih</a></td>
  <td align="center"><a>Windows 10</a></td>
 <td align="center"><a>Python 3.9.</a></td>
</tr>
</table>

## 동작 환경
Python 3.8 이상이 설치된 환경


## 테스트
```bash
python3 -m unittest
```
v1.1로 만든 암호문과 지금 코드의 결과가 같은지, 복호화하면 평문이 돌아오는지 확인합니다.


## 파일 구성
| 파일 | 역할 |
|---|---|
| `encryption.py` / `decryption.py` | 실행 파일 (입력을 받아 암호화·복호화 결과 출력) |
| `cipher.py` | 블록 나누기·패딩, 키 생성, 라운드(비트 전치 + XOR) |
| `hexadoku.py` | 키로 박스를 만들고 헥사도쿠 표를 채움, 라운드마다 표 이동 |
| `tests/` | 테스트 |


## 알고리즘 설명
평문을 32바이트(256비트) 블록으로 나누고, 각 블록을 16×16 비트 격자로 보고 암호화합니다.

1. **키 생성**: 키 문자열의 SHA-256 해시(256비트)를 16×16 비트 격자로 만듭니다.
2. **박스 생성**: 키 격자 각 행의 마지막 4비트로 0~f 순열 16개를 만들어 4×4 박스를 채웁니다. 이미 나온 값은 아직 쓰이지 않은 값으로 바꿉니다.
3. **헥사도쿠 표 생성**: 박스를 16×16 표의 왼쪽 위에 놓고, 나머지 칸을 백트래킹으로 채워 헥사도쿠를 완성합니다.
4. **라운드 (16회)**
   - **전치**: 표 왼쪽 위 박스의 값이 각 4×4 영역으로 가져올 원본 블록을 정하고, 각 칸의 값이 그 블록 안의 비트 위치를 정합니다.
   - **XOR**: 라운드 키와 XOR 합니다.
   - **이동**: 표는 짝수 라운드에 오른쪽, 홀수 라운드에 아래로 밉니다(박스 안에서 한 칸, 박스 단위로 한 칸). 키 격자는 대각선으로 한 칸 회전합니다.
5. **복호화**: 같은 라운드 표와 키를 역순으로 써서 XOR한 뒤 전치를 되돌립니다.

평문은 32바이트 배수가 되도록 뒤에 0x00을 채우고, 암호문은 16진수 문자열로 출력합니다.


## 알려진 한계
학부 과제로 설계한 학습용 암호입니다. 실제 데이터 보호에는 AES-GCM 같은 표준 암호를 사용해야 합니다.

- **선형 구조**: 라운드가 비트 전치와 XOR뿐이라 16라운드 전체가 `C = Π(M) ⊕ c` (Π: 고정된 비트 전치, c: 상수) 꼴로 정리됩니다. 평문 1비트를 바꾸면 암호문도 1비트만 바뀌고, 공격자가 평문을 골라 암호화할 수 있으면 약 9블록만으로 키 없이 모든 암호문을 풀 수 있습니다.
- **ECB 방식**: 표와 키가 16라운드마다 처음 상태로 돌아와 모든 블록에 같은 변환이 적용됩니다. 같은 평문 블록은 같은 암호문 블록이 됩니다.
- **키 활용 부족**: 전치 규칙을 정하는 박스는 해시 256비트 중 64비트로만 정해지며, 가능한 표는 최대 16! ≈ 2^44가지입니다. 키 문자열도 SHA-256을 한 번 거칠 뿐이라 대입 공격에 약합니다.
- **표 생성 시간**: 백트래킹으로 찾은 첫 번째 해를 표로 쓰기 때문에 키에 따라 표 생성에 몇 분이 걸리기도 합니다.
- **0 패딩**: 평문이 0x00으로 끝나면 복호화할 때 패딩과 함께 지워집니다.
- **무결성 검사 없음**: 암호문이 변조되거나 키가 틀려도 알아챌 수 없습니다.


## 개선 방향
- 라운드에 S-box 같은 비선형 치환 추가
- CBC/CTR 같은 블록 연결 방식과 무작위 IV 사용
- 정해진 패턴의 헥사도쿠를 박스 값으로 바꿔 표를 즉시 생성
- PBKDF2나 scrypt로 키 유도, 키 전체를 반영한 라운드 키
- PKCS#7 패딩, HMAC으로 무결성 검사


## 버그 제보
버그 제보는 이슈를 통해 부탁드립니다!


## Contributors ✨

Thanks goes to these wonderful people ([emoji key](https://allcontributors.org/docs/en/emoji-key)):

<!-- ALL-CONTRIBUTORS-LIST:START - Do not remove or modify this section -->
<!-- prettier-ignore-start -->
<!-- markdownlint-disable -->
<table>
  <tr>
    <td align="center"><a href="https://github.com/Floodnut"><img src="https://avatars.githubusercontent.com/u/15941204?v=4?s=100" width="100px;" alt=""/><br /><sub><b>Floodnut</b></sub></a><br /></td>
    <td align="center"><a href="https://github.com/cobolnet"><img src="https://avatars.githubusercontent.com/u/82963112?v=4?s=100" width="100px;" alt=""/><br /><sub><b>cobolne</b></sub></a><br /></td>
    <td align="center"><a href="https://github.com/nsih"><img src="https://avatars.githubusercontent.com/u/81147612?v=4?s=100" width="100px;" alt=""/><br /><sub><b>nsih</b></sub></a><br /></td>
  </tr>
</table>

<!-- markdownlint-restore -->
<!-- prettier-ignore-end -->

<!-- ALL-CONTRIBUTORS-LIST:END -->

This project follows the [all-contributors](https://github.com/all-contributors/all-contributors) specification. Contributions of any kind welcome!
