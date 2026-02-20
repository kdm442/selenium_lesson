from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import math
import time

try:
    #подключаем сайт
    link = 'https://suninjuly.github.io/explicit_wait2.html'
    browser = webdriver.Chrome()
    #каждый запрос 12 сек
    browser.implicitly_wait(12)
    browser.get(link)

    button = browser.find_element(By.ID,'book')

    #прописываем ожидание до 100 баксов
    WebDriverWait(browser, 12).until(
        EC.text_to_be_present_in_element((By.ID, "price"), "100"))
    button.click()

    last_height = browser.execute_script("return document.body.scrollHeight")

    browser.execute_script("window.scrollBy(0, 1000);")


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
    time.sleep(10)
    browser.quit()