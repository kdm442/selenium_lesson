from selenium import webdriver
from selenium.webdriver.common.by import  By
from selenium.webdriver.support.ui import Select
import time 
import math
try:
    #откроем сайт 
    link ="https://suninjuly.github.io/execute_script.html"
    browser = webdriver.Chrome()
    browser.get(link)

    # ф-ия формулы с сайта
    def calc(x):
        return str(math.log(abs(12*math.sin(int(x)))))

    x_element = browser.find_element(By.ID,'input_value').text
    y = calc(x_element)

    #скроллим страницу вниз
    scroll = browser.execute_script("window.scrollBy(0, 100);")

    #выводим ответ
    input_x = browser.find_element(By.ID,'answer')
    input_x.send_keys(y)

    #нажимаем checkbox
    checkbox = browser.find_element(By.ID, 'robotCheckbox')
    checkbox.click()


    #отметить "Robot rule"
    robot = browser.find_element(By.ID,'robotsRule')
    robot.click()

    #нажать submit
    submit = browser.find_element(By.CSS_SELECTOR,"button[type='submit']")
    submit.click()

finally:
    #время работы проги
    time.sleep(20)

    #выход из программы
    browser.quit()