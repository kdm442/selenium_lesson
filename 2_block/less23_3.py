from selenium import webdriver
from selenium.webdriver.common.by import By
import time 
import math

try:
    #подключаемся к сайту 
    link = 'https://suninjuly.github.io/alert_accept.html'
    browser = webdriver.Chrome()
    browser.get(link)
    
    #нажимаем кнопку ,чтоб попасть в alter
    button1 = browser.find_element(By.CSS_SELECTOR,"button[type='submit']").click()

    #ожидание для открытия 
    time.sleep(1)

    #нажимем ок ,чтоб перейти на основную страницу 
    confirm = browser.switch_to.alert
    confirm.accept()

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
    #смотрим результат и закрываем программу 
    time.sleep(5)
    browser.quit()