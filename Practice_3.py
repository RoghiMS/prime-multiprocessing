import random
import math
import time
from multiprocessing import Process
#تشخیص عدد اول در یک لیست
def is_prime(number):
    """
    چون میدونیم عدد 2 تنها عدد زوج اوله و همچنین کوچکتر از 2 اول نیست پس اول بررسی میشه که
     ایا عدد 2 است یا نه
     حالا اگه عدده 2 نبود بقیه کد اجرا میشه که ببینیم عدد اوله یا ن       
    """
    prime_list = []
    for i in number:
        if i < 2:
           continue
        if i == 2:
            prime_list.append(i)
            continue
        if i % 2 == 0:
            continue

        #تا اینجا اگه عدد 2 بود یکی از اونا اجرا میشد از اینجا به بعد یعنی عدد ورودی 2 نیست پس باید بررسی شه
        
        is_prime = True
        #اینجا مجذور عدد رو میگیره و گردش میکنه به بالا
        limit = int(math.sqrt(i)) + 1   #یک قانون ریاضی هست که میگ اگه عدد به اعداد کوچکتر از مجذور اون عدد بخش پذیر نباشه پس  اوله


    #بخش پذیری عدد ورودی به 2 بررسی شده بالا پس بخش پذیری به اعداد بعد از 2 بررسی میشه اینجا برای همین گام رو 2 گذاشتیم  تا دیگ تقسیم بر اعداد زوج رو حساب نکنه چون از 3 شروع میشه دوتا دوتا فقط اعداد فرد میاد
    
        for j in range(3, limit, 2):
            if i % j == 0:   # i ورودی -------  j اونی که بهش تقسیم میشه ینی مقسوم علیه
                is_prime = False
                break

        if is_prime:
            prime_list.append(i)

    return prime_list




if __name__ == "__main__":
    #  در بازه مورد نظر یعنی یک میلیون، عدد تصادفی بزرگ مثلا تا ده میلیون ایجاد میکند
    # بعدش به صورت معمولی تابع تشخیص عدد اول رو اجرا میکنه
    numbers = [random.randint(1, 10_000_000) for _ in range(1_000_000)]

    start_sequential = time.time()   
    is_prime(numbers)
    end_sequential = time.time()
    sequential_different = end_sequential - start_sequential #مدت زمانی که طول کشید اجرا شه

    #اینجا پردازش به صورت موازی انجام میشه و تایمش محاسبه میشه
    start_multi = time.time()
    len_list_input = len(numbers) // 4  #برای اینکه بازه تقسیم لیست مشخص بشه
    task_1 = Process(target = is_prime , args = (numbers[:len_list_input],))
    task_2 = Process(target = is_prime , args = (numbers[len_list_input:(len_list_input * 2 )],))
    task_3 = Process(target = is_prime , args = (numbers[(len_list_input * 2 ): (len_list_input * 3 )],))
    task_4 = Process(target = is_prime , args = (numbers[(len_list_input * 3 ):],))

    #اینجا  چون سیستم من 4 core داشت چهارتا نوشتم
    # در ادامه اینا باهم join میشن
    task_1.start()
    task_2.start()
    task_3.start()
    task_4.start()

    task_1.join()
    task_2.join()
    task_3.join()
    task_4.join()

    end_multi = time.time()
    different_multi = end_multi - start_multi  #  اجرای زمان موازی چقد طول میکشه



    #بررسی میکنه کدوم سریع تر اجرا شده
    print(f"Speed of seqential is : {sequential_different}")
    print(f"Speed of multi process is : {different_multi}")
    if sequential_different < different_multi:
        print("sequential is faster than multi processing")
    else:
        print("multi processing is faster than sequential")


""""
اینجا چون وقتی از multiprocess استفاده میکنی
وقتی میزنی استارت بشه اون پروسس میاد یه پردازش جدید ایجاد میکنه و ی دور کل فایل رو از اول میخونه
تا بتونه به اون توابع دسترسی داشته باشن
پس دوباره میاد میخونه دوباره استارت رو میبینه و می افته توی حلقه بی نهایت
پس کلا نه فقط اینجا بهتره توی کل کدها از 
if __name__ == "__main__":
استفاده کنی
چون این میگه از از یه جایی کال شدی اجرا نشو و وقتی اول خودت اجرا میکنی اوکیه
ولی وقتی اون پردازش میره کد رو از اول میخونه و میرسه به همون خز که دوباره پردازش داره اینجا پردازش اولی یه جورایی فایل رو
ایمپورت کرده پس وقتی برسه به این قسمت دیگ
if __name__ == "__main__":
 برابر نیست و اجرا نمیشه تا یک پروسس جدید ایجاد شه


 نکته دوم:
 اینجا چون هر پروسس یک دور تابع تشخیص عدد اول رو اجرا میکنه و خروجی اون برگردونده میشه
 و اینجا اون مقدار برگشتی توی پروسس جایی ریخته نشده ینی توی این مدل باید با pip یا queue 
 به مقادیر دسترسی داشته باشی اگه بخوایی به اون خروجی که لیست عدد اول ها توشه
 با multiprocess.pool
 این دردسرا نیست دیگه
"""