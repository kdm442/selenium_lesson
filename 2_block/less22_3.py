from selenium import webdriver
from selenium.webdriver.common.by import  By
from selenium.webdriver.support.ui import Select
import time 
import pyperclip
try:
    #откроем сайт 
    link ="https://suninjuly.github.io/selects1.html"
    browser = webdriver.Chrome()
    browser.get(link)

    #перове число
    num1 = browser.find_element(By.ID,'num1')
    n1 = num1.text


    #второе число
    num2 = browser.find_element(By.ID,'num2')
    n2 = num2.text

    #считаем сумму
    sum = int(n1) + int(n2)

    select = Select(browser.find_element(By.TAG_NAME, "select"))
    select.select_by_visible_text(str(sum))

    #нажать submit
    submit = browser.find_element(By.CSS_SELECTOR,"button[type='submit']")
    submit.click()

    

finally:
    #время работы проги
    time.sleep(20)

    #выход из программы
    browser.quit()

