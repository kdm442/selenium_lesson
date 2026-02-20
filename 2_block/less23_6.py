from selenium import webdriver
from selenium.webdriver.common.by import By
import time 
import math

try:
    link ="https://suninjuly.github.io/redirect_accept.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # Запоминаем имя текущей (первой) вкладки
    first_window = browser.current_window_handle
    print(f"Имя первой вкладки: {first_window}")

    #нажимаем кнопку ,чтоб перейти по кнопке на другую страницу 
    button1 = browser.find_element(By.CSS_SELECTOR,"button[type='submit']").click()

    #ожидание для открытия 
    time.sleep(1)
    
    #переходи на новое окно
    new_window = browser.window_handles[1]
    browser.switch_to.window(new_window)
    time.sleep(1)

    # ф-ия формулы с сайта
    def calc(x):
        return str(math.log(abs(12*math.sin(int(x)))))

    #берем х и считаем его по формуле 
    x_element = browser.find_element(By.ID,'input_value')
    x = x_element.text
    y = calc(x)

    #вставляем полученный ответ
    input_x = browser.find_element(By.ID,'answer')
    input_x.send_keys(y)

    #нажимаем вторую кнопку для выхода
    button2 = browser.find_element(By.CSS_SELECTOR,"button[type='submit']").click()



finally:
    time.sleep(5)
    browser.quit()
