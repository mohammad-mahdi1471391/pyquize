import code

from django.shortcuts import render

# Create your views here.
questions_dict = {

    1: {
        "question": "کدام گزینه برای نمایش یک متن در پایتون استفاده می‌شود؟",
        "options": ["input()", "print()", "show()", "write()"],
        "answer": "print()"
    },


    2: {
        "question": "خروجی کد زیر چیست؟",
        "code": "x = 5\nprint(x + 3)",
        "options": ["5", "8", "15", "خطا"],
        "answer": "8"
    },


    3: {
        "question": "کدام نوع داده برای ذخیره چند مقدار به‌صورت کلید و مقدار استفاده می‌شود؟",
        "options": ["list", "tuple", "dict", "set"],
        "answer": "dict"
    },


    4: {
        "question": "برای دریافت اطلاعات از کاربر از کدام دستور استفاده می‌کنیم؟",
        "options": ["print()", "input()", "get()", "read()"],
        "answer": "input()"
    },


    5: {
        "question": "خروجی کد زیر چیست؟",
        "code": "x = [10, 20, 30]\nprint(x[0])",
        "options": ["10", "20", "30", "خطا"],
        "answer": "10"
    },


    6: {
        "question": "کدام علامت برای بررسی مساوی بودن دو مقدار استفاده می‌شود؟",
        "options": ["=", "==", "!=", ">="],
        "answer": "=="
    },


    7: {
        "question": "خروجی کد زیر چیست؟",
        "code": "for i in range(1, 4):\n    print(i)",
        "options": ["0 1 2", "1 2 3", "1 2 3 4", "0 1 2 3"],
        "answer": "1 2 3"
    },


    8: {
        "question": "کدام گزینه برای تعریف یک تابع در پایتون استفاده می‌شود؟",
        "options": ["function", "def", "func", "define"],
        "answer": "def"
    },


    9: {
        "question": "خروجی کد زیر چیست؟",
        "code": "x = 10\nx += 5\nprint(x)",
        "options": ["10", "5", "15", "50"],
        "answer": "15"
    },


    10: {
        "question": "تفاوت اصلی لیست و تاپل در پایتون چیست؟",
        "options": [
            "لیست تغییرپذیر است و تاپل تغییرناپذیر",
            "تاپل تغییرپذیر است و لیست تغییرناپذیر",
            "هر دو تغییرناپذیر هستند",
            "هیچ تفاوتی ندارند"
        ],
        "answer": "لیست تغییرپذیر است و تاپل تغییرناپذیر"
    },


    11: {
        "question": "خروجی کد زیر چیست؟",
        "code": "def test(x):\n    return x * 2\n\nprint(test(4))",
        "options": ["4", "6", "8", "16"],
        "answer": "8"
    },


    12: {
        "question": "کدام متد برای حذف یک مقدار مشخص از لیست استفاده می‌شود؟",
        "options": ["delete()", "remove()", "clear_one()", "pop_all()"],
        "answer": "remove()"
    },


    13: {
        "question": "خروجی کد زیر چیست؟",
        "code": "x = [1, 2, 3, 4]\nprint(x[1:3])",
        "options": ["[1, 2]", "[2, 3]", "[2, 3, 4]", "[1, 2, 3]"],
        "answer": "[2, 3]"
    },


    14: {
        "question": "کدام گزینه برای بررسی وجود یک مقدار در لیست استفاده می‌شود؟",
        "options": ["in", "is", "has", "find"],
        "answer": "in"
    },


    15: {
        "question": "خروجی کد زیر چیست؟",
        "code": "x = {1, 2, 2, 3, 3}\nprint(len(x))",
        "options": ["5", "3", "4", "2"],
        "answer": "3"
    },


    16: {
        "question": "در برنامه‌نویسی شی‌گرا، self چه کاربردی دارد؟",
        "options": [
            "ساخت یک کلاس جدید",
            "اشاره به نمونه فعلی کلاس",
            "حذف یک متغیر",
            "اجرای حلقه"
        ],
        "answer": "اشاره به نمونه فعلی کلاس"
    },


    17: {
        "question": "خروجی کد زیر چیست؟",
        "code": "x = [1, 2, 3]\ny = x\nx.append(4)\nprint(y)",
        "options": [
            "[1, 2, 3]",
            "[1, 2, 3, 4]",
            "[4]",
            "خطا"
        ],
        "answer": "[1, 2, 3, 4]"
    },


    18: {
        "question": "خروجی کد زیر چیست؟",
        "code": "def func(a, b=3):\n    return a ** b\n\nprint(func(2))",
        "options": ["5", "6", "8", "9"],
        "answer": "8"
    },


    19: {
        "question": "خروجی کد زیر چیست؟",
        "code": "x = [i for i in range(5) if i % 2 == 0]\nprint(x)",
        "options": [
            "[0, 1, 2, 3, 4]",
            "[1, 3]",
            "[0, 2, 4]",
            "[2, 4]"
        ],
        "answer": "[0, 2, 4]"
    },


    20: {
        "question": "خروجی کد زیر چیست؟",
        "code": "x = 10\n\ndef test():\n    global x\n    x = 20\n\ntest()\nprint(x)",
        "options": ["10", "20", "خطا", "None"],
        "answer": "20"
    }

}

def home(request):
    return render(request, "question/home.html")

def quize (request) :
    if request.method == "POST":
        score = 0
        total = len(questions_dict)
        results = {}

        for q_id, question in questions_dict.items():
            selected_answer = request.POST.get(f'question_{q_id}')
            if selected_answer is None:
                selected_answer = "بدون پاسخ"
            correct_answer= question["answer"]
            is_correct = selected_answer == correct_answer
            results[q_id] = {"question": question["question"],
                             "code": question.get("code"),
                             "selected": selected_answer,
                             "correct": correct_answer ,
                             "is_correct": is_correct}
            if is_correct:
                score += 1

        percentage = int(round(((score/total) * 100), 2))

        context = {
            "score": score,
            "total": total,
            "results": results,
            "percentage": percentage
            }

        return render(request, "question/results.html", context)
    context = {"questions": questions_dict}
    return render(request, 'question/index.html', context)