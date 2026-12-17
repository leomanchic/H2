# Spaceship Titanic

Для второй домашки по ML Start я выбрал [Spaceship Titanic на Kaggle](https://www.kaggle.com/competitions/spaceship-titanic). Нужно было предсказать, кто из пассажиров попал в другое измерение.

Начал с CatBoost и получил 0,80360. Потом попробовал отдельно обучить модели для тех, кто тратил деньги на борту, и тех, кто ничего не потратил. Так дошёл до 0,81108.

Больше всего помогла довольно простая идея. Я взял пассажиров с одной планеты, которые жили на одной палубе, и сравнил, насколько близки суммы их расходов. С этими признаками в четвёртой попытке получил 0,82651 и на тот момент занял [69-е место](leaderboard_v4.webp).

Весь разбор оставил в [ноутбуке](solution.ipynb). На Kaggle отправлял [submission.csv](submission.csv).

## Как запустить

Я использовал Python 3.12. Файлы `train.csv`, `test.csv` и `sample_submission.csv` с [Kaggle](https://www.kaggle.com/competitions/spaceship-titanic/data) нужно положить в папку `data`.

Чтобы получить прогноз без повторного подбора параметров, достаточно выполнить две команды в папке проекта.

~~~bash
python -m pip install -r requirements.txt
python reproduce.py --predict-only
~~~
