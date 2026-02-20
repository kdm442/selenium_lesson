from selenium import webdriver
from selenium.webdriver.common.by import  By
import math
import time 


#откроем сайт 
link ="https://suninjuly.github.io/get_attribute.html"
browser = webdriver.Chrome()
browser.get(link)

# ф-ия формулы с сайта
def calc(x):
    return str(math.log(abs(12*math.sin(int(x)))))


#найдем картинку (сундук с сокровищами)
picture = browser.find_element(By.ID, 'treasure')

#берем значение picture
valuex = picture.get_attribute('valuex')


#вставляем данные в x из картинки 
x = valuex
y = calc(x)

#вводим ответ в строку 
input_x = browser.find_element(By.ID,'answer')
input_x.send_keys(y)

#отметить checkbox
checkbox = browser.find_element(By.ID,'robotCheckbox')
checkbox.click()

#отметить "Robot rule"
robot = browser.find_element(By.ID,'robotsRule')
robot.click()

#нажать submit
submit = browser.find_element(By.CSS_SELECTOR,"button[type='submit']")
submit.click()

#время работы проги
time.sleep(20)

#выход из программы
browser.quit()