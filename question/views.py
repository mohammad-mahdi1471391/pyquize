import code

from django.shortcuts import render

# Create your views here.
questions_dict = {
    1: {
        "question": "خروجی کد زیر چیست؟",
        "code": "x = 5\nprint(x)",
        "options": ["5", "x", "5.0", "خطا"],
        "answer": "5"
    },

    2: {
        "question": "متد upper() در پایتون چه کاری انجام می‌دهد؟",
        "options": [
            "تمام حروف را کوچک می‌کند",
            "تمام حروف را بزرگ می‌کند",
            "فاصله‌های اضافی را حذف می‌کند",
            "تعداد حروف را می‌شمارد"
        ],
        "answer": "تمام حروف را بزرگ می‌کند"
    },

    3: {
        "question": "خروجی کد زیر چیست؟",
        "code": 'text = "Python"\nprint(len(text))',
        "options": ["5", "6", "7", "خطا"],
        "answer": "6"
    },

    4: {
        "question": "متد strip() برای چه کاری استفاده می‌شود؟",
        "options": [
            "جایگزین کردن بخشی از متن",
            "حذف فاصله‌های ابتدا و انتهای رشته",
            "تبدیل حروف به حروف بزرگ",
            "تقسیم رشته به چند قسمت"
        ],
        "answer": "حذف فاصله‌های ابتدا و انتهای رشته"
    },

    5: {
        "question": "خروجی عبارت زیر چیست؟",
        "code": "print(10 % 3)",
        "options": ["3", "1", "0", "3.33"],
        "answer": "1"
    },

    6: {
        "question": "خروجی کد زیر چیست؟",
        "code": 'text = "Hello World"\nprint(text.replace("World", "Python"))',
        "options": [
            "Hello World",
            "Hello Python",
            "Python World",
            "Hello"
        ],
        "answer": "Hello Python"
    },

    7: {
        "question": "متد split() چه کاربردی دارد؟",
        "options": [
            "حذف یک کاراکتر از رشته",
            "تقسیم رشته به بخش‌های مختلف و ایجاد لیست",
            "تبدیل رشته به عدد",
            "شمارش تعداد کلمات"
        ],
        "answer": "تقسیم رشته به بخش‌های مختلف و ایجاد لیست"
    },

    8: {
        "question": "خروجی کد زیر چیست؟",
        "code": 'text = "banana"\nprint(text.count("a"))',
        "options": ["1", "2", "3", "4"],
        "answer": "3"
    },

    9: {
        "question": "متد find() در رشته‌ها چه چیزی را برمی‌گرداند؟",
        "options": [
            "تعداد تکرار یک حرف",
            "موقعیت اولین وقوع عبارت موردنظر",
            "طول رشته",
            "آخرین حرف رشته"
        ],
        "answer": "موقعیت اولین وقوع عبارت موردنظر"
    },

    10: {
        "question": "خروجی کد زیر چیست؟",
        "code": "numbers = [10, 20, 30, 40]\nprint(numbers[2])",
        "options": ["10", "20", "30", "40"],
        "answer": "30"
    },

    11: {
        "question": "متد append() در لیست چه کاری انجام می‌دهد؟",
        "options": [
            "یک عنصر به انتهای لیست اضافه می‌کند",
            "یک عنصر را از لیست حذف می‌کند",
            "عناصر لیست را مرتب می‌کند",
            "تعداد عناصر را برمی‌گرداند"
        ],
        "answer": "یک عنصر به انتهای لیست اضافه می‌کند"
    },

    12: {
        "question": "خروجی کد زیر چیست؟",
        "code": "numbers = [2, 4, 6, 8]\nnumbers.append(10)\nprint(len(numbers))",
        "options": ["4", "5", "6", "10"],
        "answer": "5"
    },

    13: {
        "question": "کدام ویژگی درباره تاپل (Tuple) درست است؟",
        "options": [
            "عناصر آن همیشه یکتا هستند",
            "عناصر آن قابل تغییر هستند",
            "عناصر آن پس از ساخته شدن قابل تغییر نیستند",
            "فقط می‌تواند شامل اعداد باشد"
        ],
        "answer": "عناصر آن پس از ساخته شدن قابل تغییر نیستند"
    },

    14: {
        "question": "خروجی کد زیر چیست؟",
        "code": "numbers = {1, 2, 2, 3, 3, 3}\nprint(len(numbers))",
        "options": ["3", "4", "5", "6"],
        "answer": "3"
    },

    15: {
        "question": "کدام گزینه درباره مجموعه (Set) درست است؟",
        "options": [
            "اجازه نگهداری عناصر تکراری را می‌دهد",
            "عناصر تکراری را به‌صورت یکتا نگهداری می‌کند",
            "فقط شامل رشته‌ها می‌شود",
            "عناصر آن همیشه با اندیس قابل دسترسی هستند"
        ],
        "answer": "عناصر تکراری را به‌صورت یکتا نگهداری می‌کند"
    },

    16: {
        "question": "خروجی کد زیر چیست؟",
        "code": 'student = {"name": "Ali", "age": 14}\nprint(student["age"])',
        "options": ["Ali", "14", "name", "age"],
        "answer": "14"
    },

    17: {
        "question": "متد values() در دیکشنری چه چیزی را برمی‌گرداند؟",
        "options": [
            "کلیدهای دیکشنری",
            "مقادیر دیکشنری",
            "تعداد کلیدها",
            "کلیدها و مقادیر به‌صورت جداگانه"
        ],
        "answer": "مقادیر دیکشنری"
    },

    18: {
        "question": "خروجی کد زیر چیست؟",
        "code": "numbers = [5, 10, 15]\nprint(sum(numbers))",
        "options": ["15", "20", "25", "30"],
        "answer": "30"
    },

    19: {
        "question": "خروجی کد زیر چیست؟",
        "code": 'text = "Python"\nwords = text.lower().replace("p", "j")\nprint(words.count("o"))',
        "options": ["0", "1", "2", "خطا"],
        "answer": "1"
    },

    20: {
        "question": "خروجی کد زیر چیست؟",
        "code": 'data = {"a": 10, "b": 20, "c": 30}\nnumbers = list(data.values())\nresult = sum(numbers) // len(numbers)\nprint(result)',
        "options": ["10", "20", "30", "60"],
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