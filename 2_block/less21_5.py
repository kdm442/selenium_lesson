from selenium import webdriver
from selenium.webdriver.common.by import By
import math
import time 

#Откроем сайт по ссылке
link = "https://suninjuly.github.io/math.html"
browser = webdriver.Chrome()
browser.get(link)


def calc(x):
  return str(math.log(abs(12*math.sin(int(x)))))
#Считать значение для переменной x
x_element = browser.find_element(By.ID,'input_value')

x = x_element.text
y = calc(x)

#Вводим значение x
input_x = browser.find_element(By.ID,'answer')
input_x.send_keys(y)

#Поставить галочку “I’m the robot”
checkbox = browser.find_element(By.ID, "robotCheckbox")
checkbox.click()

#Выбрать radiobutton “Robots rule!”
radio = browser.find_element(By.ID, "robotsRule")
radio.click()

# Нажать Submit
submit = browser.find_element(By.CSS_SELECTOR, "button[type='submit']")
submit.click()


time.sleep(20)

#Закрыть браузер
browser.quit()