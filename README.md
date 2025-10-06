# 📚 ThRead - Book Recommendation Platform

> 부드러운 연노랑 × 연두 테마로 구성된 감성적인 도서 추천 웹사이트 🌿  
> Django + Bootstrap 5 기반으로 제작된 개인 프로젝트입니다.

---

## 🌼 프로젝트 개요

**ThRead**는 사용자가 책을 등록하고 추천할 수 있는 간단한 Django 웹 애플리케이션입니다.  
심플하고 따뜻한 UI를 통해 독서 경험을 나누는 감성적인 커뮤니티를 지향합니다.

---

## 🧩 주요 기능

| 기능 | 설명 |
|------|------|
| 🏠 Index | 등록된 책들을 카드 형태로 목록 표시 |
| ✏️ Create | 새로운 책과 별점, 작가 정보 등록 |
| 📖 Detail | 책 제목, 내용, 작가, 별점 상세 보기 |
| 🪄 Update | 등록된 책 정보 수정 |
| 🗑 Delete | 책 삭제 |
| 🔐 Accounts | 회원가입, 로그인, 로그아웃, 비밀번호 변경, 프로필 수정 |

---

## 🎨 디자인 컨셉

> **Color Theme** : 연노랑 (`#FFFDE7`) + 연두 (`#AED581`, `#9CCC65`)  
> **Font** : Pretendard, Noto Sans KR  
> **Style** : Rounded UI + Soft Gradient + Pastel Color Palette

---

## 🪶 UI 주요 구성

### 🧭 Navigation Bar
```html
<nav class="navbar navbar-expand-lg">
  <div class="container-fluid">
    <a class="navbar-brand" href="#">📚 ThRead</a>
    ...
  </div>
</nav>
```

- 상단 고정형 Navbar
- 로그인 상태에 따라 메뉴 동적 변경 (INDEX / CREATE / MY PROFILE / LOGIN / SIGNUP / LOGOUT)

## 🍋 Main Container

```html
<div class="container">
  {% block content %}
  <h2 class="text-center mb-4">Welcome to ThRead 🌼</h2>
  <p class="text-center">Discover your next favorite book 🌿📖</p>
  {% endblock content %}
</div>
```

- 모든 페이지의 콘텐츠는 container 내부에서 렌더링
- 기본 배경은 따뜻한 베이지톤 (#FAFAFA)

## 🌿 Button & Form Design
```html
.btn-submit, .btn-custom, input[type="submit"] {
  background: linear-gradient(90deg, #AED581 0%, #9CCC65 100%);
  color: white;
  border-radius: 10px;
  font-weight: 600;
  transition: all 0.25s ease;
}

.btn-submit:hover {
  background: linear-gradient(90deg, #9CCC65 0%, #8BC34A 100%);
  transform: translateY(-2px);
}
```

- 모든 버튼(input[type=submit], .btn-custom, .btn-submit) 동일 스타일 자동 적용
- form 내부는 중앙 정렬 및 카드 형태로 표시

## 📘 Card Components
```html
<div class="card h-100 book-card">
  <div class="card-body">
    <h5 class="card-title">{{ book.title }}</h5>
    <p class="card-text">{{ book.description|truncatechars:100 }}</p>
  </div>
</div>
```

- 카드형 UI로 책 정보를 표시
- hover 효과 없이 차분한 그림자(box-shadow)로 시각적 안정감

---

## 🌟 Rating & Author (Detail Page)
```html
<p class="rating-text"><strong>별점:</strong> ⭐ {{ book.rank }}/5.0</p>
<p class="author-text"><strong>작가:</strong> {{ book.author }}</p>
```

- 별점은 rank 필드의 값(0.0~5.0)을 기준으로 동적 표시
- 작가 이름은 강조(strong) 처리

---

## 🔧 실행 방법

```bash
# 가상환경 실행
source venv/Scripts/activate  # (Windows)
# 또는
source venv/bin/activate      # (Mac/Linux)

# 서버 실행
python manage.py runserver
```

- 로컬 서버 접속: http://127.0.0.1:8000

---

## 📁 프로젝트 구조

```bash
05-pjt/
├── accounts/           # 로그인/회원가입 등 사용자 관리
├── books/              # 도서 CRUD 앱
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   └── templates/books/
│       ├── index.html
│       ├── create.html
│       ├── detail.html
│       ├── update.html
├── templates/
│   └── base.html       # 공통 레이아웃 + 스타일
├── db.sqlite3
├── manage.py
└── README.md
```

---

## 💚 기술 스택
| 분류 |	사용 기술 |
| ----- | ------ |
| Backend	Django 5.2 |
| Frontend |	Bootstrap 5.3, HTML5, CSS3 |
| Database |	SQLite3 |
| Language |	Python 3.13 |
| Tools |	VSCode, Git |

---

## 🌸 미리보기
![INDEX](image.png)

---

## ✨ 향후 개선 방향

- 사용자별 추천 시스템 추가
- 좋아요 / 댓글 기능
- AI 기반 도서 추천 (ChatGPT API 연동 예정)

---

## 👩‍💻 제작자
이름	역할	비고
조하원	Fullstack Developer	SSAFY 교육생 / PropTech 관심

💬 “책을 읽는 건, 나를 다시 만드는 일이다.”
— ThRead 🌿